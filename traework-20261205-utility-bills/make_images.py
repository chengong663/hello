# -*- coding: utf-8 -*-
from PIL import Image, ImageDraw, ImageFont

BOLD = "/usr/share/fonts/opentype/noto-cjk-otf/NotoSansCJKsc-Bold.otf"
REG  = "/usr/share/fonts/opentype/noto-cjk-otf/NotoSansCJKsc-Regular.otf"

INK = "#14181c"
PAPER = "#f6f2ea"
ACCENT = "#d9482b"
MUTED = "#8f8a80"
DARKTXT = "#1f2328"
BLUE = "#3f6f8f"
GREEN = "#2f7d6b"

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
# mini chart motif
bars = [(856, 150, 26, 80), (892, 122, 26, 108), (928, 96, 26, 134),
        (964, 140, 26, 90), (1000, 168, 26, 62)]
for x, y, w, h in bars:
    d.rectangle([x, y, x+w, 230], fill="#2a3037")
d.rectangle([928, 96, 954, 230], fill=ACCENT)
d.line([(846, 230), (1030, 230)], fill="#3a4148", width=3)
d.ellipse([(920, 138), (962, 180)], outline=ACCENT, width=3)

f_label = F(REG, 23)
f_num = F(BOLD, 104)
f_title = F(BOLD, 43)
f_sub = F(REG, 23)
f_foot = F(REG, 21)

d.text((70, 42), "TraeWork · 一个人用 AI 干活", font=f_label, fill=MUTED)
parts = [("3 年", "#ffffff"), (" → ", "#6f6a62"), ("2 小时", ACCENT)]
x = 70
for t, c in parts:
    d.text((x, 90), t, font=f_num, fill=c)
    x += tw(d, t, f_num)
d.text((70, 240), "把水电燃气账单做成年度支出图", font=f_title, fill="#ffffff")
d.text((70, 306), "108 张账单 · 432 条明细 · 揪出 3 个异常", font=f_sub, fill="#b7b0a5")
d.text((70, 390), "附：三表合一模板 · 分析提示词 · 三个坑", font=f_foot, fill="#8f8a80")
img.save("/workspace/traework-20261205-utility-bills/assets/cover.png")

# ---------------- chart comparison ----------------
W, H = 1080, 1160
img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

f_kicker = F(BOLD, 21)
f_h1 = F(BOLD, 44)
f_sub = F(REG, 23)
f_month = F(REG, 15)
f_tag = F(BOLD, 19)
f_card_h = F(BOLD, 23)
f_card_b = F(REG, 20)
f_note = F(REG, 21)

d.text((65, 48), "TRAEWORK · 3 年账单复盘", font=f_kicker, fill="#b0613f")
d.text((65, 82), "36 个月，哪里在偷偷多花钱", font=f_h1, fill=DARKTXT)
d.text((65, 150), "108 张账单 · 432 条明细 · 三年合计 20,280 元", font=f_sub, fill="#6b655c")

# monthly data
months = []
for i in range(36):
    m = i % 12
    v = 470 + ((i * 37) % 60)
    if m in (5, 6, 7):
        v += 150
    if m in (0, 1, 11):
        v += 110
    months.append(v)
months[18] += 240   # 2023-07 electric
months[24] += 150   # 2024-01 gas
months[31] += 160   # 2024-08 water
anomalies = {18: "电 486", 24: "气 312", 31: "水 128"}

bx0, bx1, base, top = 65, 1015, 690, 220
maxv = 1100
d.line([(bx0, base), (bx1, base)], fill="#c9c0b2", width=2)
for i, v in enumerate(months):
    slot = (bx1 - bx0) / 36
    x = bx0 + i * slot + (slot - 18) / 2
    h = (v / maxv) * (base - top)
    color = ACCENT if i in anomalies else "#b9b0a2"
    d.rounded_rectangle([x, base - h, x + 18, base], radius=3, fill=color)
    if i % 6 == 0:
        yy = 2022 + i // 12
        mm = i % 12 + 1
        d.text((x + 9, base + 12), "%02d-%02d" % (yy % 100, mm), font=f_month, fill="#8a8378", anchor="ma")
for i, label in anomalies.items():
    slot = (bx1 - bx0) / 36
    x = bx0 + i * slot + (slot - 18) / 2
    h = (months[i] / maxv) * (base - top)
    d.text((x + 9, base - h - 26), label, font=f_tag, fill=ACCENT, anchor="ma")

# anomaly cards
cards = [
    ("2023-07 电费", "486 元", "同比 +68%", "三档电价 + 空调"),
    ("2024-01 燃气", "312 元", "同比 +52%", "壁挂炉 + 抄表跨期"),
    ("2024-08 水费", "128 元", "同比 +90%", "马桶暗漏（已修）"),
]
cw, gap, cy = 300, 25, 800
for i, (title, value, yoy, reason) in enumerate(cards):
    x = 65 + i * (cw + gap)
    d.rounded_rectangle([x, cy, x + cw, cy + 235], radius=14, fill="#ffffff")
    d.text((x + 22, cy + 24), title, font=f_card_h, fill="#4a4f55")
    d.text((x + 22, cy + 66), value, font=F(BOLD, 38), fill=ACCENT)
    d.text((x + 22, cy + 122), yoy, font=F(BOLD, 21), fill="#6b655c")
    d.text((x + 22, cy + 166), reason, font=f_card_b, fill="#4a4f55")
    d.text((x + 22, cy + 198), "需现场确认" if i < 2 else "已核实", font=F(REG, 18), fill="#9a9388")

