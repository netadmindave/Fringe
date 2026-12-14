def mcq(id,prompt,choices,answer,explain='',d=1,tags=None):
    q=dict(id=id,type='mcq',prompt=prompt,choices=choices,answer=answer,explain=explain,difficulty=d)
    if tags:q['tags']=tags
    return q
def tf(id,prompt,answer,explain='',d=1):
    return dict(id=id,type='tf',prompt=prompt,answer=answer,explain=explain,difficulty=d)
def num(id,prompt,answer,unit='',explain='',tol=0.02,d=2,atol=None):
    q=dict(id=id,type='numeric',prompt=prompt,answer=answer,unit=unit,explain=explain,difficulty=d,tol=tol)
    if atol is not None:q['atol']=atol;q.pop('tol')
    return q
def oral(id,prompt,model,keypoints,followups=None,d=2):
    return dict(id=id,type='oral',prompt=prompt,model=model,keypoints=keypoints,followups=followups or [],difficulty=d)
def lesson(id,title,minutes,body):
    return dict(id=id,title=title,minutes=minutes,body=body.strip('\n'))
def unit(id,title,icon,summary,lessons,questions):
    return dict(id=id,title=title,icon=icon,summary=summary,lessons=lessons,questions=questions)
