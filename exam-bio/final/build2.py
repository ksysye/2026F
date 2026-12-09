import re,json,html,random,collections
S='/tmp/claude-0/-home-user-2026F/8af027db-002e-5911-ab27-4a355f99d104/scratchpad/'
E=html.escape
def norm(s):return re.sub(r'[^가-힣A-Za-z]','',s)[:24]
# ---- 2018 verbatim
t=open(S+'exam2018.txt').read()
t=re.sub(r'\n- \d+ -\n','\n',t)
i=t.index('1. 매복')
body=t[i:]
main,_,subj=body.partition('주관식 문제 및 답안지')
qs18=re.split(r'\n\s*(?=\d{1,2}\s*[.．]\s*)',main)
qs18=[q.strip() for q in qs18 if q.strip()]
key18={1:'2',3:'5',4:'3 (?)',5:'5 (?)',6:'2',7:'2',8:'5',9:'4',10:'2',11:'1',12:'4',13:'5',14:'3',15:'1',16:'5 (?)',17:'2',19:'3',21:'5',22:'3',23:'3',24:'2 (?)',25:'4',26:'2',27:'3',28:'4',29:'4',30:'1',31:'5',32:'3',33:'1',34:'5',35:'5',36:'2',37:'2',38:'1',39:'3'}
seen=set(norm(re.sub(r'^\d+[.．]\s*','',q)) for q in qs18)
# ---- old exams
OUT=S+'hwp_out/'
names={0:'2014-1 중간',1:'2014-1 기말',2:'2014-2 중간',3:'2014-2 기말',4:'2015-1 중간',5:'2015-1 기말',6:'2015-2 중간',7:'2015-2 기말',8:'2016-1 중간'}
uni=collections.OrderedDict()
for n in range(9):
    tx=open(OUT+f'{n}.c').read()
    tx=re.sub(r'[ \t]+',' ',tx)
    parts=re.split(r'\n\s*(?=(?:주관식\s*\d*\)?\.?\s*|\d{1,2}[.．]\s))',tx)
    for p in parts:
        p=p.strip()
        if not re.match(r'(\d{1,2}[.．]\s|주관식)',p) or len(p)<25:continue
        p='\n'.join(l for l in p.split('\n') if l.strip() and not re.search(r'학년도|학기 (중간|기말)고사',l))
        k=norm(re.sub(r'^(\d+[.．]|주관식\s*\d*\)?\.?)\s*','',p))
        if len(k)<8 or k in seen:continue
        if k in uni:uni[k][1].append(names[n]);
        else:uni[k]=[p,[names[n]]]
print(len(qs18),len(uni))
# ---- generated from passages
B=json.load(open('../bank/bank_all.json'))
items=B['items'];tp=B['topics']
random.seed(7)
by=collections.defaultdict(list)
for it in items:by[it['t']].append(it)
gen=[]
for t_,L in by.items():
    T=[x for x in L if x['ok']];F=[x for x in L if not x['ok']]
    for _ in range(3):
        if len(T)>=1 and len(F)>=3 and random.random()<.5 or (len(T)<3 and len(F)>=1 and len(T)>=3):pass
        if len(T)>=1 and len(F)>=3:
            a=random.choice(T);w=random.sample(F,3);ch=[a]+w;random.shuffle(ch)
            gen.append((tp.get(t_,t_),'다음 중 옳은 것은?',[c['s'] for c in ch],ch.index(a)+1,a.get('n','')));T=[x for x in T if x is not a]
        if len(F)>=1 and len(T)>=3:
            a=random.choice(F);w=random.sample([x for x in T],3);ch=[a]+w;random.shuffle(ch)
            gen.append((tp.get(t_,t_),'다음 중 옳지 않은 것은?',[c['s'] for c in ch],ch.index(a)+1,a.get('n','')));F=[x for x in F if x is not a]
