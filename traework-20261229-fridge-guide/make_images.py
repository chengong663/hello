# -*- coding: utf-8 -*-
"""生成封面、冰箱型号对比图、资料包长图"""
import os
from PIL import Image, ImageDraw, ImageFont

BASE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(BASE, "assets")
os.makedirs(OUT, exist_ok=True)

BOLD = "/usr/share/fonts/opentype/noto-cjk-otf/NotoSansCJKsc-Bold.otf"
REG = "/usr/share/fonts/opentype/noto-cjk-otf/NotoSansCJKsc-Regular.otf"

PAPER = (246, 242, 234)
INK = (20, 24, 28)
ACCENT = (217, 72, 43)
TEXT = (43, 47, 51)
MUTED = (154, 147, 136)
LINE = (218, 210, 197)
CARD = (255, 253, 249)
GREEN = (70, 120, 90)
GREY = (120, 115, 108)


def f(size, bold=False):
    return ImageFont.truetype(BOLD if bold else REG, size)


def wrap(draw, text, font, maxw):
    lines, cur = [], ""
    for ch in text:
        if ch == "\n":
            lines.append(cur)
            cur = ""
            continue
        if draw.textlength(cur + ch, font=font) <= maxw:
            cur += ch
        else:
            lines.append(cur)
            cur = ch
    if cur:
        lines.append(cur)
    return lines


def draw_par(draw, xy, text, font, fill, maxw, lh):
    x, y = xy
    for line in wrap(draw, text, font, maxw):
        draw.text((x, y), line, font=font, fill=fill)
        y += lh
    return y


# 型号 / 宽 / 深 / 容积 / 噪音 / 结果
ROWS = [
    ("甲", "60.0", "66", "452", "39", "砍：宽超 0.4", ACCENT),
    ("乙", "59.5", "65", "405", "37", "买这台", GREEN),
    ("丙", "59.5", "70", "480", "41", "弃：通道剩 45", ACCENT),
    ("丁", "58.0", "63", "330", "36", "备选：最好搬", GREY),
    ("戊", "60.0", "68", "500", "42", "砍：深超", ACCENT),
]


# ---------------- 封面 ----------------
def cover():
    W, H = 1080, 460
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, 10], fill=ACCENT)
    d.rectangle([0, H - 10, W, H], fill=INK)

    d.text((72, 62), "一个人用 AI 干活 · 实测第 27 篇", font=f(24), fill=MUTED)

    y = 118
    for line in ["14 个冰箱型号", "2 小时砍到 3 个"]:
        d.text((72, y), line, font=f(50, True), fill=INK)
        y += 80

    d.rectangle([72, 320, 302, 326], fill=ACCENT)
    d.text((72, 350), "净宽 59.6 厘米 · 走廊 1.2 米 · 预算 4000", font=f(24), fill=TEXT)

    d.ellipse([884, 66, 1022, 204], outline=ACCENT, width=4)
    t1, f1 = "3/14", f(38, True)
    d.text((953 - d.textlength(t1, font=f1) / 2, 98), t1, font=f1, fill=ACCENT)
    t2, f2 = "留住", f(20)
    d.text((953 - d.textlength(t2, font=f2) / 2, 154), t2, font=f2, fill=ACCENT)

    img.save(os.path.join(OUT, "cover.png"))


# ---------------- 对比图 ----------------
def compare():
    W = 1080
    top = 252
    row_h = 82
    H = top + row_h * len(ROWS) + 156
    img = Image.new("RGB", (W, H), CARD)
    d = ImageDraw.Draw(img)

    d.rectangle([0, 0, W, 8], fill=ACCENT)
    d.text((60, 46), "14 个砍到 3 个：卡在哪几个数", font=f(36, True), fill=INK)
    d.text((60, 104), "我家硬约束：净宽 59.6 · 净高 185 · 拐角通道 1.2 米 · 预算 4000", font=f(20), fill=MUTED)
    d.text((60, 144), "宽 / 深 = 厘米　容积 = 升　噪音 = 分贝（厂商标称）", font=f(19), fill=(178, 172, 162))

    x0 = 60
    for x, t in [(x0 + 8, "型号"), (x0 + 120, "宽"), (x0 + 220, "深"), (x0 + 320, "容积"), (x0 + 430, "噪音"), (x0 + 560, "结果")]:
        d.text((x, 200), t, font=f(22, True), fill=TEXT)
    d.rectangle([x0, 238, W - 60, 240], fill=LINE)

    y = top
    for i, (name, w, dep, vol, noise, res, color) in enumerate(ROWS):
        if i % 2 == 1:
            d.rectangle([x0, y - 12, W - 60, y + row_h - 14], fill=(251, 248, 242))
        d.rectangle([x0, y - 12, x0 + 6, y + row_h - 14], fill=color)
        d.text((x0 + 16, y + 2), name, font=f(23, True), fill=TEXT)
        d.text((x0 + 120, y + 4), w, font=f(22), fill=TEXT)
        d.text((x0 + 220, y + 4), dep, font=f(22), fill=TEXT)
        d.text((x0 + 320, y + 4), vol, font=f(22), fill=TEXT)
        d.text((x0 + 430, y + 4), noise, font=f(22), fill=TEXT)
        d.text((x0 + 560, y + 2), res, font=f(22, True), fill=color)
        d.rectangle([x0, y + row_h - 14, W - 60, y + row_h - 13], fill=(238, 232, 221))
        y += row_h

    y += 16
    d.text((x0 + 6, y), "最后不是选参数最好的，是选唯一能顺进厨房的。", font=f(23, True), fill=TEXT)

    img.save(os.path.join(OUT, "compare.png"))


