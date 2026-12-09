# -*- coding: utf-8 -*-
from PIL import Image, ImageDraw, ImageFont

BOLD="/usr/share/fonts/opentype/noto-cjk-otf/NotoSansCJKsc-Bold.otf"
REG="/usr/share/fonts/opentype/noto-cjk-otf/NotoSansCJKsc-Regular.otf"
INK="#14181c"; PAPER="#f6f2ea"; ACCENT="#d9482b"; MUTED="#8f8a80"; DARK="#1f2328"
GOLD="#b98434"; GREY="#b9b0a2"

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
# building motif
for x,w,h in [(850,34,90),(892,34,130),(934,34,160),(976,34,110)]:
    d.rectangle([x,220-h,x+w,220],outline="#2a3037",width=3)
    for yy in range(220-h+18,208,24):
        for xx in range(x+8,x+w-6,14):
            d.rectangle([xx,yy,xx+6,yy+8],fill="#2a3037")
d.rectangle([934,60,968,220],outline=ACCENT,width=4)

fl=F(REG,23); fn=F(BOLD,104); ft=F(BOLD,40); fs=F(REG,23); ff=F(REG,21)
d.text((70,42),"TraeWork · 一个人用 AI 干活",font=fl,fill=MUTED)
x=70
for t,c in [("7 个","#ffffff"),(" → ","#6f6a62"),("2 个",ACCENT)]:
    d.text((x,90),t,font=fn,fill=c); x+=tw(d,t,fn)
d.text((70,240),"看了 7 个小区，2 小时做成一张选房表",font=ft,fill="#ffffff")
d.text((70,306),"23 个维度 · 加权打分 · 最看好的排第 4",font=fs,fill="#b7b0a5")
d.text((70,390),"附：23 维评分表 · 打分提示词 · 三个坑",font=ff,fill="#8f8a80")
img.save("/workspace/traework-20261209-apartment-compare/assets/cover.png")

# compare ranking
W,H=1080,1000
img=Image.new("RGB",(W,H),PAPER); d=ImageDraw.Draw(img)
fk=F(BOLD,21); fh=F(BOLD,44); fsub=F(REG,23)
fname=F(BOLD,25); fscore=F(BOLD,27); ftag=F(BOLD,18); fnote=F(REG,21)
d.text((65,50),"TRAEWORK · 选房实测",font=fk,fill="#b0613f")
d.text((65,84),"7 个小区，加权总分排下来",font=fh,fill=DARK)
d.text((65,154),"通勤 30% · 租金 25% · 采光 15% · 噪音 10% · 物业 10% · 其他 10%",font=fsub,fill="#6b655c")

data=[("A 小区",8.6,"复看",ACCENT),("B 小区",8.2,"复看",ACCENT),
      ("C 小区",7.9,"",GREY),("D 小区",7.6,"原看好",GOLD),
      ("E 小区",7.2,"",GREY),("F 小区",6.8,"",GREY),("G 小区",6.4,"",GREY)]
bx0,bx1=250,880; maxs=10.0
y=220
for name,score,tag,color in data:
    d.text((65,y+18),name,font=fname,fill=DARK,anchor="lm")
    d.rounded_rectangle([bx0,y,bx1,y+38],radius=8,fill="#e6dfd2")
    w=(bx1-bx0)*score/maxs
    d.rounded_rectangle([bx0,y,bx0+w,y+38],radius=8,fill=color)
    d.text((bx0+w+12,y+19),"%.1f"%score,font=fscore,fill=color,anchor="lm")
    if tag:
        twd=tw(d,tag,ftag)
        d.rounded_rectangle([900,y+7,900+twd+20,y+31],radius=12,fill="#ffffff",outline=color,width=2)
        d.text((910,y+19),tag,font=ftag,fill=color,anchor="lm")
    y+=88

d.line([(65,860),(1015,860)],fill="#d8d0c4",width=2)
d.text((65,880),"D 的通勤只有 2 分：1.8 公里，步行 25 分钟。大阳台加分，但加不过每天的通勤。",font=fnote,fill="#6b655c")
d.text((65,918),"最终：A、B 进入复看；复看重点看采光、噪音、水压。",font=F(BOLD,21),fill=ACCENT)
img.save("/workspace/traework-20261209-apartment-compare/assets/compare.png")

# pack
W,H=1080,2660
img=Image.new("RGB",(W,H),PAPER); d=ImageDraw.Draw(img)
fk=F(BOLD,20); fp=F(BOLD,55); fps=F(REG,25); fb=F(BOLD,30); fs=F(BOLD,35)
fth=F(BOLD,22); fcell=F(REG,22); fcode=F(REG,21); fchk=F(REG,23); fft=F(REG,22); fcta=F(BOLD,30)

