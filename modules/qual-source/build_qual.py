import os,json,importlib,collections,glob,sys
D=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,D)
def load(course):
    out={}
    for f in sorted(glob.glob(os.path.join(D,f'c{course}*.py'))):
        m=importlib.import_module(os.path.basename(f)[:-3])
        for n,q,a,fix in m.C: out[n]=(q,a,fix)
    return out
R=lambda a,b:list(range(a,b+1))
PLAN={
'5312':('OSE 5312 · Light–matter interaction','⚛️',[
 ('Dielectric response & the Lorentz model','🎻',R(1,20)),
 ('Drude metals & plasmonics','🪙',R(21,30)+R(141,150)+R(181,190)),
 ('Kramers–Kronig, dispersion & scattering','🌈',R(31,40)+R(191,192)+R(197,198)),
 ('Nonlinear optics','✴️',R(41,50)+R(121,130)+[199]),
 ('Quantum mechanics & selection rules','🔬',R(51,60)+R(161,170)),
 ('Einstein coefficients & lasers','🔴',R(61,80)+R(193,196)),
 ('Molecules, Raman & Debye relaxation','🧪',R(81,100)+R(111,120)),
 ('Phonons & semiconductors','💎',R(101,110)+R(131,140)),
 ('Blackbody radiation','🔥',R(151,160)),
 ('Magneto-optics & chirality','🧲',R(171,180)+[200])]),
'6111':('OSE 6111 · Optical wave propagation','🌊',[
 ('Oscillations, waves & interfaces','〰️',R(1,50)),
 ('Vector calculus','➗',R(51,100)),
 ("Maxwell's equations & boundary conditions",'⚡',R(101,150)),
 ('Waves, beams & polarization in LHI media','🎯',R(151,200)),
 ('Waveguides & modes','🛤️',R(201,250)),
 ('DFT & sampling','📊',R(251,300))]),
'6115':('OSE 5115/6115 · Interference, diffraction & coherence','🌀',[
 ('Wave & EM fundamentals','📐',R(1,20)),
 ('Polarization','↕️',R(21,30)),
 ('Interference & interferometers','🔀',R(31,40)),
 ('Diffraction & gratings','🔆',R(41,50)),
 ('Fourier optics','🔭',R(51,60)),
 ('Dispersion & fiber optics','🧵',R(61,90)),
 ('Nonlinear & ultrafast optics','⚡',R(91,100)+R(131,140)+R(151,160)),
 ('Coherence & photodetection','📡',R(101,120)),
 ('Lasers','🔴',R(121,130)),
 ('Integrated & quantum photonics','🔲',R(141,150)+R(161,170)+R(191,200)),
 ('Microscopy & adaptive optics','🔬',R(171,190))]),
'6211':('OSE 6211 · Imaging & optical systems','📷',[
 ('Linear algebra for optics','🧮',R(1,10)),
 ('Coherent & incoherent imaging','🖼️',R(11,30)),
 ('Coherence in imaging','🌀',R(31,40)),
 ('Aberrations','🎯',R(41,50)),
 ('Polarization optics','↕️',R(51,60)),
 ('Detectors & sampling','📸',R(61,80)+R(171,180)),
 ('Radiometry & information','💡',R(81,100)),
 ('3D, computational imaging & tomography','🧊',R(101,120)+R(141,150)),
 ('Adaptive optics & interferometry','🪞',R(121,140)),
 ('Nonlinear & ultrafast imaging','⚡',R(151,170)),
 ('Optical engineering & lens design','🔧',R(181,200))]),
}
units=[];used=collections.Counter();nfix=0
for course,(ctitle,cicon,groups) in PLAN.items():
    cards=load(course)
    for gi,(title,icon,nums) in enumerate(groups):
        qs=[]
        for n in nums:
            q,a,fix=cards[n];used[(course,n)]+=1
            item=dict(id=f'q{course}-{n}',type='card',prompt=q,answer=a,difficulty=1,tags=[course])
            if fix: item['fix']=fix;nfix+=1
            qs.append(item)
        units.append(dict(id=f'u{course}-{gi+1}',title=title,icon=icon,summary=f'{ctitle} · {len(qs)} cards',lessons=[],questions=qs))
    missing=[n for n in cards if used[(course,n)]==0];dup=[k for k,v in used.items() if v>1]
    assert not missing and not dup,(course,missing,dup)
extra=os.path.join(D,'problems.json')
images={}
if os.path.exists(extra):
    ex=json.load(open(extra));units+=ex['units'];images=ex.get('images',{})
mod=dict(format='fringe-module',formatVersion=1,id='creol-qual-review',title='CREOL Qual Review',icon='🎓',color='#ffb547',
 moduleVersion=os.environ.get('QV','1.0.0'),author='Built from the OSE 5312 / 6111 / 5115 / 6211 question banks and past exams',
 description=r"Review for the CREOL Optics PhD qualifying exam: light–matter interaction (5312), wave propagation (6111), interference/diffraction/coherence (5115/6115) and imaging systems (6211). Every source answer was rewritten with the missing equations restored; cards marked ⚠️ fix an error in the original. Includes 64 fully worked problems from 8 past exams (2017–2021) with figures.",
 units=units)
if images: mod['images']=images
out=os.path.join(D,'..','creol-qual-review.fringe.json')
with open(out,'w') as f: json.dump(mod,f,ensure_ascii=False,indent=1)
t=collections.Counter(q['type'] for u in units for q in u['questions'])
print(len(units),'units',dict(t),'fixes',nfix,os.path.getsize(out)//1024,'KB')
