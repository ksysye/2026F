import json,re,glob,os,sys
B="/tmp/claude-0/-home-user-2026F/8af027db-002e-5911-ab27-4a355f99d104/scratchpad/bio/"
d=json.load(open("bank/bank_ref.json",encoding="utf-8"));EXT={"vaccine","depress","genomics","endo","wound","walk","liver","gi","resp","death","child","cancer","cardio","numbers","male","headache"};d["items"]=[x for n,x in enumerate(d["items"]) if n<244 or x["t"] in EXT];HI=set(i["t"] for i in d["items"]);d["topics"]={k:v for k,v in d["topics"].items() if k in HI}
LEC={}
for it in d["items"]:
    f=it["ref"][0];LEC[f]=1
pages={}
def pg(f):
    if f not in pages:pages[f]=open(B+f,encoding="utf-8").read().split("\f")
    return pages[f]
SHORT=lambda f:re.sub(r"\.txt$","",re.sub(r"^(\d+)\.\s*\d*_?","\\1 ",f))
ex={};items=[]
for it in d["items"]:
    f,p,sc=it["ref"]
    o={"t":it["t"],"ok":it["ok"],"s":it["s"],"n":it["n"]}
    if p and sc>=1.0:
        txt=re.sub(r"\s*\n\s*"," / ",pg(f)[p-1].strip());txt=re.sub(r"(/ )+","/ ",txt)[:420]
        k=f"{f.split('.')[0]}:{p}"
        o["r"]=k;ex[k]={"l":SHORT(f),"p":p,"x":txt}
    items.append(o)
bank={"topics":d["topics"],"items":items,"ex":ex}
s=open("quiz.src.html",encoding="utf-8").read().replace("__BANK__",json.dumps(bank,ensure_ascii=False).replace("<","\\u003c"))
open("quiz.html","w",encoding="utf-8").write(s)
print(len(s),len(ex),sum(1 for i in items if "r" in i),len(items))