d.line([(65, 1082), (1015, 1082)], fill="#d8d0c4", width=2)
d.text((65, 1100), "修好暗漏后，9 月水费从 128 元回到 71 元", font=f_note, fill="#6b655c")
img.save("/workspace/traework-20261205-utility-bills/assets/compare.png")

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
f_cell = F(REG, 23)
f_code = F(REG, 21)
f_check = F(REG, 24)
f_foot = F(REG, 22)
f_cta = F(BOLD, 30)

d.rounded_rectangle([40, 40, 1040, 300], radius=22, fill=INK)
d.text((80, 78), "TRAEWORK · 资料包", font=f_kick, fill="#b7b0a5")
d.text((80, 112), "「账单」资料包", font=f_pack, fill="#ffffff")
d.text((80, 200), "三表合一模板 + 分析提示词 + 三个坑", font=f_packsub, fill="#cfc8bd")
d.rounded_rectangle([80, 246, 300, 278], radius=16, fill=ACCENT)
d.text((190, 262), "回复「账单」领取", font=F(BOLD, 19), fill="#ffffff", anchor="mm")

def section_title(y, num, title):
    d.rounded_rectangle([60, y, 126, y+52], radius=10, fill=ACCENT)
    d.text((93, y+26), num, font=f_badge, fill="#ffffff", anchor="mm")
    d.text((146, y+26), title, font=f_sec, fill=DARKTXT, anchor="lm")

# 01 template
section_title(350, "01", "三表合一模板")
cols = [60, 210, 330, 620, 760, 1020]
hy = 430
d.rounded_rectangle([cols[0], hy, cols[5], hy+70], radius=12, fill=DARKTXT)
for xx, label in [(cols[0], "月份"), (cols[1], "类型"), (cols[2], "账单周期"),
                  (cols[3], "用量"), (cols[4], "金额")]:
    d.text((xx+18, hy+35), label, font=f_th, fill="#ffffff", anchor="lm")

rows = [
    ("2024-08", "电", "07-25 ~ 08-24", "412 度", "286 元"),
    ("2024-08", "水", "07-26 ~ 08-25", "18 吨", "128 元"),
    ("2024-08", "气", "07-20 ~ 08-19", "32 方", "96 元"),
]
ry = hy + 70
for i, row in enumerate(rows):
    d.rectangle([cols[0], ry, cols[5], ry+105], fill="#ffffff" if i % 2 == 0 else "#eee8dd")
    cy = ry + 52
    for j, val in enumerate(row):
        d.text((cols[j]+18, cy), val, font=f_cell, fill=DARKTXT if j == 0 else "#4a4f55", anchor="lm")
    ry += 105

# 02 prompt
section_title(860, "02", "异常分析提示词（可直接复制）")
code_y = 940
code_h = 590
d.rounded_rectangle([60, code_y, 1020, code_y+code_h], radius=18, fill=INK)
prompt = ("你是一个家庭能源账单分析助手。下面是我三年的水电燃气账单 CSV，\n"
          "字段：月份,类型,账单周期,用量,单位,金额,单价。\n"
          "请只做四件事：\n"
          "1. 检查缺失月份和重复记录，列出来，不要补数；\n"
          "2. 按类型汇总每年的用量、金额、平均单价；\n"
          "3. 找出金额或用量同比变化超过 30% 的月份，按幅度排序；\n"
          "4. 对每个异常月份给出 3 个最可能的原因，并标注「需现场确认」。\n"
          "不要估算缺失数据，不要给节能建议，只输出表格和异常清单。")
lines = wrap(d, prompt, f_code, 880)
ly = code_y + 38
for ln in lines:
    d.text((92, ly), ln, font=f_code, fill="#e9e4da")
    ly += 40

# 03 pitfalls
section_title(1640, "03", "三个坑，动手前逐条打勾")
checks = [
    "按“账单周期”对齐，别按“出账月”",
    "阶梯电价会跳，别用固定单价反推用量",
    "缺失月份标空，别让 AI 插值补数",
]
cy = 1720
for i, t in enumerate(checks):
    d.rounded_rectangle([60, cy, 1020, cy+145], radius=16, fill="#ffffff")
    d.rectangle([95, cy+46, 147, cy+98], outline=ACCENT, width=3)
    d.text((175, cy+72), t, font=f_check, fill="#33383d", anchor="lm")
    d.text((980, cy+72), str(i+1), font=F(BOLD, 30), fill="#d8d0c4", anchor="rm")
    cy += 166

d.line([(120, 2280), (960, 2280)], fill="#d8d0c4", width=2)
d.text((W/2, 2326), "TraeWork · 一个人用 AI 干活的实测记录", font=f_foot, fill="#6b655c", anchor="mm")
d.text((W/2, 2382), "公众号后台回复「账单」领取", font=f_cta, fill=ACCENT, anchor="mm")
img.save("/workspace/traework-20261205-utility-bills/assets/pack.png")

print("done")