# ---------------- 资料包长图 ----------------
PROMPT = [
    "我家厨房的硬约束：预留位净宽 59.6 厘米、净高",
    "185 厘米、门洞宽 78 厘米、走廊拐角到厨房 1.2 米。",
    "需求：容积 400 升以上、噪音 40 分贝以内、",
    "预算 4000 元左右。",
    "",
    "下面是我抄来的 8 个型号参数表。请分三步：",
    "1. 逐个判断「装不进去」的，写明是宽度、深度",
    "   还是高度超了，超多少厘米；",
    "2. 通过的按容积、噪音、价格列成一张表，",
    "   标出每项是否满足我的要求；",
    "3. 对通过的每个型号，写一句「最可能让我后悔的",
    "   地方」，不要写优点。",
    "",
    "规则：参数只按我给的表，不许补充或推算你没看到",
    "的参数；不确定的地方写「需现场确认」。",
]


def pack():
    W = 1080
    H = 2300
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    d.rectangle([0, 0, W, 12], fill=ACCENT)
    d.text((70, 74), "公众号「TraeWork」· 回复「选购」领取", font=f(22), fill=MUTED)
    d.text((70, 124), "硬约束清单", font=f(50, True), fill=INK)
    d.text((70, 194), "+ 三步提示词", font=f(50, True), fill=ACCENT)
    draw_par(d, (70, 292), "先量尺寸，再贴清单，最后问后悔点。", f(25), TEXT, W - 140, 40)

    def head(y, txt):
        d.rectangle([70, y, 76, y + 36], fill=ACCENT)
        d.text((92, y), txt, font=f(33, True), fill=INK)
        return y + 64

    # 一、量什么
    y = head(400, "一、先量六个数（自己去量）")
    d.rectangle([70, y, W - 70, y + 50], fill=(232, 225, 213))
    d.text((96, y + 12), "量哪", font=f(21, True), fill=INK)
    d.text((420, y + 12), "怎么量", font=f(21, True), fill=INK)
    y += 50
    items = [
        ("预留位净宽", "扣掉门框和踢脚线，量净宽"),
        ("预留位净高", "到上方吊柜底面"),
        ("预留位净深", "留 3–5 厘米散热缝"),
        ("门洞宽 / 高", "冰箱是竖着进的"),
        ("走廊拐角", "拐角到位的直线距离"),
        ("电梯门净高", "低于机器高度就要走楼梯"),
    ]
    for i, (a, b) in enumerate(items):
        if i % 2 == 0:
            d.rectangle([70, y, W - 70, y + 50], fill=(251, 248, 242))
        d.text((96, y + 13), a, font=f(21), fill=TEXT)
        d.text((420, y + 13), b, font=f(21), fill=(96, 92, 86))
        y += 50

    # 二、三步
    y = head(y + 40, "二、三步问法")
    for a, b in [
        ("第 1 步", "谁装不进去：写清超了哪个数、超多少"),
        ("第 2 步", "谁满足要求：做成勾选表，不满足标出来"),
        ("第 3 步", "谁让我后悔：只写缺点，不许写优点"),
    ]:
        d.text((96, y), a, font=f(22, True), fill=ACCENT)
        d.text((240, y + 2), b, font=f(21), fill=TEXT)
        y += 50

    # 三、提示词
    y = head(y + 34, "三、提示词（照抄可用）")
    h = len(PROMPT) * 38 + 48
    d.rounded_rectangle([70, y, W - 70, y + h], radius=10, fill=INK)
    ty = y + 24
    for line in PROMPT:
        d.text((98, ty), line, font=f(20), fill=(233, 228, 218))
        ty += 38

    # 四、三条
    y = head(y + h + 46, "四、三条纪律")
    for t in [
        "1. 标称尺寸要现场复量，样机往往更宽。",
        "2. 噪音、能效是实验室值，去看评论区的实感。",
        "3. 价格必须自己在平台核，别拿它给的数砍价。",
    ]:
        d.text((92, y), t, font=f(22), fill=TEXT)
        y += 48

    d.rectangle([0, H - 190, W, H], fill=INK)
    d.text((70, H - 150), "TraeWork", font=f(34, True), fill=(246, 242, 234))
    d.text((70, H - 96), "一个人用 AI 干活的实测记录", font=f(23), fill=(178, 172, 162))
    d.text((70, H - 58), "回复「选购」领取 · 先量尺寸，再谈参数", font=f(21), fill=(150, 145, 136))

    img.save(os.path.join(OUT, "pack.png"))


cover()
compare()
pack()
print("ok", os.listdir(OUT))
