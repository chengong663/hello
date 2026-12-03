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
# folder motif
d.rounded_rectangle([(820, 70), (1010, 210)], radius=14, outline="#2a3037", width=2)
d.rounded_rectangle([(838, 52), (930, 88)], radius=8, fill="#2a3037")
d.line([(850, 120), (980, 120)], fill="#3a4148", width=3)
d.line([(850, 148), (950, 148)], fill="#3a4148", width=3)
d.line([(850, 176), (990, 176)], fill=ACCENT, width=4)

f_label = F(REG, 23)
f_num = F(BOLD, 102)
f_title = F(BOLD, 43)
f_sub = F(REG, 23)
f_foot = F(REG, 21)

d.text((70, 42), "TraeWork · 一个人用 AI 干活", font=f_label, fill=MUTED)

parts = [("3 年", "#ffffff"), (" → ", "#6f6a62"), ("2 小时", ACCENT)]
total = sum(tw(d, t, f_num) for t, _ in parts)
x = 70
for t, c in parts:
    d.text((x, 92), t, font=f_num, fill=c)
    x += tw(d, t, f_num)

d.text((70, 238), "把微信文件整理成能搜的文件夹", font=f_title, fill="#ffffff")
d.text((70, 306), "4,286 个文件 · 312 个文件夹 · 实测 2 小时 07 分", font=f_sub, fill="#b7b0a5")
d.text((70, 390), "附：7 个分类规则 · 可直接复制的提示词 · 3 个坑", font=f_foot, fill="#8f8a80")
img.save("/workspace/traework-20261203-wechat-files/assets/cover.png")

# ---------------- comparison ----------------
W, H = 1080, 1150
img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

f_kicker = F(BOLD, 21)
f_h1 = F(BOLD, 46)
f_sub = F(REG, 24)
f_th = F(BOLD, 24)
f_metric = F(BOLD, 27)
f_before = F(REG, 30)
f_after = F(BOLD, 38)
f_note = F(REG, 21)

d.text((65, 52), "TRAEWORK · 实测记录", font=f_kicker, fill="#b0613f")
d.text((65, 86), "整理前 vs 整理后", font=f_h1, fill=DARKTXT)
d.text((65, 158), "3 年微信文件 · 4,286 个 · 6.8 GB", font=f_sub, fill="#6b655c")

x0, x1, x2, x3 = 65, 455, 745, 1015
head_y = 218
rowh = 168
d.rounded_rectangle([x0, head_y, x3, head_y+78], radius=12, fill=DARKTXT)
for xx, label in [(x0, "指标"), (x1, "整理前"), (x2, "整理后")]:
    d.text((xx+24, head_y+39), label, font=f_th, fill="#ffffff", anchor="lm")

rows = [
    ("找同一份合同", "4 分 20 秒", "18 秒"),
    ("文件名可搜率", "12%", "100%"),
    ("文件夹数量", "312 个", "7 个"),
    ("重复文件", "散落各处", "清出 437 个"),
]
y = head_y + 78
for i, (metric, before, after) in enumerate(rows):
    bg = "#ffffff" if i % 2 == 0 else "#eee8dd"
    d.rectangle([x0, y, x3, y+rowh], fill=bg)
    cy = y + rowh/2
    d.text((x0+24, cy), metric, font=f_metric, fill=DARKTXT, anchor="lm")
    d.text((x1+24, cy), before, font=f_before, fill="#8a8378", anchor="lm")
    d.text((x2+24, cy), after, font=f_after, fill=ACCENT, anchor="lm")
    y += rowh

d.line([(65, y+18), (1015, y+18)], fill="#d8d0c4", width=2)
d.text((65, y+36), "总耗时 2 小时 07 分，其中 40 分钟用于人工复核「待确认」文件", font=f_note, fill="#6b655c")
img.save("/workspace/traework-20261203-wechat-files/assets/compare.png")

# ---------------- resource pack ----------------
W, H = 1080, 2500
img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

f_kick = F(BOLD, 20)
f_pack = F(BOLD, 55)
f_packsub = F(REG, 25)
f_badge = F(BOLD, 30)
f_sec = F(BOLD, 35)
f_cat = F(BOLD, 25)
f_item = F(REG, 23)
f_code = F(REG, 22)
f_check = F(REG, 24)
f_foot = F(REG, 22)
f_cta = F(BOLD, 30)

