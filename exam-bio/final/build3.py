import re,json
exec(open('build2.py').read())
def parse(p):
    p=re.sub(r'^\s*(\d{1,2}\s*[.．]|주관식\s*\d*\)?\.?)\s*','',p.strip())
    m=re.search(r'(?:^|\n|\s)1\)\s',p)
    if not m:return None
    stem=p[:m.start()].strip()
    rest=p[m.start():]
    parts=re.split(r'(?:(?<=\s)|^|(?<=\n))(?=[1-5]\)\s?)',rest)
    ch=[];exp=1
    for x in parts:
        x=x.strip()
        mm=re.match(r'([1-5])\)\s*(.*)',x,re.S)
        if mm and int(mm.group(1))==exp:ch.append(re.sub(r'\s+',' ',mm.group(2)).strip());exp+=1
        elif ch and x:ch[-1]+=' '+re.sub(r'\s+',' ',x)
    if len(ch)<2 or not stem:return None
    return re.sub(r'\s+',' ',stem),ch
Q=[]
for q in qs18:
    n=int(re.match(r'\s*(\d+)',q).group(1));r=parse(q)
    if not r:continue
    k=key18.get(n);a=int(k[0]) if k else 0
    Q.append(dict(g='A',src='2018-1 중간 '+str(n)+'번',q=r[0],c=r[1],a=a,u='?' in (k or '')))
for p,ys in uni.values():
    r=parse(p)
    if not r:continue
    Q.append(dict(g='B',src=', '.join(dict.fromkeys(ys)),q=r[0],c=r[1],a=0,u=False))
for t_,q,ch,a,n in gen:
    Q.append(dict(g='C',src=t_,q=q,c=ch,a=a,u=False,n=n))
print({g:sum(1 for x in Q if x['g']==g) for g in 'ABC'})
json.dump(Q,open('qdata.json','w'),ensure_ascii=False)
