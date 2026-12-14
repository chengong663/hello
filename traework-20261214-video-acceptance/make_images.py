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
# video play motif
d.rounded_rectangle([(846,70),(1018,196)],radius=10,outline="#2a3037",width=2)
d.polygon([(912,112),(912,154),(946,133)],fill=ACCENT)
d.line([(866,210),(998,210)],fill="#3a4148",width=4)
d.rectangle([((866+998)//2-5,204),((866+998)//2+5,216)],fill=ACCENT)

fl=F(REG,23); fn=F(BOLD,104); ft=F(BOLD,38); fs=F(REG,23); ff=F(REG,21)
d.text((70,42),"TraeWork · 一个人用 AI 干活",font=fl,fill=MUTED)
x=70
for t,c in [("3 个","#ffffff"),(" → ","#6f6a62"),("1 个",ACCENT)]:
    d.text((x,92),t,font=fn,fill=c); x+=tw(d,t,fn)
d.text((70,242),"3 个 AI 看同一段工地视频，只有 1 个能签字",font=ft,fill="#ffffff")
d.text((70,306),"12 项事实 · 4 项评分 · 读错一个数就废",font=fs,fill="#b7b0a5")
d.text((70,390),"附：验收记录模板 · 视频提示词 · 三个坑",font=ff,fill="#8f8a80")
img.save("/workspace/traework-20261214-video-acceptance/assets/cover.png")

# compare
W,H=1080,780
img=Image.new("RGB",(W,H),PAPER); d=ImageDraw.Draw(img)
fk=F(BOLD,21); fh=F(BOLD,42); fsub=F(REG,23)
fth=F(BOLD,21); fname=F(BOLD,23); fnum=F(BOLD,25); fnote=F(REG,20)
d.text((65,50),"TRAEWORK · 工具实测",font=fk,fill="#b0613f")
d.text((65,84),"同一段 3 分钟视频，4 项各 5 分",font=fh,fill=DARK)
d.text((65,152),"12 项可核对事实，谁写成了能签字的记录",font=fsub,fill="#6b655c")

cols=[65,330,470,610,750,900]
hy=215
d.rounded_rectangle([cols[0],hy,1015,hy+70],radius=10,fill=DARK)
for xx,lab in [(cols[0],"工具"),(cols[1],"事实准确"),(cols[2],"时间点"),(cols[3],"可核对"),(cols[4],"可直接用"),(cols[5],"总分")]:
    d.text((xx+14,hy+35),lab,font=fth,fill="#ffffff",anchor="lm")
rows=[
    ("通用大模型",2,3,3,2,"10",MUTED),
    ("视频原生模型",4,4,4,3,"15",DARK),
    ("多模态助手",5,4,4,4,"17",ACCENT),
]
ry=hy+70
for i,(name,a,b,c,e,total,color) in enumerate(rows):
    d.rectangle([cols[0],ry,1015,ry+105],fill="#ffffff" if i%2==0 else "#eee8dd")
    cy=ry+52
    d.text((cols[0]+14,cy),name,font=fname,fill=color,anchor="lm")
    for xx,v in [(cols[1],a),(cols[2],b),(cols[3],c),(cols[4],e)]:
        d.text((xx+50,cy),str(v),font=fnum,fill="#4a4f55",anchor="mm")
    d.text((cols[5]+40,cy),total+"/20",font=fnum,fill=color,anchor="mm")
    ry+=105

d.line([(65,ry+22),(1015,ry+22)],fill="#d8d0c4",width=2)
d.text((65,ry+40),"没有时间点的记录，不能当证据；读数读错一位，整页作废。",font=fnote,fill="#6b655c")
d.text((65,ry+76),"只有多模态助手的输出能直接打印签字。",font=F(BOLD,21),fill=ACCENT)
img.save("/workspace/traework-20261214-video-acceptance/assets/compare.png")

# pack
W,H=1080,2600
img=Image.new("RGB",(W,H),PAPER); d=ImageDraw.Draw(img)
fk=F(BOLD,20); fp=F(BOLD,55); fps=F(REG,25); fb=F(BOLD,30); fs=F(BOLD,35)
fth=F(BOLD,21); fcell=F(REG,21); fcode=F(REG,21); fchk=F(REG,23); fft=F(REG,22); fcta=F(BOLD,30)

d.rounded_rectangle([40,40,1040,300],radius=22,fill=INK)
d.text((80,78),"TRAEWORK · 资料包",font=fk,fill="#b7b0a5")
d.text((80,112),"「验收」资料包",font=fp,fill="#ffffff")
d.text((80,200),"验收记录模板 + 视频提示词 + 三个坑",font=fps,fill="#cfc8bd")

def sec(y,num,title):
    d.rounded_rectangle([60,y,126,y+52],radius=10,fill=ACCENT)
    d.text((93,y+26),num,font=fb,fill="#ffffff",anchor="mm")
    d.text((146,y+26),title,font=fs,fill=DARK,anchor="lm")

sec(350,"01","验收记录表长这样")
cols=[60,190,480,760,1020]
hy=430
d.rounded_rectangle([cols[0],hy,cols[4],hy+64],radius=10,fill=DARK)
for xx,lab in [(cols[0],"时间点"),(cols[1],"画面内容"),(cols[2],"读数/结论"),(cols[3],"证据")]:
    d.text((xx+16,hy+32),lab,font=fth,fill="#ffffff",anchor="lm")
rows=[
    ("0:38","打压表指针","0.79MPa","截图 P2"),
    ("1:12","强弱电交叉","包锡纸，待确认","截图 P5"),
    ("2:04","配电箱","12 回路，标签全","截图 P9"),
    ("2:31","线管间距","约 1.2 米","截图 P11"),
]
ry=hy+64
for i,(a,b,c,e) in enumerate(rows):
    d.rectangle([cols[0],ry,cols[4],ry+92],fill="#ffffff" if i%2==0 else "#eee8dd")
    cy=ry+46
    d.text((cols[0]+16,cy),a,font=F(BOLD,22),fill=ACCENT,anchor="lm")
    d.text((cols[1]+16,cy),b,font=fcell,fill=DARK,anchor="lm")
    d.text((cols[2]+16,cy),c,font=fcell,fill="#4a4f55",anchor="lm")
    d.text((cols[3]+16,cy),e,font=fcell,fill="#4a4f55",anchor="lm")
    ry+=92

sec(900,"02","视频转记录提示词（可直接复制）")
code_y=980; code_h=660
d.rounded_rectangle([60,code_y,1020,code_y+code_h],radius=18,fill=INK)
prompt=("你是一个工地验收记录员。下面是一段 3 分钟的水电验收视频，\n"
        "以及我列好的验收清单。\n"
        "请输出一张表，列：时间点、画面内容、读数（照抄）、\n"
        "对应清单项、是否符合、是否建议截图。\n"
        "规则：\n"
        "1. 只写视频里能直接看到的事实，不要推断，不要评价；\n"
        "2. 每条必须有时间点，没有时间点的条目删掉；\n"
        "3. 读数照抄，看不清就写「待确认」，不要猜；\n"
        "4. 清单里有、视频里没拍到的项，单列「未拍到」；\n"
        "5. 不要给整改建议，只做记录。\n"
        "输出表格，不要写总结。")
ly=code_y+40
for ln in wrap(d,prompt,fcode,880):
    d.text((92,ly),ln,font=fcode,fill="#e9e4da"); ly+=41

sec(1730,"03","三个坑，验前逐条打勾")
checks=[
    "没时间点的描述，一律删掉",
    "压力表/电表读数，人工复核",
    "记录压到一页，只留可复核事实",
]
cy=1810
for i,t in enumerate(checks):
    d.rounded_rectangle([60,cy,1020,cy+140],radius=16,fill="#ffffff")
    d.rectangle([95,cy+44,145,cy+94],outline=ACCENT,width=3)
    d.text((175,cy+69),t,font=fchk,fill="#33383d",anchor="lm")
    d.text((980,cy+69),str(i+1),font=F(BOLD,30),fill="#d8d0c4",anchor="rm")
    cy+=160

d.line([(120,2400),(960,2400)],fill="#d8d0c4",width=2)
d.text((W/2,2446),"TraeWork · 一个人用 AI 干活的实测记录",font=fft,fill="#6b655c",anchor="mm")
d.text((W/2,2502),"公众号后台回复「验收」领取",font=fcta,fill=ACCENT,anchor="mm")
img.save("/workspace/traework-20261214-video-acceptance/assets/pack.png")
print("done")
