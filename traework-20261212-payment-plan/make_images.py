# -*- coding: utf-8 -*-
from PIL import Image, ImageDraw, ImageFont

BOLD="/usr/share/fonts/opentype/noto-cjk-otf/NotoSansCJKsc-Bold.otf"
REG="/usr/share/fonts/opentype/noto-cjk-otf/NotoSansCJKsc-Regular.otf"
INK="#14181c"; PAPER="#f6f2ea"; ACCENT="#d9482b"; MUTED="#8f8a80"; DARK="#1f2328"
GOLD="#b98434"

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
# payment motif
d.rounded_rectangle([(842,58),(1018,216)],radius=10,outline="#2a3037",width=2)
for yy in [86,118,150,182]:
    d.line([(866,yy),(940,yy)],fill="#3a4148",width=3)
    d.line([(952,yy),(994,yy)],fill=ACCENT if yy in (86,182) else "#3a4148",width=3)
d.text((866,190),"￥",font=F(BOLD,26),fill=ACCENT)

fl=F(REG,23); fn=F(BOLD,96); ft=F(BOLD,40); fs=F(REG,23); ff=F(REG,21)
d.text((70,42),"TraeWork · 一个人用 AI 干活",font=fl,fill=MUTED)
x=70
for t,c in [("60%","#6f6a62"),(" → ","#ffffff"),("30%",ACCENT)]:
    d.text((x,96),t,font=fn,fill=c); x+=tw(d,t,fn)
d.text((70,240),"47 项报价，2 小时做成一张付款表",font=ft,fill="#ffffff")
d.text((70,306),"6 个节点 · 尾款留 5% · 验收不过不付",font=fs,fill="#b7b0a5")
d.text((70,390),"附：付款节点表模板 · 谈判提示词 · 三个坑",font=ff,fill="#8f8a80")
img.save("/workspace/traework-20261212-payment-plan/assets/cover.png")

# compare table
W,H=1080,1000
img=Image.new("RGB",(W,H),PAPER); d=ImageDraw.Draw(img)
fk=F(BOLD,21); fh=F(BOLD,43); fsub=F(REG,23)
fth=F(BOLD,21); fcell=F(REG,21); fnum=F(BOLD,21); fnote=F(REG,20)
d.text((65,50),"TRAEWORK · 付款节点",font=fk,fill="#b0613f")
d.text((65,84),"13.2 万，拆成 6 个付款节点",font=fh,fill=DARK)
d.text((65,152),"原方案 6-3-1，水电做完已付 90%",font=fsub,fill="#6b655c")

cols=[65,270,560,760,1015]
hy=215
d.rounded_rectangle([cols[0],hy,cols[4],hy+64],radius=10,fill=DARK)
for xx,lab in [(cols[0],"节点"),(cols[1],"触发条件"),(cols[2],"比例"),(cols[3],"金额")]:
    d.text((xx+16,hy+32),lab,font=fth,fill="#ffffff",anchor="lm")
rows=[
    ("签约","合同、图纸、报价签字","30%","39,600"),
    ("拆改完","垃圾清运、墙面无空鼓","15%","19,800"),
    ("水电验收","打压 0.8MPa、电路通断","20%","26,400"),
    ("泥木完","空鼓率<5%、柜体垂直","20%","26,400"),
    ("竣工","闭水 48h、插座全通","10%","13,200"),
    ("入住 30 天","无渗漏、无开裂","5%","6,600"),
]
ry=hy+64
for i,(a,b,c,e) in enumerate(rows):
    d.rectangle([cols[0],ry,cols[4],ry+92],fill="#ffffff" if i%2==0 else "#eee8dd")
    cy=ry+46
    d.text((cols[0]+16,cy),a,font=F(BOLD,22),fill=ACCENT,anchor="lm")
    d.text((cols[1]+16,cy),b,font=fcell,fill=DARK,anchor="lm")
    d.text((cols[2]+16,cy),c,font=fnum,fill="#4a4f55",anchor="lm")
    d.text((cols[3]+16,cy),e,font=fnum,fill="#4a4f55",anchor="lm")
    ry+=92

d.line([(65,ry+22),(1015,ry+22)],fill="#d8d0c4",width=2)
d.text((65,ry+40),"首付 30%，尾款 5% 放到入住 30 天后；验收不过，暂缓付款。",font=fnote,fill="#6b655c")
d.text((65,ry+76),"比例合计 100%，金额按 13.2 万算。",font=F(BOLD,21),fill=ACCENT)
img.save("/workspace/traework-20261212-payment-plan/assets/compare.png")

