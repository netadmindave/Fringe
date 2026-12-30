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
def L(lid, title, minutes, body, key=None, symbols=None):
    l = dict(id=lid, title=title, minutes=minutes, body=body.strip('\n'))
    if key: l['key'] = key
    if symbols: l['symbols'] = symbols
    _u()['lessons'].append(l)
def BODY(lid, text, minutes=None):
    for u in MOD['units']:
        for l in u['lessons']:
            if l['id'] == lid:
                l['body'] = text.strip('\n')
                if minutes: l['minutes'] = minutes
                return
    raise KeyError(lid)
def KEY(lid, text):
    for u in MOD['units']:
        for l in u['lessons']:
            if l['id'] == lid: l['key'] = text; return
    raise KeyError(lid)
def GLOSS(d):
    MOD.setdefault('glossary', {}).update(d)
def SYMS(lid, pairs):
    for u in MOD['units']:
        for l in u['lessons']:
            if l['id'] == lid: l.setdefault('symbols', []).extend(pairs); return
    raise KeyError(lid)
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

# ---- symbol coverage check: list math symbols in lessons/prompts with no glossary entry ----
_SKIP = set(r"""\frac \sqrt \text \mathrm \mathcal \operatorname \left \right \cdot \times \pm \approx \le \ge \leq \geq \ne \neq \to \rightarrow \infty \sum \int \prod \partial \sin \cos \tan \ln \log \exp \arg \max \min \lim \quad \qquad \, \; \! \ \big \Big \bigg \langle \rangle \propto \sim \equiv \circ \degree \dots \cdots \ldots \mid \oplus \hbar \pi \tfrac \dfrac \overline \bar \hat \tilde \vec \mathbf \boldsymbol \displaystyle \begin \end \pmatrix \text{ \% \dot \ddot \gg \ll \gtrsim \lesssim \Delta \nabla \in \prime \star \ast \mathcal""".split())
def _norm(t):
    t = _re.sub(r"\s+", "", t); t = _re.sub(r"_\{([A-Za-z0-9])\}", r"_\1", t); return t
def SYMCHECK(mod, show=True):
    g = {_norm(k) for k in mod.get('glossary', {})}
    texts = []
    for u in mod['units']:
        for l in u['lessons']:
            texts.append((l['id'], l['body'] + ' ' + l.get('key', ''), {_norm(k) for k, _ in l.get('symbols', [])}))
    miss = {}
    for lid, t, extra in texts:
        m = ' '.join(a or b for a, b in _re.findall(r"\$\$([\s\S]+?)\$\$|\$([^$\n]+?)\$", t))
        m = _re.sub(r"\\(text|mathrm|operatorname)\{[^}]*\}", " ", m)
        for tok in _re.findall(r"(\\[A-Za-z]+|(?<![A-Za-z\\])[A-Za-z](?![A-Za-z]))(_(?:\{[^}]*\}|[A-Za-z0-9]))?", m):
            sym = tok[0] + (tok[1] or ''); base = tok[0]
            if base in _SKIP or sym in _SKIP: continue
            ns = _norm(sym)
            if ns in g or ns in extra or (not tok[1] and base in g): continue
            if tok[1] and (_norm(base) in g) and False: continue
            miss.setdefault(ns, set()).add(lid)
    if show and miss:
        print('Symbols without a glossary entry:')
        for k in sorted(miss): print('  ', k, '←', ', '.join(sorted(miss[k]))[:80])
    return miss
