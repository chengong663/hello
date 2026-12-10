# -*- coding: utf-8 -*-
from PIL import Image, ImageDraw, ImageFont

BOLD="/usr/share/fonts/opentype/noto-cjk-otf/NotoSansCJKsc-Bold.otf"
REG="/usr/share/fonts/opentype/noto-cjk-otf/NotoSansCJKsc-Regular.otf"
INK="#14181c"; PAPER="#f6f2ea"; ACCENT="#d9482b"; MUTED="#8f8a80"; DARK="#1f2328"
GREEN="#2f7d6b"; GREY="#b9b0a2"

def F(p,s): return ImageFont.truetype(p,s)
def tw(d,t,f):
    b=d.textbbox((0,0),t,font=f); return b[2]-b[0]
def wrap(d,t,f,mw):
    out=[]; cur=""
    for ch in t:
        if ch=="\n": out.append(cur); cur=""; continue
        if tw(d,cur+ch,f)<=mw: cur+=ch
        else: out.append(cur); cur=ch
    if cur: out.append(cur)
    return out

# cover
W,H=1080,460
img=Image.new("RGB",(W,H),INK); d=ImageDraw.Draw(img)
for i in range(0,W,24): d.line([(i,H-1),(i+12,H-1)],fill="#22282e",width=2)
# checklist motif
d.rounded_rectangle([(852,62),(1018,212)],radius=10,outline="#2a3037",width=2)
for k,yy in enumerate([88,124,160]):
    d.rectangle([872,yy,894,yy+22],outline=ACCENT if k==0 else "#3a4148",width=2)
    if k==0:
        d.line([(876,yy+11),(882,yy+18)],fill=ACCENT,width=3)
        d.line([(882,yy+18),(891,yy+6)],fill=ACCENT,width=3)
    d.line([(908,yy+11),(1000,yy+11)],fill="#3a4148",width=3)

fl=F(REG,23); fn=F(BOLD,104); ft=F(BOLD,40); fs=F(REG,23); ff=F(REG,21)
d.text((70,42),"TraeWork · 一个人用 AI 干活",font=fl,fill=MUTED)
x=70
for t,c in [("23 项","#ffffff"),(" → ","#6f6a62"),("7 项",ACCENT)]:
    d.text((x,90),t,font=fn,fill=c); x+=tw(d,t,fn)
d.text((70,240),"复看 2 个小区，评分表错了 7 项",font=ft,fill="#ffffff")
d.text((70,306),"16 项对得上 · 4 项表里没写 · A 只领先 0.1",font=fs,fill="#b7b0a5")
d.text((70,390),"附：复看清单 · 分时段检查表 · 三个坑",font=ff,fill="#8f8a80")
img.save("/workspace/traework-20261210-viewing-review/assets/cover.png")

# compare
W,H=1080,1180
img=Image.new("RGB",(W,H),PAPER); d=ImageDraw.Draw(img)
fk=F(BOLD,21); fh=F(BOLD,43); fsub=F(REG,23)
fleg=F(BOLD,23); fth=F(BOLD,21); fcell=F(REG,21); fnote=F(REG,20)
d.text((65,50),"TRAEWORK · 复看复盘",font=fk,fill="#b0613f")
d.text((65,84),"23 项评分，复看后对了多少",font=fh,fill=DARK)
d.text((65,152),"16 项对得上，7 项对不上",font=fsub,fill="#6b655c")

# stacked bar
bx0,bx1=65,1015; total=bx1-bx0
w1=total*16/23
d.rounded_rectangle([bx0,215,bx0+w1-4,265],radius=8,fill=GREEN)
d.rounded_rectangle([bx0+w1,215,bx1,265],radius=8,fill=ACCENT)
d.text((bx0+w1/2,292),"16 项准",font=fleg,fill=GREEN,anchor="ma")
d.text((bx0+w1+(bx1-bx0-w1)/2,292),"7 项偏差",font=fleg,fill=ACCENT,anchor="ma")

# table
cols=[65,300,540,800,1015]
hy=345
d.rounded_rectangle([cols[0],hy,cols[4],hy+62],radius=10,fill=DARK)
for xx,lab in [(cols[0],"维度"),(cols[1],"表上"),(cols[2],"现场"),(cols[3],"差在哪")]:
    d.text((xx+16,hy+31),lab,font=fth,fill="#ffffff",anchor="lm")
rows=[
    ("采光 A","4 分","下午要开灯","上午拍的"),
    ("噪音 B","4 分","晚上最多 2 分","白天听的"),
    ("通勤 A","25 分钟","34 分钟","平峰查的"),
    ("水压 B","未评","洗澡要等","表里没这项"),
    ("信号 A","未评","卧室 2 格","表里没这项"),
    ("物业 A/B","按费打分","响应差两天","费用≠服务"),
    ("车位 A","有车位","只卖不租","没问清楚"),
]
ry=hy+62
for i,(a,b,c,e) in enumerate(rows):
    d.rectangle([cols[0],ry,cols[4],ry+88],fill="#ffffff" if i%2==0 else "#eee8dd")
    cy=ry+44
    d.text((cols[0]+16,cy),a,font=F(BOLD,22),fill=ACCENT,anchor="lm")
    d.text((cols[1]+16,cy),b,font=fcell,fill=DARK,anchor="lm")
    d.text((cols[2]+16,cy),c,font=fcell,fill=DARK,anchor="lm")
    d.text((cols[3]+16,cy),e,font=fcell,fill="#6b655c",anchor="lm")
    ry+=88

