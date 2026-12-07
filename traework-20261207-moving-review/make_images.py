# -*- coding: utf-8 -*-
from PIL import Image, ImageDraw, ImageFont

BOLD = "/usr/share/fonts/opentype/noto-cjk-otf/NotoSansCJKsc-Bold.otf"
REG  = "/usr/share/fonts/opentype/noto-cjk-otf/NotoSansCJKsc-Regular.otf"
INK="#14181c"; PAPER="#f6f2ea"; ACCENT="#d9482b"; MUTED="#8f8a80"; DARK="#1f2328"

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
d.rounded_rectangle([(846,66),(1018,214)],radius=12,outline="#2a3037",width=2)
for k,yy in enumerate([92,130,168]):
    d.rectangle([866,yy,886,yy+20],outline=ACCENT if k<2 else "#3a4148",width=2)
    if k<2: d.line([(869,yy+10),(875,yy+17)],fill=ACCENT,width=3); d.line([(875,yy+17),(884,yy+5)],fill=ACCENT,width=3)
    d.line([(900,yy+10),(1000,yy+10)],fill="#3a4148",width=3)

fl=F(REG,23); fn=F(BOLD,104); ft=F(BOLD,41); fs=F(REG,23); ff=F(REG,21)
d.text((70,42),"TraeWork · 一个人用 AI 干活",font=fl,fill=MUTED)
x=70
for t,c in [("42 项","#ffffff"),(" → ","#6f6a62"),("5 项",ACCENT)]:
    d.text((x,90),t,font=fn,fill=c); x+=tw(d,t,fn)
d.text((70,240),"搬完家复盘：清单上什么真有用",font=ft,fill="#ffffff")
d.text((70,306),"9 小时 30 分 · 超支 180 元 · 5 项救命",font=fs,fill="#b7b0a5")
d.text((70,390),"附：当天时间轴模板 · 现场调度提示词 · 三个坑",font=ff,fill="#8f8a80")
img.save("/workspace/traework-20261207-moving-review/assets/cover.png")

# comparison
W,H=1080,1100
img=Image.new("RGB",(W,H),PAPER); d=ImageDraw.Draw(img)
fk=F(BOLD,21); fh=F(BOLD,44); fsub=F(REG,23); fleg=F(BOLD,22)
fnum=F(BOLD,44); fcard=F(BOLD,25); fbody=F(REG,21); fnote=F(REG,21)
d.text((65,50),"TRAEWORK · 搬家复盘",font=fk,fill="#b0613f")
d.text((65,84),"42 项清单，搬完后怎么分类",font=fh,fill=DARK)
d.text((65,154),"当天逐项标记 · 不是估算",font=fsub,fill="#6b655c")

segs=[(5,ACCENT,"救命"),(12,"#c99a4b","有用"),(17,"#c9c0b2","没用上"),(8,"#6b4a3f","添乱")]
x=65; total=950
for i,(n,c,_) in enumerate(segs):
    w=total*n/42; x2=x+w-(4 if i<3 else 0)
    d.rounded_rectangle([x,220,x2,272],radius=7,fill=c); x+=w
# labels under segments
x=65
for n,c,label in segs:
    w=total*n/42
    d.text((x+w/2,292),"%s %d"%(label,n),font=fleg,fill=c,anchor="ma")
    x+=w

