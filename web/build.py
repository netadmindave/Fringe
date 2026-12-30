import base64,re,os,sys,json
R=os.path.dirname(os.path.abspath(__file__))
K=R+'/node_modules/katex/dist/'
css=open(K+'katex.min.css').read()
def font(m):
    f=m.group(1)
    if f.endswith('.woff2'):
        return 'url(data:font/woff2;base64,'+base64.b64encode(open(K+'fonts/'+f.split('/')[-1],'rb').read()).decode()+')'
    return ''
# keep only woff2 sources
css=re.sub(r',\s*url\(fonts/[^)]+\.(woff|ttf)\) format\("(woff|truetype)"\)','',css)
css=re.sub(r'url\((fonts/[^)]+\.woff2)\)',font,css)
js=open(K+'katex.min.js').read()
fonts=''
for fam,name in [('OpenDyslexic','opendyslexic'),('Atkinson Hyperlegible','atkinson-hyperlegible'),('Lexend','lexend')]:
    for w in (400,700):
        b64=base64.b64encode(open(f'{R}/fonts/{name}-latin-{w}-normal.woff2','rb').read()).decode()
        fonts+=f"@font-face{{font-family:'{fam}';font-weight:{w};font-style:normal;font-display:swap;src:url(data:font/woff2;base64,{b64}) format('woff2')}}"
css=fonts+css
app=open(R+'/src/app.js').read(); app=app.replace('/*@SIMS@*/',open(R+'/src/sims.js').read()); acss=open(R+'/src/app.css').read()
demo=''
if len(sys.argv)>1: demo='<script>window.DEMO_MODULE='+open(sys.argv[1]).read()+'</script>'
html=f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="theme-color" content="#0b1020"><title>Fringe</title><meta name="claude:search" content="Fringe is a gamified, modular study app. Import JSON learning modules, read lessons with rendered equations and interactive simulators, then earn XP, streaks and badges through quizzes, spaced-repetition review, boss battles and a timed oral-exam committee mode. Dark, mobile-first, like Duolingo for technical subjects."><style>{css}</style><style>{acss}</style></head>
<body><div id="app"></div><script>{js}</script>{demo}<script>{app}</script></body></html>'''
out=os.path.join(R,'..','app','src','main','assets','index.html')
open(out,'w').write(html); print(out,len(html)//1024,'KB')
