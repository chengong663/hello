# -*- coding: utf-8 -*-
from PIL import Image, ImageDraw, ImageFont

BOLD = "/usr/share/fonts/opentype/noto-cjk-otf/NotoSansCJKsc-Bold.otf"
REG  = "/usr/share/fonts/opentype/noto-cjk-otf/NotoSansCJKsc-Regular.otf"

INK = "#14181c"
PAPER = "#f6f2ea"
ACCENT = "#d9482b"
MUTED = "#8f8a80"
DARKTXT = "#1f2328"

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
# box motif
for k, (x, y, s) in enumerate([(850, 130, 80), (930, 90, 80), (940, 170, 70)]):
    d.rectangle([x, y, x+s, y+s], outline="#2a3037", width=3)
d.rectangle([930, 90, 1010, 170], outline=ACCENT, width=3)
d.line([(945, 118), (995, 118)], fill=ACCENT, width=4)
d.line([(945, 138), (975, 138)], fill=ACCENT, width=4)
d.text((938, 148), "✓", font=F(BOLD, 28), fill=ACCENT)

f_label = F(REG, 23)
f_num = F(BOLD, 104)
f_title = F(BOLD, 41)
f_sub = F(REG, 23)
f_foot = F(REG, 21)

d.text((70, 42), "TraeWork · 一个人用 AI 干活", font=f_label, fill=MUTED)
parts = [("4 份", "#ffffff"), (" → ", "#6f6a62"), ("1 份", ACCENT)]
x = 70
for t, c in parts:
    d.text((x, 90), t, font=f_num, fill=c)
    x += tw(d, t, f_num)
d.text((70, 240), "同一份搬家清单，AI 漏了什么", font=f_title, fill="#ffffff")
d.text((70, 306), "42 项基准 · 最全的一份也漏了 4 项", font=f_sub, fill="#b7b0a5")
d.text((70, 390), "附：42 项清单模板 · 现场提示词 · 三个坑", font=f_foot, fill="#8f8a80")
img.save("/workspace/traework-20261206-moving-checklist/assets/cover.png")

# ---------------- comparison ----------------
W, H = 1080, 1120
img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

f_kicker = F(BOLD, 21)
f_h1 = F(BOLD, 44)
f_sub = F(REG, 23)
f_name = F(BOLD, 26)
f_bar = F(REG, 21)
f_val = F(BOLD, 26)
f_th = F(BOLD, 22)
f_cell = F(REG, 23)
f_note = F(REG, 20)

d.text((65, 50), "TRAEWORK · 工具实测", font=f_kicker, fill="#b0613f")
d.text((65, 84), "4 个 AI，谁漏得最少", font=f_h1, fill=DARKTXT)
d.text((65, 154), "同一套需求 · 42 项基准清单 · 逐条核对", font=f_sub, fill="#6b655c")

tools = [
    ("通用大模型", 26, "#b9b0a2", "漏 16 项"),
    ("带联网助手", 29, "#c9bfae", "漏 13 项"),
    ("长文本助手", 31, "#a89e8d", "漏 11 项"),
    ("垂类搬家 AI", 38, ACCENT, "漏 4 项"),
]
bx0, bx1 = 300, 940
y = 225
for i, (name, score, color, miss) in enumerate(tools):
    d.text((65, y+18), name, font=f_name, fill=DARKTXT, anchor="lm")
    d.rounded_rectangle([bx0, y, bx1, y+36], radius=8, fill="#e6dfd2")
    w = (bx1 - bx0) * score / 42
    d.rounded_rectangle([bx0, y, bx0 + w, y+36], radius=8, fill=color)
    d.text((bx0 + w + 12, y+18), "%d/42" % score, font=f_val, fill=color, anchor="lm")
    d.text((65, y+62), miss, font=f_bar, fill="#8a8378")
    y += 100

# table
x0, x1, x2 = 65, 245, 760
hy = 660
d.rounded_rectangle([x0, hy, 1015, hy+66], radius=12, fill=DARKTXT)
for xx, label in [(x0, "工具"), (x1, "覆盖"), (x2, "结论")]:
    d.text((xx+20, hy+33), label, font=f_th, fill="#ffffff", anchor="lm")
rows = [
    ("通用大模型", "26 / 42", "不推荐：默认有电梯"),
    ("带联网助手", "29 / 42", "不推荐：写成攻略"),
    ("长文本助手", "31 / 42", "备选：重复项太多"),
    ("垂类搬家 AI", "38 / 42", "✓ 推荐：先删广告"),
]
ry = hy + 66
for i, (name, score, concl) in enumerate(rows):
    d.rectangle([x0, ry, 1015, ry+82], fill="#ffffff" if i % 2 == 0 else "#eee8dd")
    cy = ry + 41
    d.text((x0+20, cy), name, font=f_cell, fill=DARKTXT, anchor="lm")
    d.text((x1+20, cy), score, font=f_cell, fill=ACCENT if i == 3 else "#4a4f55", anchor="lm")
    d.text((x2+20, cy), concl, font=f_cell, fill=ACCENT if i == 3 else "#4a4f55", anchor="lm")
    ry += 82

d.line([(65, ry+16), (1015, ry+16)], fill="#d8d0c4", width=2)
d.text((65, ry+32), "覆盖率 = 清单里明确写出的基准项 / 42；写得模糊也算漏。", font=f_note, fill="#6b655c")
img.save("/workspace/traework-20261206-moving-checklist/assets/compare.png")

