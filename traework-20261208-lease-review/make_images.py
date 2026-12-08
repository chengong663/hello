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
# contract motif
d.rounded_rectangle([(842,58),(1018,218)],radius=10,outline="#2a3037",width=2)
for yy in [86,112,138,164,190]:
    d.line([(864,yy),(996,yy)],fill="#3a4148",width=3)
d.line([(864,138),(940,138)],fill=ACCENT,width=4)
d.ellipse([(954,130),(970,146)],outline=ACCENT,width=3)

fl=F(REG,23); fn=F(BOLD,104); ft=F(BOLD,40); fs=F(REG,23); ff=F(REG,21)
d.text((70,42),"TraeWork · 一个人用 AI 干活",font=fl,fill=MUTED)
x=70
for t,c in [("3 个","#ffffff"),(" → ","#6f6a62"),("1 个",ACCENT)]:
    d.text((x,90),t,font=fn,fill=c); x+=tw(d,t,fn)
d.text((70,240),"同一份租房合同，AI 能挑出几个坑",font=ft,fill="#ffffff")
d.text((70,306),"6 页 24 条 · 5 个高频坑 · 只有 1 个全中",font=fs,fill="#b7b0a5")
d.text((70,390),"附：5 个坑对照 · 审阅提示词 · 签约检查表",font=ff,fill="#8f8a80")
img.save("/workspace/traework-20261208-lease-review/assets/cover.png")

# comparison matrix
W,H=1080,1060
img=Image.new("RGB",(W,H),PAPER); d=ImageDraw.Draw(img)
fk=F(BOLD,21); fh=F(BOLD,43); fsub=F(REG,23); fth=F(BOLD,22)
frow=F(BOLD,27); fck=F(BOLD,36); fsum=F(BOLD,30); fnote=F(REG,20)
d.text((65,50),"TRAEWORK · 工具实测",font=fk,fill="#b0613f")
d.text((65,84),"5 个坑，3 个 AI 谁挑出来了",font=fh,fill=DARK)
d.text((65,152),"同一份合同 · 逐条对基准 · 不是看谁写得多",font=fsub,fill="#6b655c")

x0,x1,x2,x3,x4=65,470,670,870,1015
hy=230
# highlight legal column
d.rounded_rectangle([x3-10,hy,x4,hy+80+5*100+90],radius=12,fill="#f2ded6")
d.rounded_rectangle([x0,hy,x4,hy+80],radius=10,fill=DARK)
for xx,lab in [(x0,"坑"),(x1,"通用"),(x2,"长文本"),(x3,"法律 AI")]:
    d.text((xx+22,hy+40),lab,font=fth,fill="#ffffff",anchor="lm")

rows=[
    ("押金退还",1,1,1),
    ("维修责任",1,1,1),
    ("提前退租",1,0,1),
    ("涨租条款",0,1,1),
    ("转租限制",0,0,1),
]
ry=hy+80
for i,(name,a,b,c) in enumerate(rows):
    d.rectangle([x0,ry,x4,ry+100],fill="#ffffff" if i%2==0 else "#eee8dd")
    cy=ry+50
    d.text((x0+22,cy),name,font=frow,fill=DARK,anchor="lm")
    for xx,ok in [(x1,a),(x2,b),(x3,c)]:
        d.text((xx+100,cy),"✓" if ok else "×",font=fck,fill=GREEN if ok else RED,anchor="mm")
    ry+=100

d.rectangle([x0,ry,x4,ry+90],fill=DARK)
d.text((x0+22,ry+45),"合计",font=fth,fill="#ffffff",anchor="lm")
for xx,val,ok in [(x1,"3 / 5",False),(x2,"4 / 5",False),(x3,"5 / 5",True)]:
    d.text((xx+100,ry+45),val,font=fsum,fill=ACCENT if ok else "#cfc8bd",anchor="mm")

d.text((65,ry+120),"✓ = 明确指出问题并引用原文；× = 漏掉，或只说套话。",font=fnote,fill="#6b655c")
img.save("/workspace/traework-20261208-lease-review/assets/compare.png")

# pack
W,H=1080,2780
img=Image.new("RGB",(W,H),PAPER); d=ImageDraw.Draw(img)
fk=F(BOLD,20); fp=F(BOLD,55); fps=F(REG,25); fb=F(BOLD,30); fs=F(BOLD,35)
fth=F(BOLD,22); fcell=F(REG,21); fcode=F(REG,21); fchk=F(REG,22); fft=F(REG,22); fcta=F(BOLD,30)

