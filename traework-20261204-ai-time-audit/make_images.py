# -*- coding: utf-8 -*-
from PIL import Image, ImageDraw, ImageFont

BOLD = "/usr/share/fonts/opentype/noto-cjk-otf/NotoSansCJKsc-Bold.otf"
REG  = "/usr/share/fonts/opentype/noto-cjk-otf/NotoSansCJKsc-Regular.otf"

INK = "#14181c"
PAPER = "#f6f2ea"
ACCENT = "#d9482b"
MUTED = "#8f8a80"
DARKTXT = "#1f2328"
GREEN = "#2f7d6b"
RED = "#b23a2e"
GREY = "#c9c0b2"

def F(path, size):
    return ImageFont.truetype(path, size)

def tw(draw, text, font):
    b = draw.textbbox((0, 0), text, font=font)
    return b[2] - b[0]

def wrap(draw, text, font, maxw):
    lines, cur = [], ""
    for ch in text:
        if ch == "\n":
            lines.append(cur); cur = ""; continue
        if tw(draw, cur + ch, font) <= maxw:
            cur += ch
        else:
            lines.append(cur); cur = ch
    if cur:
        lines.append(cur)
    return lines

# ---------------- cover ----------------
W, H = 1080, 460
img = Image.new("RGB", (W, H), INK)
d = ImageDraw.Draw(img)

for i in range(0, W, 24):
    d.line([(i, H - 1), (i + 12, H - 1)], fill="#22282e", width=2)
# clock motif
d.ellipse([(858, 58), (1008, 208)], outline="#2a3037", width=3)
d.line([(933, 133), (933, 88)], fill=ACCENT, width=5)
d.line([(933, 133), (972, 148)], fill=ACCENT, width=5)
d.ellipse([(925, 125), (941, 141)], fill=ACCENT)

f_label = F(REG, 23)
f_num = F(BOLD, 104)
f_title = F(BOLD, 44)
f_sub = F(REG, 23)
f_foot = F(REG, 21)

d.text((70, 42), "TraeWork · 一个人用 AI 干活", font=f_label, fill=MUTED)

parts = [("96 次", "#ffffff"), (" → ", "#6f6a62"), ("12 次", ACCENT)]
total = sum(tw(d, t, f_num) for t, _ in parts)
x = 70
for t, c in parts:
    d.text((x, 90), t, font=f_num, fill=c)
    x += tw(d, t, f_num)

d.text((70, 240), "30 天 AI 用时账本", font=f_title, fill="#ffffff")
d.text((70, 306), "净省 4 小时 24 分，摊到每天 9 分钟", font=f_sub, fill="#b7b0a5")
d.text((70, 390), "附：任务分诊提示词 · 三个坑 · 用时记录模板", font=f_foot, fill="#8f8a80")
img.save("/workspace/traework-20261204-ai-time-audit/assets/cover.png")

# ---------------- comparison ----------------
W, H = 1080, 1040
img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

f_kicker = F(BOLD, 21)
f_h1 = F(BOLD, 45)
f_sub = F(REG, 23)
f_leg = F(BOLD, 23)
f_th = F(BOLD, 23)
f_type = F(BOLD, 27)
f_cell = F(REG, 25)
f_num2 = F(BOLD, 28)
f_note = F(REG, 21)

d.text((65, 50), "TRAEWORK · 30 天用时记录", font=f_kicker, fill="#b0613f")
d.text((65, 84), "96 次调用，时间都去哪了", font=f_h1, fill=DARKTXT)
d.text((65, 154), "个人记录 · 净影响单位：分钟", font=f_sub, fill="#6b655c")

# stacked bar
bx, bw, by, bh = 65, 950, 232, 44
segs = [
    (12, GREEN, "省时 12 次"),
    (53, GREY, "持平 53 次"),
    (31, RED, "倒贴 31 次"),
]
x = bx
for i, (n, color, _) in enumerate(segs):
    w = bw * n / 96
    x2 = x + w - (3 if i < 2 else 0)
    d.rounded_rectangle([x, by, x2, by+bh], radius=7, fill=color)
    x += w

# legend
lx = bx
for n, color, label in segs:
    d.rounded_rectangle([lx, 308, lx+18, 326], radius=4, fill=color)
    d.text((lx+28, 317), label, font=f_leg, fill="#4a4f55", anchor="lm")
    lx += 300

# table
x0, x1, x2, x3 = 65, 395, 565, 815
head_y = 378
rowh = 138
d.rounded_rectangle([x0, head_y, 1015, head_y+70], radius=12, fill=DARKTXT)
for xx, label in [(x0, "类型"), (x1, "次数"), (x2, "平均"), (x3, "净影响")]:
    d.text((xx+22, head_y+35), label, font=f_th, fill="#ffffff", anchor="lm")

rows = [
    ("真省时", "12 次", "省 42 分钟", "+504", GREEN),
    ("基本持平", "53 次", "省 6 分钟", "+318", "#6b655c"),
    ("倒贴时间", "31 次", "多花 18 分钟", "-558", RED),
]
y = head_y + 70
for i, (name, count, avg, net, color) in enumerate(rows):
    d.rectangle([x0, y, 1015, y+rowh], fill="#ffffff" if i % 2 == 0 else "#eee8dd")
    cy = y + rowh/2
    d.text((x0+22, cy), name, font=f_type, fill=color, anchor="lm")
    d.text((x1+22, cy), count, font=f_cell, fill="#4a4f55", anchor="lm")
    d.text((x2+22, cy), avg, font=f_cell, fill="#4a4f55", anchor="lm")
    d.text((x3+22, cy), net, font=f_num2, fill=color, anchor="lm")
    y += rowh

