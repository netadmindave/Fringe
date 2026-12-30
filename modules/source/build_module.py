import os,json,u1,u2,u3,collections
units=u1.U+u2.U+u3.U
from hints import HINTS
import sol1,sol2,sol3,sol4,sol5
SOL={**sol1.S,**sol2.S,**sol3.S,**sol4.S,**sol5.S}
for u in units:
  for q in u['questions']:
    if q['type']=='oral':
      kp=q['keypoints'];q['hint']=f"Aim for about {len(kp)} points. Start with: {kp[0]}"
    else:
      q['hint']=HINTS.pop(q['id']);q['solution']=SOL.pop(q['id']);q['kind']='math' if q['type']=='numeric' else 'concept'
from mcqfix import F
for u in units:
  for q in u['questions']:
    if q['type']=='mcq':
      ch=F.pop(q['id']);assert len(set(ch))==4,q['id'];q['choices']=list(ch);q['answer']=0
assert not F,F.keys()
assert not HINTS,HINTS.keys()
assert not SOL,SOL.keys()
mod=dict(format='fringe-module',formatVersion=1,id='optics-heterodyne-bench',
 title='Optics for the dn/dT Bench',icon='🔬',color='#3fd0ff',moduleVersion='1.4.0',author='Built for Dave · CREOL',
 description=r"Frequency combs, beat notes, laser locking, AOMs, RF, phase noise, IQ, Mach–Zehnder interferometry, photodetection, refractive index and dn/dT, uncertainty, fiber, cryogenics, DSP, and the end-to-end committee story, all tied to your GPS-referenced comb + cryogenic heterodyne MZI experiment.",
 units=units)
import gloss,glob,importlib,sys
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','bench-source'))
BODIES={}
for fn in sorted(glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)),'rewrite*.py'))):
  BODIES.update(importlib.import_module(os.path.basename(fn)[:-3]).B)
for u in units:
  for l in u['lessons']:
    if l['id'] in BODIES: l['body']=BODIES.pop(l['id']).strip()
assert not BODIES,BODIES.keys()
mod['glossary']=dict(gloss.GLOSS)
for u in units:
  for l in u['lessons']:
    if l['id'] in gloss.KEYS: l['key']=gloss.KEYS[l['id']]
    if l['id'] in gloss.SYMS: l['symbols']=gloss.SYMS[l['id']]
import common
common.LINT(mod);common.SYMCHECK(mod)
ids=collections.Counter(q['id'] for u in units for q in u['questions'])
assert all(v==1 for v in ids.values()),[k for k,v in ids.items() if v>1]
for u in units:
  for q in u['questions']:
    if q['type']=='mcq': assert 0<=q['answer']<len(q['choices']),q['id']
with open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','optics-heterodyne-bench.fringe.json'),'w') as f: json.dump(mod,f,ensure_ascii=False,indent=1)
t=collections.Counter(q['type'] for u in units for q in u['questions'])
print(len(units),'units',sum(len(u['lessons']) for u in units),'lessons',dict(t))
