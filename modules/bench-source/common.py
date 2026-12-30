"""Tiny DSL for the bench-equipment modules. Each module file calls begin(), then U()/L()/MC()/TF()/NQ()/OR()
as top-level statements, so build_bench.py can also read NQ answer expressions to make calculator keystrokes."""
from math import pi, sqrt, log10, log, exp, sin, cos, tan, asin, acos, atan, radians, degrees, erf
c = 299792458.0; h = 6.62607015e-34; hb = h/(2*pi); q = 1.602176634e-19; kB = 1.380649e-23
MOD = {}
def begin(mid, title, icon, color, version, description):
    MOD.clear(); MOD.update(id=mid, title=title, icon=icon, color=color, moduleVersion=version, description=description, units=[], diagrams={})
def _u(): return MOD['units'][-1]
def U(uid, title, icon, summary):
    MOD['units'].append(dict(id=uid, title=title, icon=icon, summary=summary, lessons=[], questions=[]))
def L(lid, title, minutes, body):
    _u()['lessons'].append(dict(id=lid, title=title, minutes=minutes, body=body.strip('\n')))
def MC(qid, prompt, correct, d1, d2, d3, sol, hint, d=1):
    ch = [correct, d1, d2, d3]; assert len(set(ch)) == 4, qid
    _u()['questions'].append(dict(id=qid, type='mcq', prompt=prompt, choices=ch, answer=0, difficulty=d, kind='concept', solution=sol.strip(), hint=hint))
def TF(qid, prompt, answer, sol, hint, d=1):
    _u()['questions'].append(dict(id=qid, type='tf', prompt=prompt, answer=bool(answer), difficulty=d, kind='concept', solution=sol.strip(), hint=hint))
def NQ(qid, prompt, ans, unit, sol, hint, tol=0.02, d=2):
    _u()['questions'].append(dict(id=qid, type='numeric', prompt=prompt, answer=float(ans), unit=unit, tol=tol, difficulty=d, kind='math', solution=sol.strip(), hint=hint))
def OR(qid, prompt, model, keypoints, d=2):
    _u()['questions'].append(dict(id=qid, type='oral', prompt=prompt, model=model.strip(), keypoints=keypoints, followups=[], difficulty=d,
                                 hint=f"Aim for about {len(keypoints)} points. Start with: {keypoints[0]}"))

import diagrams as _dg
def DG(key):
    """Register a diagram for this module; returns the [[diagram:key]] token for lessons."""
    MOD['diagrams'][key] = _dg.ALL[key](); return f'[[diagram:{key}]]'
def DQ(prefix, key, roles):
    """One 'name the hidden block' question per (label, hint, why) triple in roles."""
    D = MOD['diagrams'][key]; labels = [b['label'] for b in D['boxes']]
    for i, (lab, hint, why) in enumerate(roles):
        k = labels.index(lab)
        _u()['questions'].append(dict(id=f'{prefix}-{i+1}', type='diagram', diagram=key, ask=k, difficulty=1, kind='concept',
            prompt=f"**{D['title']}**: which block is hidden?", hint=hint, solution=f"**{lab}.** {why}"))

# ---- build-19 question types and module sims ----
def MU(qid, prompt, choices, answers, sol, hint=None, d=1):
    q = dict(id=qid, type='multi', prompt=prompt, choices=choices, answers=answers, difficulty=d, kind='concept', solution=sol.strip())
    if hint: q['hint'] = hint
    _u()['questions'].append(q)
def ORD(qid, prompt, items, sol, d=1, hint=None):
    q = dict(id=qid, type='order', prompt=prompt, items=items, difficulty=d, kind='concept', solution=sol.strip())
    if hint: q['hint'] = hint
    _u()['questions'].append(q)
def MAT(qid, prompt, pairs, sol, d=1):
    _u()['questions'].append(dict(id=qid, type='match', prompt=prompt, pairs=pairs, difficulty=d, kind='concept', solution=sol.strip()))
def CARD(qid, front, back, d=1):
    _u()['questions'].append(dict(id=qid, type='card', prompt=front, answer=back.strip(), difficulty=d, kind='concept'))
def NT(qid, prompt, vars, expr, unit, sol, hint, tol=0.01, let=None, d=2):
    q = dict(id=qid, type='numeric', kind='math', prompt=prompt, vars=vars, expr=expr, unit=unit, tol=tol, difficulty=d, solution=sol.strip(), hint=hint)
    if let: q['let'] = let
    _u()['questions'].append(q)
def SIM(sid, **spec):
    MOD.setdefault('sims', {})[sid] = spec; return f'[[sim:{sid}]]'

# ---- authoring lint: every question must stand alone (questions are shuffled and drilled one at a time) ----
import re as _re
_DEP = _re.compile(r"\b(same (model|formula|medium|prism|setup|sample|fiber|numbers|values|situation|system|budget|readings|points|terms|contributions|two|four|five|\d+)|previous|preceding|earlier (result|question|answer)|that (prism|approach|etalon|result|plate|lens|budget|setup)|those (\d+|ten|readings|values|numbers|points)|using the (previous|last|above)|as above|^now\b|^then\b)", _re.I)
def LINT(mod):
    bad = [(q['id'], q['prompt'][:90]) for u in mod['units'] for q in u['questions'] if _DEP.search(q.get('prompt', ''))]
    if bad:
        raise SystemExit('Questions that depend on other questions (restate all values instead):\n' + '\n'.join(f'  {i}: {p}' for i, p in bad))