d.line([(65, y+16), (1015, y+16)], fill="#d8d0c4", width=2)
d.text((65, y+34), "净省 264 分钟 = 4 小时 24 分，摊到 30 天约每天 9 分钟", font=f_note, fill="#6b655c")
img.save("/workspace/traework-20261204-ai-time-audit/assets/compare.png")

# ---------------- resource pack ----------------
W, H = 1080, 2500
img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

f_kick = F(BOLD, 20)
f_pack = F(BOLD, 55)
f_packsub = F(REG, 25)
f_badge = F(BOLD, 30)
f_sec = F(BOLD, 35)
f_th = F(BOLD, 23)
f_cell = F(REG, 24)
f_item = F(REG, 23)
f_code = F(REG, 22)
f_check = F(REG, 24)
f_foot = F(REG, 22)
f_cta = F(BOLD, 30)

d.rounded_rectangle([40, 40, 1040, 300], radius=22, fill=INK)
d.text((80, 78), "TRAEWORK · 资料包", font=f_kick, fill="#b7b0a5")
d.text((80, 112), "「账本」资料包", font=f_pack, fill="#ffffff")
d.text((80, 200), "用时记录模板 + 分诊提示词 + 三个坑", font=f_packsub, fill="#cfc8bd")
d.rounded_rectangle([80, 246, 300, 278], radius=16, fill=ACCENT)
d.text((190, 262), "回复「账本」领取", font=F(BOLD, 19), fill="#ffffff", anchor="mm")

def section_title(y, num, title):
    d.rounded_rectangle([60, y, 126, y+52], radius=10, fill=ACCENT)
    d.text((93, y+26), num, font=f_badge, fill="#ffffff", anchor="mm")
    d.text((146, y+26), title, font=f_sec, fill=DARKTXT, anchor="lm")

# 01 template table
section_title(350, "01", "30 天用时记录模板")
tx0, tx1, tx2, tx3, tx4 = 60, 240, 660, 820, 1020
hy = 430
d.rounded_rectangle([tx0, hy, tx4, hy+70], radius=12, fill=DARKTXT)
for xx, label in [(tx0, "日期"), (tx1, "任务"), (tx2, "我的用时"), (tx3, "省时")]:
    d.text((xx+20, hy+35), label, font=f_th, fill="#ffffff", anchor="lm")

rows = [
    ("03-04", "票据录入 47 张", "78 分钟", "+12"),
    ("03-11", "会议记录转待办", "13 分钟", "+12"),
    ("03-18", "季度汇报 PPT", "70 分钟", "-20"),
]
ry = hy + 70
for i, (day, task, used, saved) in enumerate(rows):
    d.rectangle([tx0, ry, tx4, ry+105], fill="#ffffff" if i % 2 == 0 else "#eee8dd")
    cy = ry + 52
    d.text((tx0+20, cy), day, font=f_cell, fill="#6b655c", anchor="lm")
    d.text((tx1+20, cy), task, font=f_cell, fill=DARKTXT, anchor="lm")
    d.text((tx2+20, cy), used, font=f_cell, fill="#4a4f55", anchor="lm")
    color = GREEN if saved.startswith("+") else RED
    d.text((tx3+20, cy), saved + " 分钟", font=F(BOLD, 25), fill=color, anchor="lm")
    ry += 105
d.text((60, ry+16), "只记“从开始到能交付”的时间，中途打断不计。", font=F(REG, 20), fill="#6b655c")

# 02 prompt
section_title(890, "02", "任务分诊提示词（可直接复制）")
code_y = 970
code_h = 590
d.rounded_rectangle([60, code_y, 1020, code_y+code_h], radius=18, fill=INK)
prompt = ("你是一个时间成本顾问。我给你一个任务，你只做判断，不执行。\n"
          "任务：【写在这里】\n"
          "请输出：\n"
          "1. 这件事适不适合交给 AI：适合 / 不适合 / 只适合做一部分；\n"
          "2. 如果适合，AI 负责哪一段，我负责哪一段；\n"
          "3. 预计 AI 用时、我核对用时；\n"
          "4. 一个 15 分钟内能验证的最小步骤；\n"
          "5. 最可能返工的地方。\n"
          "不要写鼓励的话，不要展开执行。")
lines = wrap(d, prompt, f_code, 880)
ly = code_y + 38
for ln in lines:
    d.text((92, ly), ln, font=f_code, fill="#e9e4da")
    ly += 40

# 03 pitfalls
section_title(1680, "03", "三个坑，开工前逐条打勾")
checks = [
    "把“生成快”当成“完成快”，账要一起算",
    "没写验收标准就开工，最后一定无限改",
    "长链任务不设检查点，错了就一起返工",
]
cy = 1760
for i, t in enumerate(checks):
    d.rounded_rectangle([60, cy, 1020, cy+145], radius=16, fill="#ffffff")
    d.rectangle([95, cy+46, 147, cy+98], outline=ACCENT, width=3)
    d.text((175, cy+72), t, font=f_check, fill="#33383d", anchor="lm")
    d.text((980, cy+72), str(i+1), font=F(BOLD, 30), fill="#d8d0c4", anchor="rm")
    cy += 166

d.line([(120, 2320), (960, 2320)], fill="#d8d0c4", width=2)
d.text((W/2, 2366), "TraeWork · 一个人用 AI 干活的实测记录", font=f_foot, fill="#6b655c", anchor="mm")
d.text((W/2, 2422), "公众号后台回复「账本」领取", font=f_cta, fill=ACCENT, anchor="mm")
img.save("/workspace/traework-20261204-ai-time-audit/assets/pack.png")

print("done")
