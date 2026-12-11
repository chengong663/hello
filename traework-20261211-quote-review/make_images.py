# -*- coding: utf-8 -*-
from PIL import Image, ImageDraw, ImageFont

BOLD="/usr/share/fonts/opentype/noto-cjk-otf/NotoSansCJKsc-Bold.otf"
REG="/usr/share/fonts/opentype/noto-cjk-otf/NotoSansCJKsc-Regular.otf"
INK="#14181c"; PAPER="#f6f2ea"; ACCENT="#d9482b"; MUTED="#8f8a80"; DARK="#1f2328"
GREEN="#2f7d6b"; RED="#b23a2e"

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
# quotation motif
d.rounded_rectangle([(846,60),(1018,214)],radius=10,outline="#2a3037",width=2)
for yy in [88,112,136,160,184]:
    d.line([(868,yy),(996,yy)],fill="#3a4148",width=3)
d.line([(868,136),(930,136)],fill=ACCENT,width=4)
d.text((948,166),"￥",font=F(BOLD,40),fill=ACCENT)

fl=F(REG,23); fn=F(BOLD,104); ft=F(BOLD,40); fs=F(REG,23); ff=F(REG,21)
d.text((70,42),"TraeWork · 一个人用 AI 干活",font=fl,fill=MUTED)
x=70
for t,c in [("3 个","#ffffff"),(" → ","#6f6a62"),("1 个",ACCENT)]:
    d.text((x,90),t,font=fn,fill=c); x+=tw(d,t,fn)
d.text((70,240),"同一份装修报价，AI 能挑出几个增项",font=ft,fill="#ffffff")
d.text((70,306),"47 项 · 8 个增项 · 只有 1 个全中",font=fs,fill="#b7b0a5")
d.text((70,390),"附：8 个增项对照 · 审阅提示词 · 三个坑",font=ff,fill="#8f8a80")
img.save("/workspace/traework-20261211-quote-review/assets/cover.png")

# compare matrix
W,H=1080,1260
img=Image.new("RGB",(W,H),PAPER); d=ImageDraw.Draw(img)
fk=F(BOLD,21); fh=F(BOLD,43); fsub=F(REG,23); fth=F(BOLD,22)
frow=F(BOLD,25); fck=F(BOLD,36); fsum=F(BOLD,30); fnote=F(REG,20)
d.text((65,50),"TRAEWORK · 工具实测",font=fk,fill="#b0613f")
d.text((65,84),"8 个增项，3 个 AI 谁挑出来了",font=fh,fill=DARK)
d.text((65,152),"同一份 47 项报价单 · 逐条对基准",font=fsub,fill="#6b655c")

x0,x1,x2,x3,x4=65,460,670,880,1015
hy=230
d.rounded_rectangle([x3-10,hy,x4,hy+78+8*85+90],radius=12,fill="#f2ded6")
d.rounded_rectangle([x0,hy,x4,hy+78],radius=10,fill=DARK)
for xx,lab in [(x0,"增项"),(x1,"通用"),(x2,"长文本"),(x3,"装修 AI")]:
    d.text((xx+20,hy+39),lab,font=fth,fill="#ffffff",anchor="lm")

rows=[
    ("拆旧未含",0,1,1),
    ("垃圾清运",1,1,1),
    ("水电按实",0,1,1),
    ("墙面找平",0,0,1),
    ("防水高度",0,0,1),
    ("瓷砖损耗",1,1,1),
    ("管理费重复",1,1,1),
    ("开荒保洁",1,1,1),
]
ry=hy+78
for i,(name,a,b,c) in enumerate(rows):
    d.rectangle([x0,ry,x4,ry+85],fill="#ffffff" if i%2==0 else "#eee8dd")
    cy=ry+43
    d.text((x0+20,cy),name,font=frow,fill=DARK,anchor="lm")
    for xx,ok in [(x1,a),(x2,b),(x3,c)]:
        d.text((xx+100,cy),"✓" if ok else "×",font=fck,fill=GREEN if ok else RED,anchor="mm")
    ry+=85

d.rectangle([x0,ry,x4,ry+90],fill=DARK)
d.text((x0+20,ry+45),"合计",font=fth,fill="#ffffff",anchor="lm")
for xx,val,ok in [(x1,"4 / 8",False),(x2,"6 / 8",False),(x3,"8 / 8",True)]:
    d.text((xx+100,ry+45),val,font=fsum,fill=ACCENT if ok else "#cfc8bd",anchor="mm")

d.text((65,ry+120),"✓ = 明确指出并说明后期加多少钱；× = 漏掉，或只说「和装修公司确认」。",font=fnote,fill="#6b655c")
img.save("/workspace/traework-20261211-quote-review/assets/compare.png")

