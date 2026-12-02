# -*- coding: utf-8 -*-
from PIL import Image, ImageDraw, ImageFont

BOLD = "/usr/share/fonts/opentype/noto-cjk-otf/NotoSansCJKsc-Bold.otf"
REG  = "/usr/share/fonts/opentype/noto-cjk-otf/NotoSansCJKsc-Regular.otf"

INK = "#14181c"
PAPER = "#f6f2ea"
ACCENT = "#d9482b"
GOLD = "#f2c14e"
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

# subtle route decoration
for i in range(0, W, 24):
    d.line([(i, H - 1), (i + 12, H - 1)], fill="#22282e", width=2)
d.ellipse([(880, 60), (1010, 190)], outline="#2a3037", width=2)
d.ellipse([(925, 105), (965, 145)], outline=ACCENT, width=3)
d.ellipse([(940, 120), (950, 130)], fill=ACCENT)
for x, y in [(860, 300), (900, 250), (955, 290), (1000, 230)]:
    d.ellipse([(x-6, y-6), (x+6, y+6)], fill="#3a4148")

f_label = F(REG, 23)
f_num = F(BOLD, 116)
f_title = F(BOLD, 51)
f_sub = F(BOLD, 33)
f_foot = F(REG, 22)

d.text((70, 42), "TraeWork · 一个人用 AI 干活", font=f_label, fill=MUTED)

# big 5 -> 2
parts = [("5", "#ffffff"), (" → ", "#6f6a62"), ("2", ACCENT)]
total = sum(tw(d, t, f_num) for t, _ in parts)
x = (W - total) / 2
for t, c in parts:
    d.text((x, 78), t, font=f_num, fill=c)
    x += tw(d, t, f_num)

d.text((W/2, 262), "试了 5 个 AI 做旅行攻略", font=f_title, fill="#ffffff", anchor="mm")
d.text((W/2, 332), "只有 2 个能直接用", font=f_sub, fill=ACCENT, anchor="mm")
d.text((W/2, 404), "苏州 3 天 2 晚 · 实测 2 小时 · 附提示词与避坑清单", font=f_foot, fill="#9a948a", anchor="mm")
img.save("/workspace/traework-20261202-travel-ai/assets/cover.png")

# ---------------- comparison ----------------
W, H = 1080, 1230
img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

f_kicker = F(BOLD, 21)
f_h1 = F(BOLD, 46)
f_sub = F(REG, 24)
f_th = F(BOLD, 24)
f_tool = F(BOLD, 27)
f_cell = F(REG, 25)
f_conc = F(REG, 22)
f_note = F(REG, 20)

d.text((65, 52), "TRAEWORK · 实测记录", font=f_kicker, fill="#b0613f")
d.text((65, 86), "5 个 AI，谁能直接拿来用", font=f_h1, fill=DARKTXT)
d.text((65, 158), "同一需求：苏州三天两晚，一家三口，预算 3000", font=f_sub, fill="#6b655c")

cols = [65, 375, 525, 645, 755, 1015]
head_y = 220
rowh = 158
# header
d.rounded_rectangle([cols[0], head_y, cols[5], head_y+80], radius=12, fill=DARKTXT)
heads = ["工具", "可用度", "用时", "能改", "结论"]
for i, h in enumerate(heads):
    d.text((cols[i]+22, head_y+40), h, font=f_th, fill="#ffffff", anchor="lm")

rows = [
    ("通用聊天模型", "3.0 / 5", "45 min", "能改", "不推荐\n地点会编", False),
    ("带联网助手", "3.5 / 5", "38 min", "能改", "不推荐\n排得太满", False),
    ("长文本助手", "3.0 / 5", "40 min", "能改", "不推荐\n时间对不上", False),
    ("地图 App AI", "4.5 / 5", "20 min", "部分", "✓ 留下\n地点最准", True),
    ("旅行垂类 AI", "4.0 / 5", "25 min", "能改", "✓ 留下\n动线最顺", True),
]
y = head_y + 80
for idx, (tool, score, mins, editable, concl, keep) in enumerate(rows):
    bg = "#fff8ef" if keep else ("#ffffff" if idx % 2 == 0 else "#eee8dd")
    d.rectangle([cols[0], y, cols[5], y+rowh], fill=bg)
    if keep:
        d.rectangle([cols[0], y, cols[0]+8, y+rowh], fill=ACCENT)
    cy = y + rowh/2
    d.text((cols[0]+24, cy), tool, font=f_tool, fill=DARKTXT, anchor="lm")
    d.text((cols[1]+22, cy), score, font=f_cell, fill=ACCENT if keep else "#4a4f55", anchor="lm")
    d.text((cols[2]+22, cy), mins, font=f_cell, fill="#4a4f55", anchor="lm")
    d.text((cols[3]+22, cy), editable, font=f_cell, fill="#4a4f55", anchor="lm")
    lines = concl.split("\n")
    d.text((cols[4]+22, cy-21), lines[0], font=f_conc, fill=ACCENT if keep else "#6b655c", anchor="lm")
    d.text((cols[4]+22, cy+21), lines[1], font=f_conc, fill="#4a4f55", anchor="lm")
    y += rowh

