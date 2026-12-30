import ast, json, os, sys, importlib, collections
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, '..', 'qual-source'))
from calcexpr import Conv, Skip
import common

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

AUTHOR = 'Built for Dave · CREOL'
for name in ['m_instruments', 'm_comblaser', 'm_components']:
    path = os.path.join(HERE, name + '.py')
    if not os.path.exists(path): continue
    if name in sys.modules: del sys.modules[name]
    importlib.import_module(name)
    mod = dict(format='fringe-module', formatVersion=1, author=AUTHOR, **common.MOD)
    keys = calc_keys(path)
    for u in mod['units']:
        for qq in u['questions']:
            if qq['type'] == 'numeric' and keys.get(qq['id']):
                x, rad = keys[qq['id']]
                qq['solution'] += f"\n\n🧮 **On the calculator** ({'RAD' if rad else 'DEG'} mode): `{x}`"
    ids = collections.Counter(qq['id'] for u in mod['units'] for qq in u['questions'])
    assert all(v == 1 for v in ids.values()), [k for k, v in ids.items() if v > 1]
    out = os.path.join(HERE, '..', mod['id'] + '.fringe.json')
    import gloss_bench
    mod['glossary'] = dict(gloss_bench.GLOSS)
    for u in mod['units']:
        for l in u['lessons']:
            if l['id'] in gloss_bench.KEYS: l['key'] = gloss_bench.KEYS[l['id']]
    common.LINT(mod)
    common.SYMCHECK(mod)
    json.dump(mod, open(out, 'w'), ensure_ascii=False, indent=1)
    t = collections.Counter(qq['type'] for u in mod['units'] for qq in u['questions'])
    print(mod['id'], len(mod['units']), 'units', sum(len(u['lessons']) for u in mod['units']), 'lessons', dict(t), os.path.getsize(out)//1024, 'KB')