d.rounded_rectangle([40, 40, 1040, 300], radius=22, fill=INK)
d.text((80, 78), "TRAEWORK · 资料包", font=f_kick, fill="#b7b0a5")
d.text((80, 112), "「文件」资料包", font=f_pack, fill="#ffffff")
d.text((80, 200), "7 个分类规则 + 提示词 + 三个坑清单", font=f_packsub, fill="#cfc8bd")
d.rounded_rectangle([80, 246, 300, 278], radius=16, fill=ACCENT)
d.text((190, 262), "回复「文件」领取", font=F(BOLD, 19), fill="#ffffff", anchor="mm")

def section_title(y, num, title):
    d.rounded_rectangle([60, y, 126, y+52], radius=10, fill=ACCENT)
    d.text((93, y+26), num, font=f_badge, fill="#ffffff", anchor="mm")
    d.text((146, y+26), title, font=f_sec, fill=DARKTXT, anchor="lm")

# 01 categories
section_title(350, "01", "七个分类，照着分就行")
cats = [
    ("合同", "租房 / 买卖 / 劳务 / 合作协议"),
    ("发票", "物业 / 差旅 / 采购 / 报销凭证"),
    ("证件", "身份证 / 学历 / 资质 / 证书扫描"),
    ("工作文档", "方案 / 报表 / 汇报 / 会议材料"),
    ("学习资料", "课程 / 笔记 / 电子书 / 论文"),
    ("生活资料", "账单 / 说明书 / 行程 / 保单"),
    ("待确认", "扫描件 / 新建文档 / 无法判断"),
]
cy = 425
for i, (name, desc) in enumerate(cats):
    bg = "#ffffff" if i % 2 == 0 else "#efe9de"
    d.rounded_rectangle([60, cy, 1020, cy+78], radius=12, fill=bg)
    d.text((90, cy+39), name, font=f_cat, fill=ACCENT if name != "待确认" else "#8a8378", anchor="lm")
    d.text((255, cy+39), desc, font=f_item, fill="#4a4f55", anchor="lm")
    cy += 84

# 02 prompt
section_title(1035, "02", "提示词（可直接复制）")
code_y = 1115
code_h = 560
d.rounded_rectangle([60, code_y, 1020, code_y+code_h], radius=18, fill=INK)
prompt = ("你是一个文件整理助手。下面是我从微信文件夹导出的清单\n"
          "（CSV：原路径,文件名,扩展名,大小KB,修改时间）。\n"
          "请只做分类和改名建议，不要编造文件内容。\n"
          "规则：\n"
          "1. 分类只能选：合同/发票/证件/工作文档/学习资料/生活资料/待确认；\n"
          "2. 新文件名格式：日期_主题_类型，例：20240312_租房合同_合同.pdf；\n"
          "3. 日期从文件名或修改时间里选更可靠的一个，无法确定就留空；\n"
          "4. 判断不了就归入「待确认」，不要猜；\n"
          "5. 输出 JSON 数组，每条含：原路径、新文件名、分类、置信度、理由。\n"
          "只输出 JSON，不要解释。")
lines = wrap(d, prompt, f_code, 880)
ly = code_y + 40
for ln in lines:
    d.text((92, ly), ln, font=f_code, fill="#e9e4da")
    ly += 42

# 03 pitfalls
section_title(1745, "03", "三个坑，动手前逐条打勾")
checks = [
    "微信图片是 .dat，先跳过，只整理文档",
    "置信度「低」的文件，一律人工复核",
    "只复制不移动，确认无误再删原目录",
]
cy = 1825
for i, t in enumerate(checks):
    d.rounded_rectangle([60, cy, 1020, cy+150], radius=16, fill="#ffffff")
    d.rectangle([95, cy+48, 147, cy+100], outline=ACCENT, width=3)
    d.text((175, cy+75), t, font=f_check, fill="#33383d", anchor="lm")
    d.text((980, cy+75), str(i+1), font=F(BOLD, 30), fill="#d8d0c4", anchor="rm")
    cy += 172

d.line([(120, 2350), (960, 2350)], fill="#d8d0c4", width=2)
d.text((W/2, 2395), "TraeWork · 一个人用 AI 干活的实测记录", font=f_foot, fill="#6b655c", anchor="mm")
d.text((W/2, 2450), "公众号后台回复「文件」领取", font=f_cta, fill=ACCENT, anchor="mm")
img.save("/workspace/traework-20261203-wechat-files/assets/pack.png")

print("done")
