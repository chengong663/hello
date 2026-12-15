# -*- coding: utf-8 -*-
from PIL import Image, ImageDraw, ImageFont

BOLD="/usr/share/fonts/opentype/noto-cjk-otf/NotoSansCJKsc-Bold.otf"
REG="/usr/share/fonts/opentype/noto-cjk-otf/NotoSansCJKsc-Regular.otf"
INK="#14181c"; PAPER="#f6f2ea"; ACCENT="#d9482b"; MUTED="#8f8a80"; DARK="#1f2328"
GREEN="#2f7d6b"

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
# 5 blocks, 3 highlighted
for k in range(5):
    x=846+k*35; col=ACCENT if k<3 else "#2a3037"
    d.rectangle([x,86,x+24,86+70],outline=col,width=3)
    if k<3:
        d.line([(x+5,120),(x+11,127)],fill=ACCENT,width=3)
        d.line([(x+11,127),(x+20,111)],fill=ACCENT,width=3)

fl=F(REG,23); fn=F(BOLD,104); ft=F(BOLD,38); fs=F(REG,23); ff=F(REG,21)
d.text((70,42),"TraeWork · 一个人用 AI 干活",font=fl,fill=MUTED)
x=70
for t,c in [("5 个","#ffffff"),(" → ","#6f6a62"),("3 个",ACCENT)]:
    d.text((x,92),t,font=fn,fill=c); x+=tw(d,t,fn)
d.text((70,242),"装修用了 5 个 AI 环节，只有 3 个真省事",font=ft,fill="#ffffff")
d.text((70,306),"报价 · 付款 · 验收 留下｜材料 · 沟通 放弃",font=fs,fill="#b7b0a5")
d.text((70,390),"附：5 环节评分表 · 判断提示词 · 三个坑",font=ff,fill="#8f8a80")
img.save("/workspace/traework-20261215-renovation-ai-review/assets/cover.png")

# compare
W,H=1080,900
img=Image.new("RGB",(W,H),PAPER); d=ImageDraw.Draw(img)
fk=F(BOLD,21); fh=F(BOLD,42); fsub=F(REG,23)
fth=F(BOLD,21); fname=F(BOLD,23); fnum=F(BOLD,25); fnote=F(REG,20)
d.text((65,50),"TRAEWORK · 环节复盘",font=fk,fill="#b0613f")
d.text((65,84),"5 个环节，3 项各 5 分",font=fh,fill=DARK)
d.text((65,152),"12 分以上留下，以下放弃",font=fsub,fill="#6b655c")

cols=[65,330,470,610,750,900]
hy=215
d.rounded_rectangle([cols[0],hy,1015,hy+70],radius=10,fill=DARK)
for xx,lab in [(cols[1],"省时"),(cols[2],"省心"),(cols[3],"可复用"),(cols[4],"总分")]:
    d.text((xx+50,hy+35),lab,font=fth,fill="#ffffff",anchor="mm")
d.text((cols[0]+14,hy+35),"环节",font=fth,fill="#ffffff",anchor="lm")

rows=[
    ("报价审阅",5,5,3,"13",ACCENT),
    ("验收记录",4,5,4,"13",ACCENT),
    ("付款节点",4,4,4,"12",ACCENT),
    ("材料清单",3,2,3,"8",MUTED),
    ("工长沟通",2,2,1,"5",MUTED),
]
ry=hy+70
for i,(name,a,b,c,total,color) in enumerate(rows):
    d.rectangle([cols[0],ry,1015,ry+100],fill="#ffffff" if i%2==0 else "#eee8dd")
    cy=ry+50
    d.text((cols[0]+14,cy),name,font=fname,fill=color,anchor="lm")
    for xx,v in [(cols[1],a),(cols[2],b),(cols[3],c)]:
        d.text((xx+50,cy),str(v),font=fnum,fill="#4a4f55",anchor="mm")
    d.text((cols[4]+58,cy),total+"/15",font=fnum,fill=color,anchor="mm")
    ry+=100

d.line([(65,ry+24),(1015,ry+24)],fill="#d8d0c4",width=2)
d.text((65,ry+42),"留下的都有明确输入、明确输出、能复核；放弃的都靠现场经验。",font=fnote,fill="#6b655c")
img.save("/workspace/traework-20261215-renovation-ai-review/assets/compare.png")

