import json,re,html
b=json.load(open("bank/bank_ref.json",encoding="utf-8"))
T=b["topics"];items=b["items"]
for n,i in enumerate(items):i["n0"]=n
JOK=items[:244]  # 족보 PDF에서 옮긴 문항
HI=["voice","eye","dental","heartsurg","cpr","memory","lifestyle","anxiety","cancer","forensic","sleep","headache"]
MID=["vaccine","depress","genomics","wound","endo","walk","liver","gi","resp","death","child","cardio"]
REP="""## 0. 먼저 이것부터 (족보와 2024-1 중간고사 회상에 둘 다 나오는 것)
- **성대 길이**: 성대는 점막(상피) 진동으로 소리를 만든다 / 성대가 길면 낮은 소리 / 여성 성대가 더 짧다 / 고음은 긴장도↑ / ⚠ **저음 때 성대가 길어진다 = 틀린 문장**
- **불안**: ⚠ "불안수준이 높으면 안전상황 학습능력이 높고 불확실성에 감소된 반응" = 틀림 (실제: 안전 학습↓, 불확실성에 과민)
- **두통**: 가장 흔한 두통 = 긴장형 두통 / 진통제는 필요한 만큼 적극적으로, 너무 많이는 안 됨 / 안 먹고 참는 것은 올바른 행동 아님
- **사망원인 1위 = 악성신생물(암)**, 의사조력자살(PAS) = 의사가 약물 제공 + 환자가 직접 복용
- **사람 보행**: 앞뒤가 아니라 회전을 포함한 **3차원 운동**, 전신 운동
- **간·간이식**: 간 기능 전부(해독·단백질·담즙·글리코겐·케톤체·갑상선호르몬 활성화·미네랄 저장) + 생체 간이식 기증이 많은 나라 = 한국, 터키, 사우디
- **암 예방법 틀린 것 찾기**, **상처관리 틀린 것 찾기**(습윤드레싱·세척=생리식염수·소독 아님)
- **호흡기 사례**: 평소 멀쩡, 감기 때 악화, 밤 기침, 쌕쌕거림, 젊은 여성 → **천식**
- **MMR·수두 같은 생백신은 임신 가능성 있으면 주의(임신 4주 전 종료)**, 성인 백신은 연령대별 권장을 외우기
- **우울증 CBT 목적** = 부정적 사고 고치기 / 우울증 진단 기준에 **스트레스 강도·요인 유무는 포함 안 됨**(2주 이상, 9증상 중 5개 이상, 기능저하)
- **갑상선기능저하증 사례**: 추위 탐·체중 증가·피로·변비 (식욕은 감소) / **당뇨 진단**: 공복혈당 126 이상, 경구당부하·무작위 혈당 200 이상, HbA1c 6.5 이상 (※ 이 수치는 일반 기준이라 PPT로 확인)
- **숫자 문제(1000명 가정)**: 표를 그려 계산 (감염자·비감염자 칸 → 양성/음성 칸 → 비율). 민감도 99%는 감염자 중 양성 비율. 유병률이 주어지면 그걸로 1000명 나누기.
- **유전체학**: 게놈 = 한 사람의 전체 DNA(30억 염기쌍 한 벌, 두 벌 = 60억) / 유전자는 전체의 2% / 1000달러 게놈 / 정밀의학
- **요로감염·성접촉감염**(2024 중간): 구강성교도 안전하지 않다 / 방광염을 치료 안 해도 대부분 전신염증이 되지는 않는다 → 이 두 문장이 '틀린 것'으로 출제 (※ 내 자료에 해당 PPT 요약이 없어 이 둘만 회상 내용 기준)
"""
def sec(keys,title):
    out=[f"\n## {title}\n"]
    for t in keys:
        L=[i for i in items if i["t"]==t and (i in JOK or t in MID)]
        L=[i for i in L if (t in HI and i["n0"]<244) or t in MID]
        if not L:continue
        out.append(f"\n### {T[t]}")
        tr=[i for i in L if not i["ok"]];ok=[i for i in L if i["ok"]]
        cap=4 if t in HI else 3
        L=tr[:6 if t in HI else 3]+ok[:cap]
        for i in sorted(L,key=lambda i:i["ref"][1] or 999):
            p=f"p.{i['ref'][1]}" if i["ref"][1] else "p.?"
            out.append(f"- `{p}` "+(i["s"] if i["ok"] else f"⚠ ~~{i['s']}~~"+(f" → {i['n']}" if i["n"] else "")))
    return out
md=["# 인생개 기말 핵심 정리 (족보 중심)\n","12/10(목) 14:00 · 객관식. 족보 PDF 45쪽 + 2024-1 중간고사 회상 기준으로만 추렸어요. p.N = PPT 쪽수(자동 매칭).\n",REP]
md+=sec(HI,"1. 족보 핵심 (족보에 직접 나온 12개 주제)")
md+=sec(MID,"2. 중간고사 회상 + 후반 강의 핵심")
open("핵심정리.md","w",encoding="utf-8").write("\n".join(md)+"\n")
# html from md (simple)
def inline(s):
    s=html.escape(s);s=re.sub(r"\*\*(.+?)\*\*",r"<b>\1</b>",s);s=re.sub(r"~~(.+?)~~",r"<s>\1</s>",s);s=re.sub(r"`(.+?)`",r"<code>\1</code>",s);return s
h=['<title>인생개 핵심 정리</title><meta name="claude:viewport-fit-sides" content="cover"><style>:root{--bg:#f6f7f4;--fg:#1d2420;--mut:#66706a;--line:#dfe3dc;--acc:#1f6f5c}@media (prefers-color-scheme:dark){:root:not([data-theme="light"]){--bg:#121715;--fg:#e8ece9;--mut:#9aa69f;--line:#2f3a35;--acc:#4fc3a1;color-scheme:dark}}:root[data-theme="dark"]{--bg:#121715;--fg:#e8ece9;--mut:#9aa69f;--line:#2f3a35;--acc:#4fc3a1;color-scheme:dark}body{background:var(--bg);color:var(--fg);font:16px/1.6 "Noto Sans KR",system-ui,sans-serif;padding-block:16px;padding-left:max(16px,env(safe-area-inset-left,0px));padding-right:max(16px,env(safe-area-inset-right,0px))}.w{max-width:760px;margin:0 auto}h1{font-size:22px}h2{font-size:19px;margin:24px 0 6px;border-top:1px solid var(--line);padding-top:12px}h3{font-size:16px;margin:16px 0 4px;color:var(--acc)}li{margin:5px 0}code{color:var(--acc);font-size:12px;margin-right:4px}ul{padding-left:20px}</style><div class="w">']
inul=False
for line in md:
  for l in line.split("\n"):
    if l.startswith("- "):
        if not inul:h.append("<ul>");inul=True
        h.append("<li>"+inline(l[2:])+"</li>");continue
    if inul:h.append("</ul>");inul=False
    if l.startswith("# "):h.append("<h1>"+inline(l[2:])+"</h1>")
    elif l.startswith("## "):h.append("<h2>"+inline(l[3:])+"</h2>")
    elif l.startswith("### "):h.append("<h3>"+inline(l[4:])+"</h3>")
    elif l.strip():h.append("<p>"+inline(l)+"</p>")
if inul:h.append("</ul>")
h.append("</div>")
open("core.html","w",encoding="utf-8").write("\n".join(h))
print(sum(1 for l in "\n".join(md).split("\n") if l.startswith("- ")))
