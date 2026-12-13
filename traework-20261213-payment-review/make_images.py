# -*- coding: utf-8 -*-
from PIL import Image, ImageDraw, ImageFont

BOLD="/usr/share/fonts/opentype/noto-cjk-otf/NotoSansCJKsc-Bold.otf"
REG="/usr/share/fonts/opentype/noto-cjk-otf/NotoSansCJKsc-Regular.otf"
INK="#14181c"; PAPER="#f6f2ea"; ACCENT="#d9482b"; MUTED="#8f8a80"; DARK="#1f2328"
GREEN="#2f7d6b"; GOLD="#b98434"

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
d.rounded_rectangle([(846,58),(1018,216)],radius=10,outline="#2a3037",width=2)
for k,yy in enumerate([86,124,162]):
    d.rectangle([866,yy,890,yy+24],outline=ACCENT if k==1 else "#3a4148",width=2)
    if k==1:
        d.line([(871,yy+12),(877,yy+19)],fill=ACCENT,width=3)
        d.line([(877,yy+19),(886,yy+6)],fill=ACCENT,width=3)
    if k==0:
        d.line([(896,yy+12),(1000,yy+12)],fill="#3a4148",width=3)
    elif k==1:
        d.line([(896,yy+12),(1000,yy+12)],fill="#3a4148",width=3)
    else:
        d.line([(896,yy+12),(1000,yy+12)],fill="#3a4148",width=3)
d.line([(866,196),(1000,196)],fill=ACCENT,width=3)

fl=F(REG,23); fn=F(BOLD,104); ft=F(BOLD,40); fs=F(REG,23); ff=F(REG,21)
d.text((70,42),"TraeWork · 一个人用 AI 干活",font=fl,fill=MUTED)
x=70
for t,c in [("6 个","#ffffff"),(" → ","#6f6a62"),("3 个",ACCENT)]:
    d.text((x,90),t,font=fn,fill=c); x+=tw(d,t,fn)
d.text((70,240),"付款表执行 45 天，6 个节点卡了 3 个",font=ft,fill="#ffffff")
d.text((70,306),"2 次暂缓 · 1 次扣减 · 拖了 9 天",font=fs,fill="#b7b0a5")
d.text((70,390),"附：卡点处理表 · 复盘提示词 · 三个坑",font=ff,fill="#8f8a80")
img.save("/workspace/traework-20261213-payment-review/assets/cover.png")

# compare table
W,H=1080,1020
img=Image.new("RGB",(W,H),PAPER); d=ImageDraw.Draw(img)
fk=F(BOLD,21); fh=F(BOLD,43); fsub=F(REG,23)
fth=F(BOLD,21); fcell=F(REG,21); fstat=F(BOLD,21); fnote=F(REG,20)
d.text((65,50),"TRAEWORK · 执行复盘",font=fk,fill="#b0613f")
d.text((65,84),"6 个节点，卡了 3 个",font=fh,fill=DARK)
d.text((65,152),"开工 45 天，走到第 4 个节点；2 次暂缓，1 次扣减",font=fsub,fill="#6b655c")

cols=[65,250,610,830,1015]
hy=215
d.rounded_rectangle([cols[0],hy,cols[4],hy+62],radius=10,fill=DARK)
for xx,lab in [(cols[0],"节点"),(cols[1],"卡在哪"),(cols[2],"怎么处理"),(cols[3],"状态")]:
    d.text((xx+14,hy+31),lab,font=fth,fill="#ffffff",anchor="lm")
rows=[
    ("签约","—","按时付","已付",GREEN),
    ("拆改","垃圾未清、2 处空鼓","暂缓 3 天","已付",ACCENT),
    ("水电","打压掉 0.05MPa","暂缓 5 天，扣 2000","已付",ACCENT),
    ("泥木","空鼓率 8%","返工 3 天，扣 1200","已付",ACCENT),
    ("竣工","—","未到节点","未到",MUTED),
    ("尾款","—","未到节点","未到",MUTED),
]
ry=hy+62
for i,(a,b,c,e,color) in enumerate(rows):
    d.rectangle([cols[0],ry,cols[4],ry+92],fill="#ffffff" if i%2==0 else "#eee8dd")
    cy=ry+46
    d.text((cols[0]+14,cy),a,font=F(BOLD,22),fill=DARK,anchor="lm")
    d.text((cols[1]+14,cy),b,font=fcell,fill="#4a4f55",anchor="lm")
    d.text((cols[2]+14,cy),c,font=fcell,fill="#4a4f55",anchor="lm")
    d.text((cols[3]+14,cy),e,font=fstat,fill=color,anchor="lm")
    ry+=92

d.line([(65,ry+22),(1015,ry+22)],fill="#d8d0c4",width=2)
d.text((65,ry+40),"3 个卡点 · 2 次暂缓 · 1 次扣减 · 工期拖 9 天",font=F(BOLD,21),fill=ACCENT)
d.text((65,ry+76),"钱没有少付，只是晚付和扣减。",font=fnote,fill="#6b655c")
img.save("/workspace/traework-20261213-payment-review/assets/compare.png")

