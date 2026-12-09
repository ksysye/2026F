import json,re
exec(open('build3.py').read().split("Q=[]")[0])  # reuse parse/qs18/key18/gen
N=lambda s:re.sub(r'[^가-힣A-Za-z0-9]','',s)
old=json.load(open('oldB.json'))
def match(c,stem):
    s=set(N(x)[:30] for x in c)
    best=None
    for o in old:
        t=set(N(x)[:30] for x in o['c'])
        if len(s&t)>=max(3,len(s)-1) and o['a'] and N(o['q'])[:12]==N(stem)[:12]:
            return o
    return None
Q=[];used=set();fixed=[]
for q in qs18:
    n=int(re.match(r'\s*(\d+)',q).group(1));r=parse(q)
    if not r:continue
    k=key18.get(n);a=int(k[0]) if k else 0;u='?' in (k or '')
    o=match(r[1],r[0])
    if o:
        t=N(o['c'][o['a']-1])[:30]
        for j,x in enumerate(r[1],1):
            if N(x)[:30]==t:
                if j!=a:fixed.append((n,k,j))
                a=j;u=('그림' in r[0]);used.add(id(o));src='2018-1 중간 %d번 (정답: 구 기출 대조)'%n;break
        else:src='2018-1 중간 %d번'%n
    else:src='2018-1 중간 %d번'%n
    Q.append(dict(g='A',src=src,q=r[0],c=r[1],a=a,u=u))
print('2018 정답 수정',fixed)
for o in old:
    if id(o) in used or len(o['q'])<4:continue
    Q.append(dict(g='B',src=', '.join(dict.fromkeys(o['src'])),q=o['q'],c=o['c'],a=o['a'],u=False))
for t_,q,ch,a,n in gen:
    Q.append(dict(g='C',src=t_,q=q,c=ch,a=a,u=False,n=n))
print({g:(sum(1 for x in Q if x['g']==g),sum(1 for x in Q if x['g']==g and x['a'])) for g in 'ABC'})
json.dump(Q,open('qdata.json','w'),ensure_ascii=False)