cards=[
    ("5 项救命",ACCENT,"电梯保护 / 螺丝标签 / 冰箱静置\n最后一箱 / 垃圾清运预约"),
    ("12 项有用",'#9a7134',"常规打包 / 证件随身 / 工具盒\n药品 / 充电线 / 备用钥匙"),
    ("17 项没用上",'#8a8378',"提前卖二手 / 箱子编号 / 颜色标签\n收纳箱 / 保护套 / 标签打印机"),
    ("8 项添乱",'#6b4a3f',"购物清单混进当天 / 过度分类\n重复打包 / 顺序反了"),
]
for i,(title,color,body) in enumerate(cards):
    cx=65+(i%2)*490; cy=350+(i//2)*245
    d.rounded_rectangle([cx,cy,cx+455,cy+215],radius=14,fill="#ffffff")
    d.text((cx+24,cy+22),title,font=fcard,fill=color)
    for j,line in enumerate(body.split("\n")):
        d.text((cx+24,cy+70+j*40),line,font=fbody,fill="#4a4f55")

d.line([(65,862),(1015,862)],fill="#d8d0c4",width=2)
d.text((65,882),"当天 9 小时 30 分 · 预算 2000，实付 2180",font=fnote,fill="#6b655c")
d.text((65,920),"真正救命的 5 项，都和「当天会不会卡住」有关",font=F(BOLD,22),fill=ACCENT)
img.save("/workspace/traework-20261207-moving-review/assets/compare.png")

# pack
W,H=1080,2700
img=Image.new("RGB",(W,H),PAPER); d=ImageDraw.Draw(img)
fk=F(BOLD,20); fp=F(BOLD,55); fps=F(REG,25); fb=F(BOLD,30); fs=F(BOLD,35)
frow=F(REG,23); fth=F(BOLD,23); fcode=F(REG,22); fchk=F(REG,24); fft=F(REG,22); fcta=F(BOLD,30)

d.rounded_rectangle([40,40,1040,300],radius=22,fill=INK)
d.text((80,78),"TRAEWORK · 资料包",font=fk,fill="#b7b0a5")
d.text((80,112),"「复盘」资料包",font=fp,fill="#ffffff")
d.text((80,200),"搬家当天时间轴 + 调度提示词 + 三个坑",font=fps,fill="#cfc8bd")

def sec(y,num,title):
    d.rounded_rectangle([60,y,126,y+52],radius=10,fill=ACCENT)
    d.text((93,y+26),num,font=fb,fill="#ffffff",anchor="mm")
    d.text((146,y+26),title,font=fs,fill=DARK,anchor="lm")

sec(350,"01","搬家当天时间轴")
cols=[60,230,430,620,1020]
hy=430
d.rounded_rectangle([cols[0],hy,cols[4],hy+68],radius=12,fill=DARK)
for xx,lab in [(cols[0],"时间"),(cols[1],"阶段"),(cols[2],"负责人"),(cols[3],"验收项")]:
    d.text((xx+18,hy+34),lab,font=fth,fill="#ffffff",anchor="lm")
rows=[
    ("07:30","楼道/电梯保护","我 + 师傅","转角无裸露"),
    ("08:10","装车（大件先上）","师傅","螺丝袋随车"),
    ("10:20","路上","师傅","跟车清点"),
    ("11:00","卸车（按房间）","师傅 + 家人","箱数对得上"),
    ("13:20","复原（床/厨房）","我","能睡能做饭"),
    ("17:00","收尾/垃圾清运","我","旧家清空"),
]
ry=hy+68
for i,(t,stage,who,check) in enumerate(rows):
    d.rectangle([cols[0],ry,cols[4],ry+94],fill="#ffffff" if i%2==0 else "#eee8dd")
    cy=ry+47
    d.text((cols[0]+18,cy),t,font=frow,fill=ACCENT,anchor="lm")
    d.text((cols[1]+18,cy),stage,font=frow,fill=DARK,anchor="lm")
    d.text((cols[2]+18,cy),who,font=frow,fill="#4a4f55",anchor="lm")
    d.text((cols[3]+18,cy),check,font=frow,fill="#4a4f55",anchor="lm")
    ry+=94

sec(1100,"02","现场调度提示词（可直接复制）")
code_y=1180; code_h=600
d.rounded_rectangle([60,code_y,1020,code_y+code_h],radius=18,fill=INK)
prompt=("你是一个搬家当天现场调度。根据以下条件，输出一张时间轴：\n"
        "- 两居室，3 口人，6 楼无电梯，大件 4 件，预算 2000；\n"
        "- 搬家当天可用 10 小时，3 名师傅。\n"
        "要求：\n"
        "1. 按时间排：保护、装车、路上、卸车、复原；\n"
        "2. 每段写开始时间、时长、负责人（我/家人/师傅）；\n"
        "3. 每段结束设一个验收项；\n"
        "4. 单列「可能加钱」的项，并给预算上限；\n"
        "5. 不要推荐搬家公司，不要写购物清单。\n"
        "只输出时间轴和验收表。")
ly=code_y+40
for ln in wrap(d,prompt,fcode,880):
    d.text((92,ly),ln,font=fcode,fill="#e9e4da"); ly+=42

sec(1870,"03","三个坑，搬家前逐条打勾")
checks=[
    "清单按时间排，别按房间排",
    "预算留 15%，楼层费/超距费自己加",
    "每段写负责人，别让一个人跑全场",
]
cy=1950
for i,t in enumerate(checks):
    d.rounded_rectangle([60,cy,1020,cy+145],radius=16,fill="#ffffff")
    d.rectangle([95,cy+46,147,cy+98],outline=ACCENT,width=3)
    d.text((175,cy+72),t,font=fchk,fill="#33383d",anchor="lm")
    d.text((980,cy+72),str(i+1),font=F(BOLD,30),fill="#d8d0c4",anchor="rm")
    cy+=166

d.line([(120,2460),(960,2460)],fill="#d8d0c4",width=2)
d.text((W/2,2506),"TraeWork · 一个人用 AI 干活的实测记录",font=fft,fill="#6b655c",anchor="mm")
d.text((W/2,2562),"公众号后台回复「复盘」领取",font=fcta,fill=ACCENT,anchor="mm")
img.save("/workspace/traework-20261207-moving-review/assets/pack.png")
print("done")