d.rounded_rectangle([40,40,1040,300],radius=22,fill=INK)
d.text((80,78),"TRAEWORK · 资料包",font=fk,fill="#b7b0a5")
d.text((80,112),"「合同」资料包",font=fp,fill="#ffffff")
d.text((80,200),"5 个坑对照 + 审阅提示词 + 签约检查表",font=fps,fill="#cfc8bd")

def sec(y,num,title):
    d.rounded_rectangle([60,y,126,y+52],radius=10,fill=ACCENT)
    d.text((93,y+26),num,font=fb,fill="#ffffff",anchor="mm")
    d.text((146,y+26),title,font=fs,fill=DARK,anchor="lm")

sec(350,"01","5 个坑，合同里长什么样")
cols=[60,250,640,1020]
hy=430
d.rounded_rectangle([cols[0],hy,cols[3],hy+68],radius=10,fill=DARK)
for xx,lab in [(cols[0],"坑"),(cols[1],"合同怎么写"),(cols[2],"怎么问房东")]:
    d.text((xx+18,hy+34),lab,font=fth,fill="#ffffff",anchor="lm")
rows=[
    ("押金退还","无损坏后退还，没写时限","几天内退？写进合同"),
    ("维修责任","一切维修由乙方承担","自然老化谁负责？"),
    ("提前退租","违约金 2 个月，押金不退","押金和违约金能叠加吗？"),
    ("涨租","每年随行就市","上限多少？提前多久通知？"),
    ("转租","禁止转租，没写可协商","工作变动能否协商？"),
]
ry=hy+68
for i,(a,b,c) in enumerate(rows):
    d.rectangle([cols[0],ry,cols[3],ry+100],fill="#ffffff" if i%2==0 else "#eee8dd")
    cy=ry+50
    d.text((cols[0]+18,cy),a,font=F(BOLD,22),fill=ACCENT,anchor="lm")
    d.text((cols[1]+18,cy),b,font=fcell,fill=DARK,anchor="lm")
    d.text((cols[2]+18,cy),c,font=fcell,fill="#4a4f55",anchor="lm")
    ry+=100

sec(1010,"02","合同审阅提示词（可直接复制）")
code_y=1090; code_h=620
d.rounded_rectangle([60,code_y,1020,code_y+code_h],radius=18,fill=INK)
prompt=("你是一个租房合同审阅助手。下面是一份租房合同全文。\n"
        "请只做条款审阅，不要给法律结论。\n"
        "输出一张表，每行包含：\n"
        "1. 条款号；\n"
        "2. 原文摘录（不超过 30 字）；\n"
        "3. 风险类型：押金/维修/退租/涨租/转租/其他；\n"
        "4. 风险等级：高/中/低；\n"
        "5. 对租客的影响（一句话）；\n"
        "6. 建议怎么问房东（一句话）。\n"
        "判断不了就写「需律师确认」，不要猜。\n"
        "最后单列「签约前必须补齐的空白项」。")
ly=code_y+40
for ln in wrap(d,prompt,fcode,880):
    d.text((92,ly),ln,font=fcode,fill="#e9e4da"); ly+=41

sec(1780,"03","签约前检查表")
checks=[
    "房产证和房东身份证对得上，复印件留存",
    "中介资质在住建委网站能查到",
    "水电燃气读数拍照，欠费写清由谁结",
    "家具家电列清单，写明新旧和损坏情况",
    "合同空白处划掉，手写补充双方签字",
]
cy=1860
for i,t in enumerate(checks):
    d.rounded_rectangle([60,cy,1020,cy+118],radius=14,fill="#ffffff")
    d.rectangle([95,cy+40,139,cy+84],outline=ACCENT,width=3)
    d.text((168,cy+62),t,font=fchk,fill="#33383d",anchor="lm")
    cy+=130

d.line([(120,2530),(960,2530)],fill="#d8d0c4",width=2)
d.text((W/2,2576),"TraeWork · 一个人用 AI 干活的实测记录",font=fft,fill="#6b655c",anchor="mm")
d.text((W/2,2632),"公众号后台回复「合同」领取",font=fcta,fill=ACCENT,anchor="mm")
img.save("/workspace/traework-20261208-lease-review/assets/pack.png")
print("done")