# pack
W,H=1080,2700
img=Image.new("RGB",(W,H),PAPER); d=ImageDraw.Draw(img)
fk=F(BOLD,20); fp=F(BOLD,55); fps=F(REG,25); fb=F(BOLD,30); fs=F(BOLD,35)
fth=F(BOLD,21); fcell=F(REG,21); fcode=F(REG,21); fchk=F(REG,23); fft=F(REG,22); fcta=F(BOLD,30)

d.rounded_rectangle([40,40,1040,300],radius=22,fill=INK)
d.text((80,78),"TRAEWORK · 资料包",font=fk,fill="#b7b0a5")
d.text((80,112),"「装修复盘」资料包",font=fp,fill="#ffffff")
d.text((80,200),"5 环节评分表 + 判断提示词 + 三个坑",font=fps,fill="#cfc8bd")

def sec(y,num,title):
    d.rounded_rectangle([60,y,126,y+52],radius=10,fill=ACCENT)
    d.text((93,y+26),num,font=fb,fill="#ffffff",anchor="mm")
    d.text((146,y+26),title,font=fs,fill=DARK,anchor="lm")

sec(350,"01","5 个环节，该留还是该弃")
cols=[60,300,700,850,1020]
hy=430
d.rounded_rectangle([cols[0],hy,cols[4],hy+64],radius=10,fill=DARK)
for xx,lab in [(cols[0],"环节"),(cols[1],"一句话结论"),(cols[2],"总分"),(cols[3],"去留")]:
    d.text((xx+16,hy+32),lab,font=fth,fill="#ffffff",anchor="lm")
rows=[
    ("报价审阅","半小时挑 8 个增项","13","留",ACCENT),
    ("验收记录","视频转一页记录","13","留",ACCENT),
    ("付款节点","2 小时做表，能复用","12","留",ACCENT),
    ("材料清单","数量差 30%，只当检查表","8","弃",MUTED),
    ("工长沟通","话术不如语音","5","弃",MUTED),
]
ry=hy+64
for i,(a,b,c,e,color) in enumerate(rows):
    d.rectangle([cols[0],ry,cols[4],ry+96],fill="#ffffff" if i%2==0 else "#eee8dd")
    cy=ry+48
    d.text((cols[0]+16,cy),a,font=F(BOLD,22),fill=color,anchor="lm")
    d.text((cols[1]+16,cy),b,font=fcell,fill="#4a4f55",anchor="lm")
    d.text((cols[2]+16,cy),c+"/15",font=F(BOLD,21),fill="#4a4f55",anchor="lm")
    d.text((cols[3]+16,cy),e,font=F(BOLD,23),fill=color,anchor="lm")
    ry+=96

sec(1010,"02","判断提示词（可直接复制）")
code_y=1090; code_h=640
d.rounded_rectangle([60,code_y,1020,code_y+code_h],radius=18,fill=INK)
prompt=("你是一个装修 AI 使用复盘助手。下面是我在 5 个环节使用 AI 的记录，\n"
        "包含环节、耗时、产出、返工情况。\n"
        "请输出四张表：\n"
        "1. 环节评分表：省时、省心、可复用，各 1-5 分，并给扣分理由；\n"
        "2. 该用 / 不该用：每个环节给结论和替代做法；\n"
        "3. 可复用清单：哪些模板值得存下来，存成什么格式；\n"
        "4. 下次装修的 AI 使用顺序。\n"
        "只输出表格，不要写感想。")
ly=code_y+40
for ln in wrap(d,prompt,fcode,880):
    d.text((92,ly),ln,font=fcode,fill="#e9e4da"); ly+=41

sec(1800,"03","三个坑，下次开工前打勾")
checks=[
    "AI 列问题，现场判断自己做",
    "沟通/谈判/验收，别全交给 AI",
    "模板存下来，不复用等于白用",
]
cy=1880
for i,t in enumerate(checks):
    d.rounded_rectangle([60,cy,1020,cy+140],radius=16,fill="#ffffff")
    d.rectangle([95,cy+44,145,cy+94],outline=ACCENT,width=3)
    d.text((175,cy+69),t,font=fchk,fill="#33383d",anchor="lm")
    d.text((980,cy+69),str(i+1),font=F(BOLD,30),fill="#d8d0c4",anchor="rm")
    cy+=160

d.line([(120,2430),(960,2430)],fill="#d8d0c4",width=2)
d.text((W/2,2476),"TraeWork · 一个人用 AI 干活的实测记录",font=fft,fill="#6b655c",anchor="mm")
d.text((W/2,2532),"公众号后台回复「装修复盘」领取",font=fcta,fill=ACCENT,anchor="mm")
img.save("/workspace/traework-20261215-renovation-ai-review/assets/pack.png")
print("done")
