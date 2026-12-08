import json,re,html
b=json.load(open("bank/bank_ref.json",encoding="utf-8"))
items=b["items"][:244];T={k:v for k,v in b["topics"].items() if k in set(i["t"] for i in items)}
HI=["eye","dental","heartsurg","voice","cpr","memory","lifestyle","anxiety","cancer","forensic","sleep","headache"]
order=[k for k in HI if k in T]
md=["# 인간생명과학개론 기말 개념 총정리\n","시험 12/10(목) 14:00 · 객관식 · 주제당 2문항.  ★=족보에 직접 나온 주제(우선 암기). 각 줄 앞 `p.N`은 PPT 쪽수(자동 매칭). ⚠는 함정(틀린 진술)과 바로잡은 내용.\n"]
for t in order:
    L=[i for i in items if i["t"]==t]
    if not L:continue
    md.append(f"\n## {'★ ' if t in HI else ''}{T[t]}\n")
    files={i['ref'][0] for i in L if i['ref'][1]}
    src=next(iter(files)) if files else ""
    if src:md.append(f"_출처 PPT: {re.sub(r'.txt$','',src)}_\n")
    def pg(i):return i["ref"][1] or 999
    for i in sorted(L,key=pg):
        p=f"p.{i['ref'][1]}" if i["ref"][1] else "p.?"
        if i["ok"]:md.append(f"- `{p}` {i['s']}")
        else:md.append(f"- `{p}` ⚠ 함정: ~~{i['s']}~~"+(f" → {i['n']}" if i["n"] else ""))
open("개념총정리.md","w",encoding="utf-8").write("\n".join(md)+"\n")
print(len("\n".join(md)))
# html
h=['<title>인생개 개념 총정리</title><meta name="claude:viewport-fit-sides" content="cover"><style>:root{--bg:#f6f7f4;--fg:#1d2420;--mut:#66706a;--line:#dfe3dc;--acc:#1f6f5c;--bad:#b3261e;--card:#fff}@media (prefers-color-scheme:dark){:root:not([data-theme="light"]){--bg:#121715;--fg:#e8ece9;--mut:#9aa69f;--line:#2f3a35;--acc:#4fc3a1;--bad:#ff8a80;--card:#1b221f;color-scheme:dark}}:root[data-theme="dark"]{--bg:#121715;--fg:#e8ece9;--mut:#9aa69f;--line:#2f3a35;--acc:#4fc3a1;--bad:#ff8a80;--card:#1b221f;color-scheme:dark}body{background:var(--bg);color:var(--fg);font:16px/1.6 "Noto Sans KR",system-ui,sans-serif;padding-block:16px;padding-left:max(16px,env(safe-area-inset-left,0px));padding-right:max(16px,env(safe-area-inset-right,0px))}.w{max-width:760px;margin:0 auto}h1{font-size:22px}h2{font-size:18px;margin:0}details{border:1px solid var(--line);border-radius:10px;background:var(--card);margin:8px 0;padding:10px 14px}summary{cursor:pointer;font-weight:600}li{margin:5px 0}code{color:var(--acc);font-size:12px;margin-right:6px}.x{color:var(--bad)}.s{color:var(--mut);font-size:13px}nav{display:flex;flex-wrap:wrap;gap:6px;margin:10px 0}nav a{font-size:13px;color:var(--acc)}</style><div class="w"><h1>인간생명과학개론 기말 개념 총정리</h1><div class="s">12/10(목) 14:00 · 객관식 · 주제당 2문항. ★=족보 직접 출제. p.N = PPT 쪽수(자동 매칭, 틀릴 수 있음). ⚠ = 함정.</div>']
for t in order:
    L=[i for i in items if i["t"]==t]
    if not L:continue
    files={i['ref'][0] for i in L if i['ref'][1]};src=re.sub(r'.txt$','',next(iter(files))) if files else ""
    h.append(f'<details {"open" if t==order[0] else ""}><summary>{"★ " if t in HI else ""}{html.escape(T[t])} ({len(L)})</summary><div class="s">{html.escape(src)}</div><ul>')
    for i in sorted(L,key=lambda i:i["ref"][1] or 999):
        p=f"p.{i['ref'][1]}" if i["ref"][1] else "p.?"
        if i["ok"]:h.append(f"<li><code>{p}</code>{html.escape(i['s'])}</li>")
        else:h.append(f"<li><code>{p}</code><span class='x'>⚠ 함정:</span> <s>{html.escape(i['s'])}</s>"+(f" → {html.escape(i['n'])}" if i["n"] else "")+"</li>")
    h.append("</ul></details>")
h.append("</div>")
open("guide.html","w",encoding="utf-8").write("\n".join(h))