d.line([(65, y+18), (1015, y+18)], fill="#d8d0c4", width=2)
d.text((65, y+34), "留下：地图 AI + 旅行垂类 AI      评分 = 地点真实性 / 时间可行性 / 可修改性", font=f_note, fill="#6b655c")
img.save("/workspace/traework-20261202-travel-ai/assets/compare.png")

# ---------------- resource pack ----------------
W, H = 1080, 2440
img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

f_kick = F(BOLD, 20)
f_pack = F(BOLD, 55)
f_packsub = F(REG, 25)
f_badge = F(BOLD, 30)
f_sec = F(BOLD, 35)
f_day = F(BOLD, 26)
f_item = F(REG, 25)
f_code = F(REG, 23)
f_check = F(REG, 24)
f_foot = F(REG, 22)
f_cta = F(BOLD, 30)

# header
d.rounded_rectangle([40, 40, 1040, 300], radius=22, fill=INK)
d.text((80, 78), "TRAEWORK · 资料包", font=f_kick, fill="#b7b0a5")
d.text((80, 112), "「行程」资料包", font=f_pack, fill="#ffffff")
d.text((80, 200), "3 天模板 + 校对提示词 + 避坑清单", font=f_packsub, fill="#cfc8bd")
d.rounded_rectangle([80, 246, 300, 278], radius=16, fill=ACCENT)
d.text((190, 262), "回复「行程」领取", font=F(BOLD, 19), fill="#ffffff", anchor="mm")

def section_title(y, num, title):
    d.rounded_rectangle([60, y, 126, y+52], radius=10, fill=ACCENT)
    d.text((93, y+26), num, font=f_badge, fill="#ffffff", anchor="mm")
    d.text((146, y+26), title, font=f_sec, fill=DARKTXT, anchor="lm")

# 01 itinerary card
section_title(360, "01", "三天行程模板")
card_y = 440
d.rounded_rectangle([60, card_y, 1020, card_y+400], radius=18, fill="#ffffff")
days = [
    ("DAY 1", "15:00 抵达 · 观前街入住", "17:30 平江路慢走 · 19:00 晚饭"),
    ("DAY 2", "09:00 拙政园 · 13:30 苏博", "17:00 山塘街 · 白天只排两个主景点"),
    ("DAY 3", "09:00 留园 · 12:00 午饭", "15:00 返程 · 预留 1 小时到站"),
]
yy = card_y + 34
for i, (day, l1, l2) in enumerate(days):
    if i > 0:
        d.line([(95, yy-14), (985, yy-14)], fill="#eee8dd", width=2)
    d.text((95, yy+14), day, font=f_day, fill=ACCENT, anchor="lm")
    d.text((215, yy+14), l1, font=f_item, fill="#33383d", anchor="lm")
    d.text((215, yy+56), l2, font=f_item, fill="#6b655c", anchor="lm")
    yy += 124

# 02 prompt
section_title(900, "02", "校对提示词（可直接复制）")
code_y = 980
code_h = 480
d.rounded_rectangle([60, code_y, 1020, code_y+code_h], radius=18, fill=INK)
prompt = ("你是一个行程校对员，不是导游。\n"
          "下面是我排好的苏州三天行程，请只做三件事：\n"
          "1. 检查每个地点是否真实存在，给出地址和营业时间；\n"
          "2. 计算相邻两站之间的通勤时间，打车和步行分别给；\n"
          "3. 标出任何“时间不够”或“可能闭馆”的地方，用【风险】开头。\n"
          "不要新增景点，不要重排顺序，不要写抒情文案。\n"
          "行程如下：\n"
          "【粘贴你的行程】")
lines = wrap(d, prompt, f_code, 870)
ly = code_y + 42
for ln in lines:
    d.text((95, ly), ln, font=f_code, fill="#e9e4da")
    ly += 42

# 03 checklist
section_title(1570, "03", "三个坑，出发前逐条打勾")
checks = [
    "每个地点都在地图里搜到，搜不到就删",
    "每天最多两个主景点，留出吃饭和休息",
    "门票、预约、闭馆时间去官方渠道核",
]
cy = 1650
for i, t in enumerate(checks):
    d.rounded_rectangle([60, cy, 1020, cy+150], radius=16, fill="#ffffff")
    d.rectangle([95, cy+48, 147, cy+100], outline=ACCENT, width=3)
    d.text((175, cy+75), t, font=f_check, fill="#33383d", anchor="lm")
    d.text((980, cy+75), str(i+1), font=F(BOLD, 30), fill="#d8d0c4", anchor="rm")
    cy += 172

# footer
d.line([(120, 2230), (960, 2230)], fill="#d8d0c4", width=2)
d.text((W/2, 2282), "TraeWork · 一个人用 AI 干活的实测记录", font=f_foot, fill="#6b655c", anchor="mm")
d.text((W/2, 2340), "公众号后台回复「行程」领取", font=f_cta, fill=ACCENT, anchor="mm")
img.save("/workspace/traework-20261202-travel-ai/assets/pack.png")

print("done")
