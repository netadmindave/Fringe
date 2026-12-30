"""Builds modules/metrology-errors.fringe.json from err_*.py (parts run in order, sharing bench-source/common.py)."""
import ast, json, os, sys, collections, copy
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, '..', 'bench-source')); sys.path.insert(0, os.path.join(HERE, '..', 'qual-source'))
from calcexpr import Conv, Skip
import common

QUAL = {q['id']: q for u in json.load(open(os.path.join(HERE, '..', 'creol-qual-review.fringe.json')))['units'] for q in u['questions']}
def QI(*ids):
    """Import qual-module questions (unchanged, tagged 'qual') into the current unit."""
    for i in ids:
        q = copy.deepcopy(QUAL[i]); q['tags'] = sorted(set(q.get('tags', []) + ['qual'])); common._u()['questions'].append(q)
def QU(uid):
    """Import every question of a qual unit."""
    for u in json.load(open(os.path.join(HERE, '..', 'creol-qual-review.fringe.json')))['units']:
        if u['id'] == uid: QI(*[q['id'] for q in u['questions']])
common.QI = QI; common.QU = QU

def calc_keys(path):
    tree = ast.parse(open(path).read()); env = {}; out = {}
    for st in tree.body:
        if isinstance(st, ast.Assign):
            for t in st.targets:
                if isinstance(t, ast.Name): env[t.id] = st.value
        elif isinstance(st, ast.Expr) and isinstance(st.value, ast.Call) and getattr(st.value.func, 'id', '') == 'NQ':
            qid = st.value.args[0].value; cv = Conv(dict(env))
            try:
                t, _ = cv.c(st.value.args[2])
                if cv.rad: cv = Conv(dict(env), True); t, _ = cv.c(st.value.args[2])
                out[qid] = (t, cv.rad) if len(t) <= 140 else None
            except Skip:
                out[qid] = None
    return out

parts = sorted(f for f in os.listdir(HERE) if f.startswith('err_') and f.endswith('.py'))
keys = {}
for f in parts:
    src = open(os.path.join(HERE, f)).read()
    exec(compile(src, f, 'exec'), {'__name__': f[:-3], **{k: getattr(common, k) for k in dir(common) if not k.startswith('__')}})
    keys.update(calc_keys(os.path.join(HERE, f)))
mod = dict(format='fringe-module', formatVersion=1, author='Built for Dave · CREOL', **common.MOD)
for u in mod['units']:
    for qq in u['questions']:
        if qq['type'] == 'numeric' and keys.get(qq['id']) and '🧮' not in qq['solution']:
            x, rad = keys[qq['id']]
            qq['solution'] += f"\n\n🧮 **On the calculator** ({'RAD' if rad else 'DEG'} mode): `{x}`"
common.LINT(mod)
common.SYMCHECK(mod)
ids = collections.Counter(qq['id'] for u in mod['units'] for qq in u['questions'])
assert all(v == 1 for v in ids.values()), [k for k, v in ids.items() if v > 1]
out = os.path.join(HERE, '..', mod['id'] + '.fringe.json')
json.dump(mod, open(out, 'w'), ensure_ascii=False, indent=1)
t = collections.Counter(qq['type'] for u in mod['units'] for qq in u['questions'])
print(mod['id'], len(mod['units']), 'units', sum(len(u['lessons']) for u in mod['units']), 'lessons', dict(t), os.path.getsize(out)//1024, 'KB')
for u in mod['units']: print(' ', u['id'], len(u['lessons']), len(u['questions']))