# pack
W,H=1080,2780
img=Image.new("RGB",(W,H),PAPER); d=ImageDraw.Draw(img)
fk=F(BOLD,20); fp=F(BOLD,55); fps=F(REG,25); fb=F(BOLD,30); fs=F(BOLD,35)
fth=F(BOLD,22); fcell=F(REG,22); fcode=F(REG,21); fchk=F(REG,23); fft=F(REG,22); fcta=F(BOLD,30)

d.rounded_rectangle([40,40,1040,300],radius=22,fill=INK)
d.text((80,78),"TRAEWORK · 资料包",font=fk,fill="#b7b0a5")
d.text((80,112),"「报价」资料包",font=fp,fill="#ffffff")
d.text((80,200),"8 个增项对照 + 审阅提示词 + 三个坑",font=fps,fill="#cfc8bd")

def sec(y,num,title):
    d.rounded_rectangle([60,y,126,y+52],radius=10,fill=ACCENT)
    d.text((93,y+26),num,font=fb,fill="#ffffff",anchor="mm")
    d.text((146,y+26),title,font=fs,fill=DARK,anchor="lm")

sec(350,"01","8 个增项，后期要加多少钱")
cols=[60,300,560,1020]
hy=430
d.rounded_rectangle([cols[0],hy,cols[3],hy+66],radius=10,fill=DARK)
for xx,lab in [(cols[0],"增项"),(cols[1],"大概加多少"),(cols[2],"签约前怎么问")]:
    d.text((xx+18,hy+33),lab,font=fth,fill="#ffffff",anchor="lm")
rows=[
    ("拆旧费","+3000","报价含拆旧吗？"),
    ("垃圾清运","+800","垃圾谁清、运到哪？"),
    ("水电按实","+2000~4000","单价多少、预估多少米？"),
    ("墙面找平","+2500","墙面平整度怎么验？"),
    ("防水高度","+600","淋浴区刷到 1.8 米吗？"),
    ("瓷砖损耗","+400","损耗率写 5% 还是 10%？"),
    ("管理费","+3000","收几次、按什么基数？"),
    ("开荒保洁","+600","完工保洁含不含？"),
]
ry=hy+66
for i,(a,b,c) in enumerate(rows):
    d.rectangle([cols[0],ry,cols[3],ry+92],fill="#ffffff" if i%2==0 else "#eee8dd")
    cy=ry+46
    d.text((cols[0]+18,cy),a,font=F(BOLD,22),fill=ACCENT,anchor="lm")
    d.text((cols[1]+18,cy),b,font=fcell,fill=DARK,anchor="lm")
    d.text((cols[2]+18,cy),c,font=fcell,fill="#4a4f55",anchor="lm")
    ry+=92

sec(1250,"02","报价审阅提示词（可直接复制）")
code_y=1330; code_h=620
d.rounded_rectangle([60,code_y,1020,code_y+code_h],radius=18,fill=INK)
prompt=("你是一个装修报价审阅助手。下面是一份半包报价单。\n"
        "请只做报价审阅，不要给装修建议。\n"
        "输出两张表：\n"
        "表一，逐项审阅：条目号、原文摘录、是否含在报价内、\n"
        "风险等级、后期可能加多少钱、签约前怎么问。\n"
        "表二，漏项清单：报价里没写、但施工一定会发生的项目，\n"
        "按金额从高到低排。\n"
        "行业常规区间可以参考，但必须标明「估算」。\n"
        "不要推荐装修公司，不要写风格建议。")
ly=code_y+40
for ln in wrap(d,prompt,fcode,880):
    d.text((92,ly),ln,font=fcode,fill="#e9e4da"); ly+=41

sec(2020,"03","三个坑，签约前逐条打勾")
checks=[
    "让 AI 单列漏项，别只审已有条目",
    "盯「按实结算」「管理费」「损耗率」",
    "AI 挑条目，工地和资质自己看",
]
cy=2100
for i,t in enumerate(checks):
    d.rounded_rectangle([60,cy,1020,cy+140],radius=16,fill="#ffffff")
    d.rectangle([95,cy+44,145,cy+94],outline=ACCENT,width=3)
    d.text((175,cy+69),t,font=fchk,fill="#33383d",anchor="lm")
    d.text((980,cy+69),str(i+1),font=F(BOLD,30),fill="#d8d0c4",anchor="rm")
    cy+=160

d.line([(120,2630),(960,2630)],fill="#d8d0c4",width=2)
d.text((W/2,2678),"TraeWork · 一个人用 AI 干活的实测记录",font=fft,fill="#6b655c",anchor="mm")
d.text((W/2,2734),"公众号后台回复「报价」领取",font=fcta,fill=ACCENT,anchor="mm")
img.save("/workspace/traework-20261211-quote-review/assets/pack.png")
print("done")