d.rounded_rectangle([40,40,1040,300],radius=22,fill=INK)
d.text((80,78),"TRAEWORK · 资料包",font=fk,fill="#b7b0a5")
d.text((80,112),"「选房」资料包",font=fp,fill="#ffffff")
d.text((80,200),"23 维评分表 + 打分提示词 + 三个坑",font=fps,fill="#cfc8bd")

def sec(y,num,title):
    d.rounded_rectangle([60,y,126,y+52],radius=10,fill=ACCENT)
    d.text((93,y+26),num,font=fb,fill="#ffffff",anchor="mm")
    d.text((146,y+26),title,font=fs,fill=DARK,anchor="lm")

sec(350,"01","23 维评分表（节选）")
cols=[60,330,760,1020]
hy=430
d.rounded_rectangle([cols[0],hy,cols[3],hy+68],radius=10,fill=DARK)
for xx,lab in [(cols[0],"维度"),(cols[1],"怎么填"),(cols[2],"权重")]:
    d.text((xx+18,hy+34),lab,font=fth,fill="#ffffff",anchor="lm")
rows=[
    ("通勤分钟","地图 App 早高峰实测","30%"),
    ("租金","含物业费，按月总支出","25%"),
    ("采光","白天看，拍照记录","15%"),
    ("噪音","晚 10 点听 5 分钟","10%"),
    ("物业","问物业费和响应速度","10%"),
    ("签约条件","押金、涨幅、转租","10%"),
]
ry=hy+68
for i,(a,b,c) in enumerate(rows):
    d.rectangle([cols[0],ry,cols[3],ry+100],fill="#ffffff" if i%2==0 else "#eee8dd")
    cy=ry+50
    d.text((cols[0]+18,cy),a,font=F(BOLD,23),fill=ACCENT,anchor="lm")
    d.text((cols[1]+18,cy),b,font=fcell,fill=DARK,anchor="lm")
    d.text((cols[2]+18,cy),c,font=F(BOLD,24),fill="#4a4f55",anchor="lm")
    ry+=100

sec(1120,"02","打分提示词（可直接复制）")
code_y=1200; code_h=640
d.rounded_rectangle([60,code_y,1020,code_y+code_h],radius=18,fill=INK)
prompt=("你是一个租房决策助手。下面是一张 7 个小区的对比表 CSV，\n"
        "字段：小区,租金,通勤分钟,地铁距离米,楼层,朝向,采光评分,\n"
        "噪音评分,房龄,物业费,车位,可养宠物,签约条件。\n"
        "请只做三件事：\n"
        "1. 对每个小区的每个维度打 1-5 分，并说明扣分依据；\n"
        "2. 按我给的权重算加权总分：通勤30%、租金25%、采光15%、\n"
        "   噪音10%、物业10%、其他10%；\n"
        "3. 列出每个小区「必须现场复看」的 3 项，按风险从高到低排。\n"
        "缺失数据标「待确认」，不要估算，不要改权重，不要直接推荐。\n"
        "输出表格，不要写感想。")
ly=code_y+40
for ln in wrap(d,prompt,fcode,880):
    d.text((92,ly),ln,font=fcode,fill="#e9e4da"); ly+=42

sec(1900,"03","三个坑，打分前逐条打勾")
checks=[
    "让 AI 打分，不让它推荐，权重自己定",
    "缺失数据标「待确认」，禁止均值补齐",
    "采光/噪音/水压/信号，必须不同时段复看",
]
cy=1980
for i,t in enumerate(checks):
    d.rounded_rectangle([60,cy,1020,cy+145],radius=16,fill="#ffffff")
    d.rectangle([95,cy+46,147,cy+98],outline=ACCENT,width=3)
    d.text((175,cy+72),t,font=fchk,fill="#33383d",anchor="lm")
    d.text((980,cy+72),str(i+1),font=F(BOLD,30),fill="#d8d0c4",anchor="rm")
    cy+=166

d.line([(120,2520),(960,2520)],fill="#d8d0c4",width=2)
d.text((W/2,2566),"TraeWork · 一个人用 AI 干活的实测记录",font=fft,fill="#6b655c",anchor="mm")
d.text((W/2,2622),"公众号后台回复「选房」领取",font=fcta,fill=ACCENT,anchor="mm")
img.save("/workspace/traework-20261209-apartment-compare/assets/pack.png")
print("done")