d.line([(65,ry+18),(1015,ry+18)],fill="#d8d0c4",width=2)
d.text((65,ry+36),"4 项是表里没有的维度：水压、信号、物业响应、车位能不能租。",font=fnote,fill="#6b655c")
img.save("/workspace/traework-20261210-viewing-review/assets/compare.png")

# pack
W,H=1080,2460
img=Image.new("RGB",(W,H),PAPER); d=ImageDraw.Draw(img)
fk=F(BOLD,20); fp=F(BOLD,55); fps=F(REG,25); fb=F(BOLD,30); fs=F(BOLD,35)
frow=F(REG,23); fcode=F(REG,21); fchk=F(REG,23); fft=F(REG,22); fcta=F(BOLD,30)

d.rounded_rectangle([40,40,1040,300],radius=22,fill=INK)
d.text((80,78),"TRAEWORK · 资料包",font=fk,fill="#b7b0a5")
d.text((80,112),"「复看」资料包",font=fp,fill="#ffffff")
d.text((80,200),"现场测 + 分时段 + 问清楚，一张清单过完",font=fps,fill="#cfc8bd")

def sec(y,num,title):
    d.rounded_rectangle([60,y,126,y+52],radius=10,fill=ACCENT)
    d.text((93,y+26),num,font=fb,fill="#ffffff",anchor="mm")
    d.text((146,y+26),title,font=fs,fill=DARK,anchor="lm")

sec(350,"01","复看清单，分三组问")
groups=[
    ("现场测","水压：开 2 分钟；信号：每间房；噪音：关窗听；采光：看墙角"),
    ("分时段","早高峰 8:00 测通勤 · 晚上 22:00 听噪音 · 下午 14:00 看采光"),
    ("问清楚","车位能否租 · 物业费含什么 · 维修响应几天 · 押金几天退"),
]
cy=430
for i,(title,desc) in enumerate(groups):
    d.rounded_rectangle([60,cy,1020,cy+130],radius=14,fill="#ffffff")
    d.rectangle([92,cy+30,100,cy+110],fill=ACCENT if i==0 else "#c9c0b2")
    d.text((125,cy+34),title,font=F(BOLD,26),fill=ACCENT,anchor="lm")
    for j,line in enumerate(wrap(d,desc,frow,820)):
        d.text((125,cy+72+j*34),line,font=frow,fill="#4a4f55")
    cy+=145

sec(900,"02","复看清单生成提示词（可直接复制）")
code_y=980; code_h=620
d.rounded_rectangle([60,code_y,1020,code_y+code_h],radius=18,fill=INK)
prompt=("你是一个租房复看清单生成器。下面是我已经填好的小区对比表 CSV，\n"
        "以及我标注的「一票否决项」。\n"
        "请输出三张清单：\n"
        "1. 必须现场测的：水压、信号、噪音、采光，每项写测法、\n"
        "   合格标准、不过怎么办；\n"
        "2. 必须分时段看的：早高峰通勤、晚上噪音、下午采光，\n"
        "   写清几点去、看什么；\n"
        "3. 必须问清楚的：车位能否租、物业费包含什么、维修响应时间、\n"
        "   押金退还时限。\n"
        "每项不超过两句话，不要推荐小区，不要打分。\n"
        "输出表格。")
ly=code_y+40
for ln in wrap(d,prompt,fcode,880):
    d.text((92,ly),ln,font=fcode,fill="#e9e4da"); ly+=41

sec(1690,"03","三个坑，复看前逐条打勾")
checks=[
    "分数只当入场券，别用零点几分定生死",
    "物业费≠物业服务，问响应时间",
    "分三趟看：上午、下午、晚上",
]
cy=1770
for i,t in enumerate(checks):
    d.rounded_rectangle([60,cy,1020,cy+145],radius=16,fill="#ffffff")
    d.rectangle([95,cy+46,147,cy+98],outline=ACCENT,width=3)
    d.text((175,cy+72),t,font=fchk,fill="#33383d",anchor="lm")
    d.text((980,cy+72),str(i+1),font=F(BOLD,30),fill="#d8d0c4",anchor="rm")
    cy+=166

d.line([(120,2300),(960,2300)],fill="#d8d0c4",width=2)
d.text((W/2,2346),"TraeWork · 一个人用 AI 干活的实测记录",font=fft,fill="#6b655c",anchor="mm")
d.text((W/2,2402),"公众号后台回复「复看」领取",font=fcta,fill=ACCENT,anchor="mm")
img.save("/workspace/traework-20261210-viewing-review/assets/pack.png")
print("done")
