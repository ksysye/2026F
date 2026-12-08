import json,re,glob,math,os,sys
B="/tmp/claude-0/-home-user-2026F/8af027db-002e-5911-ab27-4a355f99d104/scratchpad/bio/"
M={"eye":"19.","dental":"25.","heartsurg":"21.","voice":"24.","cpr":"28.","memory":"32.","lifestyle":"33.","anxiety":"31.","cancer":"30.","forensic":"34.","sleep":"35.","headache":"17.","cardio":"29.","numbers":"20.","wound":"15. 261013","gi":"15. 261008","skin":"26.","recon":"16.","walk":"27.","preg":"2-3.","depress":"22.","his":"23.","genomics":"37.","smoke":"4.","vaccine":"1.","aging":"10.","obesity":"14.","liver":"12.","child":"5. 260915_문진수_어린이","youth":"9.","checkup":"8.","death":"존엄사","sports":"7.","resp":"13.","endo":"18.","allergy":"11.","male":"6."}
def toks(s):
    s=s.lower();w=re.findall(r"[가-힣]{2,}|[a-z0-9]{2,}",s)
    out=set(w)
    for x in w:
        if re.match("[가-힣]",x):
            for i in range(len(x)-1):out.add(x[i:i+2])
    return out
pages={}
for t,p in M.items():
    f=[x for x in glob.glob(B+p+"*.txt")][0]
    pages[t]=(os.path.basename(f),[toks(x) for x in open(f,encoding="utf-8").read().split("\f")])
d=json.load(open("bank/bank_all.json",encoding="utf-8"))
for it in d["items"]:
    f,pg=pages[it["t"]]
    q=toks(it["s"]);df={}
    for tk in q:df[tk]=sum(1 for p in pg if tk in p)
    best=(0,None)
    for i,p in enumerate(pg):
        sc=sum(1/(1+df[tk])*(2 if len(tk)>2 else 1) for tk in q if tk in p)
        if sc>best[0]:best=(sc,i+1)
    it["ref"]=[f,best[1],round(best[0],2)]
json.dump(d,open("bank/bank_ref.json","w",encoding="utf-8"),ensure_ascii=False)
import collections
for t in M:
    print(t,pages[t][0],len(pages[t][1]),sum(1 for i in d["items"] if i["t"]==t))
for it in d["items"][:12]+d["items"][130:136]:print(it["ref"],it["s"][:40])
