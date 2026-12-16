import json,os,re,base64,glob,runpy
B='/home/claude/qual'
files=['p2017jun','p2018jan','p2018jun','p2019jan','p2019may','p2020jan','p2020aug','p2021jan']
ex={}
for f in files:
    g=runpy.run_path(f'{B}/prob/{f}.py');ex[g['EXAM'][0]]=(g['EXAM'][1],g['P'])
units=[];imgs={};used=set()
for key,(name,P) in ex.items():
    qs=[]
    for p in P:
        if 'ref' in p:
            rk,rn=p['ref'];rname,rP=ex[rk];src=[x for x in rP if x['n']==rn][0]
            p=dict(src,n=p['n'],statement=f"*Repeat of {rname} Problem {rn}.*\n\n"+src['statement'])
        for m in re.findall(r'img:([\w-]+)',p['statement']+p['solution']):used.add(m)
        qs.append(dict(id=f"pe{key}-{p['n']}",type='oral',problem=True,kind='math',difficulty=3,
            prompt=f"**Problem {p['n']} · {p['title']}** ({p['topic']})\n\n"+p['statement'],
            model=p['solution'],keypoints=p['answers'],tags=['past-exam',key,p['topic']]))
    units.append(dict(id=f'upe{key}',title=f'Past exam · {name}',icon='📝',summary=f'{len(qs)} worked problems from the {name} qualifying exam',lessons=[],questions=qs))
for m in sorted(used):
    fn=f'{B}/figs/{m}.png';assert os.path.exists(fn),m
    imgs[m]='data:image/png;base64,'+base64.b64encode(open(fn,'rb').read()).decode()
out='/home/claude/fringe-repo/modules/qual-source/problems.json'
json.dump(dict(units=units,images=imgs),open(out,'w'),ensure_ascii=False)
print(len(units),'units',sum(len(u['questions']) for u in units),'problems',len(imgs),'images',os.path.getsize(out)//1024,'KB')
missing=[os.path.basename(f)[:-4] for f in glob.glob(f'{B}/figs/*.png') if os.path.basename(f)[:-4] not in used];print('unused figs',missing)