# pack
W,H=1080,2700
img=Image.new("RGB",(W,H),PAPER); d=ImageDraw.Draw(img)
fk=F(BOLD,20); fp=F(BOLD,55); fps=F(REG,25); fb=F(BOLD,30); fs=F(BOLD,35)
fth=F(BOLD,21); fcell=F(REG,21); fcode=F(REG,21); fchk=F(REG,23); fft=F(REG,22); fcta=F(BOLD,30)

d.rounded_rectangle([40,40,1040,300],radius=22,fill=INK)
d.text((80,78),"TRAEWORK · 资料包",font=fk,fill="#b7b0a5")
d.text((80,112),"「整改」资料包",font=fp,fill="#ffffff")
d.text((80,200),"卡点处理 + 复盘提示词 + 整改通知模板",font=fps,fill="#cfc8bd")

def sec(y,num,title):
    d.rounded_rectangle([60,y,126,y+52],radius=10,fill=ACCENT)
    d.text((93,y+26),num,font=fb,fill="#ffffff",anchor="mm")
    d.text((146,y+26),title,font=fs,fill=DARK,anchor="lm")

sec(350,"01","三个卡点，怎么处理")
cols=[60,300,660,1020]
hy=430
d.rounded_rectangle([cols[0],hy,cols[3],hy+64],radius=10,fill=DARK)
for xx,lab in [(cols[0],"卡点"),(cols[1],"怎么处理"),(cols[2],"依据")]:
    d.text((xx+16,hy+32),lab,font=fth,fill="#ffffff",anchor="lm")
rows=[
    ("垃圾/空鼓","暂缓 3 天，清完补好再付","触发条件是实物"),
    ("打压掉压","暂缓 5 天，扣 2000","0.8MPa/30 分钟"),
    ("空鼓 8%","返工 3 天，扣材料费 1200","空鼓率<5%"),
]
ry=hy+64
for i,(a,b,c) in enumerate(rows):
    d.rectangle([cols[0],ry,cols[3],ry+120],fill="#ffffff" if i%2==0 else "#eee8dd")
    cy=ry+60
    d.text((cols[0]+16,cy),a,font=F(BOLD,22),fill=ACCENT,anchor="lm")
    d.text((cols[1]+16,cy),b,font=fcell,fill=DARK,anchor="lm")
    d.text((cols[2]+16,cy),c,font=fcell,fill="#4a4f55",anchor="lm")
    ry+=120

sec(900,"02","复盘提示词（可直接复制）")
code_y=980; code_h=640
d.rounded_rectangle([60,code_y,1020,code_y+code_h],radius=18,fill=INK)
prompt=("你是一个装修付款执行复盘助手。下面是我原来的付款节点表\n"
        "和实际执行记录，包含卡点、整改天数、扣款。\n"
        "请输出四张表：\n"
        "1. 卡点表：节点、卡在哪、暂缓几天、最终怎么解决；\n"
        "2. 扣款表：扣了多少、依据哪条验收项、是否复验通过；\n"
        "3. 改表建议：下一版付款表要加的列和条款；\n"
        "4. 下一版付款节点表：保留原有节点，加「整改期限」\n"
        "   「扣款规则」「延期违约金」三列。\n"
        "只输出表格，不要写感想。")
ly=code_y+40
for ln in wrap(d,prompt,fcode,880):
    d.text((92,ly),ln,font=fcode,fill="#e9e4da"); ly+=41

sec(1700,"03","三个坑，下次签合同前打勾")
checks=[
    "暂缓不等于扣款，要写整改期限",
    "验收数字当场测，别等事后",
    "工期违约金写进合同，按天算",
]
cy=1780
for i,t in enumerate(checks):
    d.rounded_rectangle([60,cy,1020,cy+140],radius=16,fill="#ffffff")
    d.rectangle([95,cy+44,145,cy+94],outline=ACCENT,width=3)
    d.text((175,cy+69),t,font=fchk,fill="#33383d",anchor="lm")
    d.text((980,cy+69),str(i+1),font=F(BOLD,30),fill="#d8d0c4",anchor="rm")
    cy+=160

# rectification notice template
sec(2290,"04","整改通知模板（复制到微信）")
d.rounded_rectangle([60,2370,1020,2470],radius=14,fill="#ffffff")
d.text((90,2392),"「XX 节点验收未通过：问题 1/2/3。请于 3 天内整改，",font=F(REG,20),fill="#4a4f55")
d.text((90,2426),"逾期按每天 500 元从节点款扣减。整改后复验，通过即付。」",font=F(REG,20),fill="#4a4f55")

d.line([(120,2530),(960,2530)],fill="#d8d0c4",width=2)
d.text((W/2,2576),"TraeWork · 一个人用 AI 干活的实测记录",font=fft,fill="#6b655c",anchor="mm")
d.text((W/2,2632),"公众号后台回复「整改」领取",font=fcta,fill=ACCENT,anchor="mm")
img.save("/workspace/traework-20261213-payment-review/assets/pack.png")
print("done")
