"""Turn each numeric problem's Python answer expression into in-app calculator keystrokes.

Walks mcq/numeric.py top to bottom, inlines intermediate variables, and renders the
answer expression in the calculator's syntax (×, ÷, −, ^, √(, ln(, log(, exp(, sin( …,
constants c h ħ q mₑ ε₀ μ₀ k_B N_A amu). Returns a list aligned with numeric.P, with
(expr, needs_rad) or None where the expression can't be expressed on the calculator.
"""
import ast, os

CONST = {'c': 'c', 'h': 'h', 'hb': 'ħ', 'q': 'q', 'me': 'mₑ', 'e0': 'ε₀', 'mu0': 'μ₀',
         'kB': 'k_B', 'NA': 'N_A', 'amu': 'amu', 'pi': 'π', 'eta0': '√(μ₀÷ε₀)'}
FUN1 = {'sqrt': '√(', 'log10': 'log(', 'exp': 'exp('}
TRIG = {'sin', 'cos', 'tan'}
ATRIG = {'asin', 'acos', 'atan'}


class Skip(Exception):
    pass


def num(v):
    if isinstance(v, bool):
        raise Skip
    v = float(v)
    s = f'{v:.9e}' if (abs(v) >= 1e5 or 0 < abs(v) < 1e-3) else f'{v:.10g}'
    if 'e' in s:
        m, e = s.split('e')
        if '.' in m:
            m = m.rstrip('0').rstrip('.')
        s = f"{m}e{e}"
    if 'e' in s:
        m, e = s.split('e')
        s = f"{m}E{int(e)}"
    return s.replace('-', '−')


class Conv:
    def __init__(self, env, force_rad=False):
        self.env = env
        self.fr = force_rad
        self.rad = False  # raw radians trig used

    # returns (text, precedence) ; prec: 1 add, 2 mul, 3 unary, 4 pow, 5 atom
    def c(self, n, depth=0):
        if depth > 40:
            raise Skip
        if isinstance(n, ast.Constant):
            t = num(n.value)
            return (t, 3) if t.startswith('−') else (t, 4) if 'E' in t else (t, 5)
        if isinstance(n, ast.Name):
            if n.id in CONST:
                return CONST[n.id], 5
            if n.id in self.env:
                return self.c(self.env[n.id], depth + 1)
            raise Skip
        if isinstance(n, ast.UnaryOp):
            t, p = self.c(n.operand, depth)
            if isinstance(n.op, ast.USub):
                return '−' + (t if p >= 3 else f'({t})'), 3
            if isinstance(n.op, ast.UAdd):
                return t, p
            raise Skip
        if isinstance(n, ast.BinOp):
            a, pa = self.c(n.left, depth)
            b, pb = self.c(n.right, depth)
            op = type(n.op)
            if op is ast.Add:
                return f'{a}+{b}', 1
            if op is ast.Sub:
                return f"{a}−{b if pb > 1 else '(' + b + ')'}", 1
            if op is ast.Mult:
                return f"{a if pa >= 2 else '(' + a + ')'}×{b if pb > 2 else '(' + b + ')'}", 2
            if op is ast.Div:
                return f"{a if pa >= 2 else '(' + a + ')'}÷{b if pb > 2 else '(' + b + ')'}", 2
            if op is ast.Pow:
                if b == '2' and pa >= 5:
                    return f'{a}^2', 4
                return f"{a if pa >= 5 else '(' + a + ')'}^{b if pb >= 5 else '(' + b + ')'}", 4
            raise Skip
        if isinstance(n, ast.Call) and isinstance(n.func, ast.Name):
            f = n.func.id
            args = n.args
            if f == 'sig' or f == 'float' or f == 'abs' and False:
                return self.c(args[0], depth)
            if f in FUN1 and len(args) == 1:
                return FUN1[f] + self.c(args[0], depth)[0] + ')', 5
            if f == 'log' and len(args) == 1:
                return 'ln(' + self.c(args[0], depth)[0] + ')', 5
            if f == 'log2' and len(args) == 1:
                return 'ln(' + self.c(args[0], depth)[0] + ')÷ln(2)', 2
            if f in TRIG and len(args) == 1:
                a = args[0]
                if isinstance(a, ast.Call) and getattr(a.func, 'id', '') == 'radians' and not self.fr:
                    return f + '(' + self.c(a.args[0], depth)[0] + ')', 5
                self.rad = True
                return f + '(' + self.c(a, depth)[0] + ')', 5
            if f == 'degrees' and len(args) == 1 and self.fr:
                t, p = self.c(args[0], depth)
                self.rad = True
                return f"{t if p >= 2 else '(' + t + ')'}×180÷π", 2
            if f == 'degrees' and len(args) == 1 and not self.fr:
                a = args[0]
                if isinstance(a, ast.Call) and getattr(a.func, 'id', '') in ATRIG:
                    return a.func.id + '(' + self.c(a.args[0], depth)[0] + ')', 5
                if isinstance(a, ast.Call) and getattr(a.func, 'id', '') == 'atan2':
                    y, x = a.args
                    return 'atan(' + self.c(y, depth)[0] + '÷' + self.wrap(x, depth) + ')', 5
                t, p = self.c(a, depth)
                return f"{t if p >= 2 else '(' + t + ')'}×180÷π", 2
            if f in ATRIG and len(args) == 1:
                self.rad = True
                return f + '(' + self.c(args[0], depth)[0] + ')', 5
            if f == 'radians' and len(args) == 1:
                t, p = self.c(args[0], depth)
                return f"{t if p >= 2 else '(' + t + ')'}×π÷180", 2
            raise Skip
        raise Skip

    def wrap(self, n, depth):
        t, p = self.c(n, depth)
        return t if p > 2 else f'({t})'


def calc_exprs(path=None):
    path = path or os.path.join(os.path.dirname(__file__), 'mcq', 'numeric.py')
    tree = ast.parse(open(path).read())
    env = {}
    out = []

    def assign(t, v):
        if isinstance(t, ast.Name):
            env[t.id] = v
        elif isinstance(t, (ast.Tuple, ast.List)) and isinstance(v, (ast.Tuple, ast.List)):
            for a, b in zip(t.elts, v.elts):
                assign(a, b)
        else:
            for nm in ast.walk(t):
                if isinstance(nm, ast.Name):
                    env.pop(nm.id, None)

    for st in tree.body:
        if isinstance(st, ast.Assign):
            for t in st.targets:
                assign(t, st.value)
        elif isinstance(st, ast.Expr) and isinstance(st.value, ast.Call) and getattr(st.value.func, 'id', '') == 'N':
            cv = Conv(dict(env))
            try:
                t, _ = cv.c(st.value.args[3])
                if cv.rad:
                    cv = Conv(dict(env), True)
                    t, _ = cv.c(st.value.args[3])
                out.append((t, cv.rad) if len(t) <= 140 else None)
            except Skip:
                out.append(None)
        elif isinstance(st, (ast.For, ast.While, ast.If, ast.With)):
            for nm in ast.walk(st):
                if isinstance(nm, ast.Call) and getattr(nm.func, 'id', '') == 'N':
                    raise RuntimeError('N() inside a block is not supported')
    return out


if __name__ == '__main__':
    r = calc_exprs()
    print(len(r), sum(x is not None for x in r))
    for x in r[:20]:
        print(x)