print(len(gen))
# ---- html
h=['<meta charset=utf-8><style>body{font:11px/1.45 sans-serif;margin:0}h1{font-size:19px}h2{font-size:14px;margin:16px 0 6px;border-bottom:1px solid #888}h3{font-size:12px;margin:10px 0 2px;color:#444}pre{font:inherit;white-space:pre-wrap;margin:0 0 7px}.q{page-break-inside:avoid;margin:0 0 7px}.t{color:#666;font-size:9.5px}.c{margin-left:12px}</style>']
h.append('<h1>인생개 족보 문제 총정리</h1><p>시험 12/10(목) 14:00 · 83동 404호. <b>PART A·B는 족보 원문 그대로</b>, <b>PART C는 족보 내용에서 새로 만든 문제</b>입니다. 정답 뒤쪽. (?)=추정, 정답 표시 없음=원본에 객관식 정답 서식만 있어 추출 불가.</p>')
h.append('<h2>PART A. 2018-1 중간고사 (원문)</h2>')
for q in qs18:h.append(f'<pre class=q>{E(q)}</pre>')
h.append('<pre class=q>'+E('주관식 1. 주변의 흔한 흡입성 알레르겐에 대해 면역반응(IgE 매개)을 유발할 수 있는 체질적 소인을 (      )라고 부른다.\n주관식 2. 알레르기 질환에 미치는 환경 영향을 설명하는 가설의 하나인 (      ) 가설로 “농촌에서 자란 아이에서 도시에서 자란 아이보다 알레르기 비염의 발생률이 낮다”라는 관찰을 잘 설명할 수 있다.')+'</pre>')
h.append('<h2>PART A-2. 2024-1 중간 복원 / 족보 PDF 문제 (원문)</h2>')
for q in ['(성인예방접종) 20세 성인 남성한테 필요 없는 예방접종은? / 임신 가능성이 있을 때 특히 유의할 접종은?','(우울증) 인지행동치료의 목적은? / 우울증상을 나누는 기준에 포함되지 않는 것은?','(숫자) 좀비 바이러스 검사를 받은 1000명이 음성으로 나왔고 99% 민감도 검사일 때 실제 감염되었을 확률은 몇 %인가? (주관식 계산)','(내분비) 추위를 많이 타고 체중 증가, 피로, 식욕 감소 → 질환명은? (주관식) / 당뇨병 진단 기준을 쓰시오.','(상처관리) 사진을 보고 올바른 상처 관리법 중 틀린 것은?','(두통) 가장 흔한 두통은? / 두통약 복용에 대한 알맞은 답변은?','(보행) 로봇이 어떤 동물과 가장 비슷하게 걷는가? / 사람은 걸을 때 수직이 아닌 3차원으로 움직인다.','(간) 간의 기능을 쓰시오. / 간이식 기증자가 가장 많은 국가는?','(요로감염·성접촉) 구강성교는 안전하다(틀린 답 찾기) / 방광염을 치료하지 않으면 대부분 전신염증으로 진행한다(틀린 답 찾기).','(암) 암 예방법으로 틀린 것은?','(목과 소리) 성대의 길이에 대한 설명 중 잘못 기술한 것은?\n1) 성대는 점막(상피)의 진동으로 공기의 흐름을 소리로 변환한다.\n2) 성대 전체의 길이가 길면 낮은 소리가 난다.\n3) 일반적으로 여성의 성대는 길이가 남성에 비해 짧다.\n4) 고음을 내기 위해서는 성대의 긴장도를 높여야 한다.\n5) 저음 발성 시에는 성대의 길이가 길어진다.','(불안) 불안증상에 대한 설명으로 맞지 않는 것은? (예: 불안수준이 높은 사람은 안전상황에 대한 학습능력이 높고 불확실성에 대해 감소된 반응을 보인다)','(호흡기) 22세 여자가 두 달 전부터 한번씩 가슴이 답답하고 숨이 잘 안 들이마셔지며 쌕쌕거리는 소리가 난다. 기침 때문에 밤에 잠을 깨고 감기만 들면 심해진다. 가장 가능성 높은 질병은?\n1) 급성 비인두염 2) 인플루엔자 3) 천식 4) 폐결핵 5) 폐렴','(죽음) 사망률 1위는? / Physician assisted suicide의 의미는?','(심장수술, 족보PDF) 청색증 선천성 심장병 아기에게 션트 수술을 성공적으로 시행한 인물은?\n선택지: Blalock / Carpentier / DeBakey / Lillehei / Paget']:
    h.append(f'<pre class=q>{E(q)}</pre>')
h.append('<h2>PART B. 2014~2016 기출 (원문, 2018과 중복 제외 · 반복 출제 연도 표기)</h2>')
for p,ys in uni.values():
    h.append(f'<pre class=q>{E(p)}\n<span class=t>[{", ".join(dict.fromkeys(ys))}]</span></pre>'.replace('&lt;span class=t&gt;','<span class=t>').replace('&lt;/span&gt;','</span>'))
h.append('<h2 style="page-break-before:always">PART C. 족보 내용으로 새로 만든 문제</h2>')
for i,(t_,q,ch,a,n) in enumerate(gen,1):
    h.append(f'<div class=q><b>C{i}. <span class=t>[{E(t_)}]</span> {q}</b>'+''.join(f'<div class=c>{j}) {E(c)}</div>' for j,c in enumerate(ch,1))+'</div>')
h.append('<h2 style="page-break-before:always">정답</h2><h3>PART A (2018)</h3><p>'+' · '.join(f'{k}번 {v}' for k,v in key18.items())+'<br>(2·18·20번 정답 미확정. 주관식: ① 아토피(atopy) ② 위생(hygiene))</p>')
h.append('<h3>PART B 주관식 정답(원본에 있는 것)</h3><p>병기 전이=4기 · Invasion/Metastasis · 3대 치료=수술·방사선·항암제 · 이식관광, 자급자족 · 문맥(portal vein) · 과민성 장증후군 · 항상성 · 엽산 · 불임=12개월 · Overdiagnosis bias · 수분/장 통과 · 대화/노래</p>')
h.append('<h3>PART C</h3><p>'+' · '.join(f'C{i} {g[3]}' for i,g in enumerate(gen,1))+'</p>')
open('final2.html','w').write(''.join(h))