# ---------------- resource pack ----------------
W, H = 1080, 2900
img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

f_kick = F(BOLD, 20)
f_pack = F(BOLD, 55)
f_packsub = F(REG, 25)
f_badge = F(BOLD, 30)
f_sec = F(BOLD, 35)
f_item = F(REG, 23)
f_room = F(BOLD, 23)
f_code = F(REG, 22)
f_check = F(REG, 24)
f_foot = F(REG, 22)
f_cta = F(BOLD, 30)

d.rounded_rectangle([40, 40, 1040, 300], radius=22, fill=INK)
d.text((80, 78), "TRAEWORK · 资料包", font=f_kick, fill="#b7b0a5")
d.text((80, 112), "「搬家」资料包", font=f_pack, fill="#ffffff")
d.text((80, 200), "42 项清单节选 + 现场提示词 + 三个坑", font=f_packsub, fill="#cfc8bd")

def section_title(y, num, title):
    d.rounded_rectangle([60, y, 126, y+52], radius=10, fill=ACCENT)
    d.text((93, y+26), num, font=f_badge, fill="#ffffff", anchor="mm")
    d.text((146, y+26), title, font=f_sec, fill=DARKTXT, anchor="lm")

# 01 before 24h
section_title(350, "01", "搬家前 24 小时")
pre = [
    "冰箱清空、断电、化霜，搬完静置 2 小时再通电",
    "洗衣机排水，滚筒固定，进水管拆下收好",
    "衣柜、床架拆好，螺丝装袋写「主卧床」",
    "证件、首饰、电脑单独装一箱，随身带",
    "旧家垃圾清运提前预约，别留到最后",
]
cy = 430
for i, t in enumerate(pre):
    d.rounded_rectangle([60, cy, 1020, cy+72], radius=10, fill="#ffffff" if i % 2 == 0 else "#efe9de")
    d.text((92, cy+36), "□", font=F(REG, 26), fill=ACCENT, anchor="lm")
    d.text((132, cy+36), t, font=f_item, fill="#33383d", anchor="lm")
    cy += 78

# 02 by room
section_title(850, "02", "按房间打包（节选）")
rooms = [
    ("卧室", "床品装袋、衣物按季节、抽屉拍照"),
    ("厨房", "调料封口、碗碟竖放、刀具单独包"),
    ("客厅", "电视原箱、线材贴标签、绿植最后搬"),
    ("卫生间", "洗漱用品装「最后一箱」、镜子包边"),
    ("阳台", "晾衣杆拆下、清洁剂单独放、防漏"),
]
cy = 930
for i, (room, desc) in enumerate(rooms):
    d.rounded_rectangle([60, cy, 1020, cy+80], radius=12, fill="#ffffff" if i % 2 == 0 else "#efe9de")
    d.text((92, cy+40), room, font=f_room, fill=ACCENT, anchor="lm")
    d.text((230, cy+40), desc, font=f_item, fill="#4a4f55", anchor="lm")
    cy += 86

# 03 prompt
section_title(1390, "03", "现场提示词（可直接复制）")
code_y = 1470
code_h = 610
d.rounded_rectangle([60, code_y, 1020, code_y+code_h], radius=18, fill=INK)
prompt = ("你是一个搬家现场负责人。请根据以下条件列一份搬家清单：\n"
          "- 两居室，3 口人，6 楼无电梯；\n"
          "- 大件：冰箱、洗衣机、1.8 米衣柜、1.5 米床；\n"
          "- 预算 2000 元，搬家时间 1 天。\n"
          "输出要求：\n"
          "1. 按房间分区：卧室/厨房/客厅/卫生间/阳台；\n"
          "2. 每项写数量、打包方式、是否易碎；\n"
          "3. 单独列出「最后装车」的箱子；\n"
          "4. 单独列出需要提前 24 小时处理的事；\n"
          "5. 不要推荐搬家公司或品牌，不要写省钱攻略。\n"
          "只输出清单，不要解释。")
lines = wrap(d, prompt, f_code, 880)
ly = code_y + 40
for ln in lines:
    d.text((92, ly), ln, font=f_code, fill="#e9e4da")
    ly += 42

# 04 pitfalls
section_title(2160, "04", "三个坑，搬家前逐条打勾")
checks = [
    "清单不是越长越好，按房间做完就划掉",
    "主动写清楼层、电梯、大件，别让 AI 默认",
    "AI 只列清单，搬家公司自己谈、自己比价",
]
cy = 2240
for i, t in enumerate(checks):
    d.rounded_rectangle([60, cy, 1020, cy+145], radius=16, fill="#ffffff")
    d.rectangle([95, cy+46, 147, cy+98], outline=ACCENT, width=3)
    d.text((175, cy+72), t, font=f_check, fill="#33383d", anchor="lm")
    d.text((980, cy+72), str(i+1), font=F(BOLD, 30), fill="#d8d0c4", anchor="rm")
    cy += 166

d.line([(120, 2760), (960, 2760)], fill="#d8d0c4", width=2)
d.text((W/2, 2806), "TraeWork · 一个人用 AI 干活的实测记录", font=f_foot, fill="#6b655c", anchor="mm")
d.text((W/2, 2862), "公众号后台回复「搬家」领取", font=f_cta, fill=ACCENT, anchor="mm")
img.save("/workspace/traework-20261206-moving-checklist/assets/pack.png")

print("done")