# pack
W,H=1080,2700
img=Image.new("RGB",(W,H),PAPER); d=ImageDraw.Draw(img)
fk=F(BOLD,20); fp=F(BOLD,55); fps=F(REG,25); fb=F(BOLD,30); fs=F(BOLD,35)
fth=F(BOLD,21); fcell=F(REG,21); fcode=F(REG,21); fchk=F(REG,23); fft=F(REG,22); fcta=F(BOLD,30)

d.rounded_rectangle([40,40,1040,300],radius=22,fill=INK)
d.text((80,78),"TRAEWORK · 资料包",font=fk,fill="#b7b0a5")
d.text((80,112),"「付款」资料包",font=fp,fill="#ffffff")
d.text((80,200),"6 节点付款表 + 谈判提示词 + 三个坑",font=fps,fill="#cfc8bd")

def sec(y,num,title):
    d.rounded_rectangle([60,y,126,y+52],radius=10,fill=ACCENT)
    d.text((93,y+26),num,font=fb,fill="#ffffff",anchor="mm")
    d.text((146,y+26),title,font=fs,fill=DARK,anchor="lm")

sec(350,"01","6 个付款节点（13.2 万示例）")
cols=[60,250,610,760,1020]
hy=430
d.rounded_rectangle([cols[0],hy,cols[4],hy+64],radius=10,fill=DARK)
for xx,lab in [(cols[0],"节点"),(cols[1],"验收项"),(cols[2],"比例"),(cols[3],"金额")]:
    d.text((xx+16,hy+32),lab,font=fth,fill="#ffffff",anchor="lm")
rows=[
    ("签约","合同/图纸/报价签字","30%","39,600"),
    ("拆改完","垃圾清运、无空鼓","15%","19,800"),
    ("水电","打压 0.8MPa 30 分钟","20%","26,400"),
    ("泥木","空鼓率<5%、柜体垂直","20%","26,400"),
    ("竣工","闭水 48h、插座全通","10%","13,200"),
    ("入住 30 天","无渗漏、无开裂","5%","6,600"),
]
ry=hy+64
for i,(a,b,c,e) in enumerate(rows):
    d.rectangle([cols[0],ry,cols[4],ry+90],fill="#ffffff" if i%2==0 else "#eee8dd")
    cy=ry+45
    d.text((cols[0]+16,cy),a,font=F(BOLD,21),fill=ACCENT,anchor="lm")
    d.text((cols[1]+16,cy),b,font=fcell,fill=DARK,anchor="lm")
    d.text((cols[2]+16,cy),c,font=F(BOLD,21),fill="#4a4f55",anchor="lm")
    d.text((cols[3]+16,cy),e,font=F(BOLD,21),fill="#4a4f55",anchor="lm")
    ry+=90

sec(1120,"02","付款节点规划提示词（可直接复制）")
code_y=1200; code_h=640
d.rounded_rectangle([60,code_y,1020,code_y+code_h],radius=18,fill=INK)
prompt=("你是一个装修付款节点规划师。下面是一份 47 项半包报价单，\n"
        "总价 13.2 万，工期 75 天。\n"
        "请输出一张付款节点表，要求：\n"
        "1. 按施工阶段拆成 5-6 个节点，不要按报价条目；\n"
        "2. 每个节点写：触发条件、3 个可测的验收项、付款比例、金额；\n"
        "3. 首付不超过 30%，尾款不低于 5% 且放在入住 30 天后；\n"
        "4. 比例合计 100%，金额按总价算；\n"
        "5. 单列「验收不过怎么办」。\n"
        "只输出表格，不要写装修建议。")
ly=code_y+40
for ln in wrap(d,prompt,fcode,880):
    d.text((92,ly),ln,font=fcode,fill="#e9e4da"); ly+=41

sec(1900,"03","三个坑，签约前逐条打勾")
checks=[
    "按施工阶段付，不按 47 个条目付",
    "验收项写数字：48h、0.8MPa、5%",
    "尾款至少 5%，放到入住 30 天后",
]
cy=1980
for i,t in enumerate(checks):
    d.rounded_rectangle([60,cy,1020,cy+140],radius=16,fill="#ffffff")
    d.rectangle([95,cy+44,145,cy+94],outline=ACCENT,width=3)
    d.text((175,cy+69),t,font=fchk,fill="#33383d",anchor="lm")
    d.text((980,cy+69),str(i+1),font=F(BOLD,30),fill="#d8d0c4",anchor="rm")
    cy+=160

d.line([(120,2500),(960,2500)],fill="#d8d0c4",width=2)
d.text((W/2,2546),"TraeWork · 一个人用 AI 干活的实测记录",font=fft,fill="#6b655c",anchor="mm")
d.text((W/2,2602),"公众号后台回复「付款」领取",font=fcta,fill=ACCENT,anchor="mm")
img.save("/workspace/traework-20261212-payment-plan/assets/pack.png")
print("done")
