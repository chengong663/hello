# -*- coding: utf-8 -*-
"""生成封面、7 件事对比图、资料包长图"""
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


# 事 / AI 总耗时 / 自己做 / 结论
ROWS = [
    ("写周报正文", "70 分", "35 分", "交对", GREEN),
    ("写委婉拒绝的邮件", "25 分", "8 分", "交对", GREEN),
    ("判断指标要不要处理", "20 分", "10 分（医生）", "交对", GREEN),
    ("改自我介绍", "50 分", "25 分", "交早", ACCENT),
    ("会议纪要定稿", "45 分", "40 分", "交早", ACCENT),
    ("给长辈解释一件事", "18 分", "30 分", "分工", GREY),
    ("整理一年照片", "240 分（仅归类）", "90 分（挑片）", "分工", GREY),
]


# ---------------- 封面 ----------------
def cover():
    W, H = 1080, 460
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, 10], fill=ACCENT)
    d.rectangle([0, H - 10, W, H], fill=INK)

    d.text((72, 62), "一个人用 AI 干活 · 实测第 26 篇", font=f(24), fill=MUTED)

    y = 118
    for line in ["7 件活交回人工，重新测一遍", "只有 3 件交对了"]:
        d.text((72, y), line, font=f(50, True), fill=INK)
        y += 80

    d.rectangle([72, 320, 302, 326], fill=ACCENT)
    d.text((72, 350), "3 件交对 · 2 件交早 · 2 件是分工", font=f(25), fill=TEXT)

    d.ellipse([884, 66, 1022, 204], outline=ACCENT, width=4)
    t1, f1 = "3/7", f(42, True)
    d.text((953 - d.textlength(t1, font=f1) / 2, 96), t1, font=f1, fill=ACCENT)
    t2, f2 = "交对", f(20)
    d.text((953 - d.textlength(t2, font=f2) / 2, 152), t2, font=f2, fill=ACCENT)

    img.save(os.path.join(OUT, "cover.png"))


# ---------------- 对比图 ----------------
def compare():
    W = 1080
    top = 236
    row_h = 84
    H = top + row_h * len(ROWS) + 146
    img = Image.new("RGB", (W, H), CARD)
    d = ImageDraw.Draw(img)

    d.rectangle([0, 0, W, 8], fill=ACCENT)
    d.text((60, 46), "7 件事：AI 一遍，自己一遍", font=f(38, True), fill=INK)
    d.text((60, 104), "耗时含写提示词和改稿 · 同一件事，同一周内各做一次", font=f(21), fill=MUTED)

    x0 = 60
    d.text((x0 + 6, 182), "做的事", font=f(23, True), fill=TEXT)
    d.text((x0 + 520, 182), "AI 总耗时", font=f(23, True), fill=TEXT)
    d.text((x0 + 710, 182), "自己做", font=f(23, True), fill=TEXT)
    d.text((x0 + 900, 182), "结论", font=f(23, True), fill=TEXT)
    d.rectangle([x0, 222, W - 60, 224], fill=LINE)

    y = top
    for i, (name, ai, me, res, color) in enumerate(ROWS):
        if i % 2 == 1:
            d.rectangle([x0, y - 12, W - 60, y + row_h - 14], fill=(251, 248, 242))
        d.rectangle([x0, y - 12, x0 + 6, y + row_h - 14], fill=color)
        d.text((x0 + 18, y + 4), name, font=f(22), fill=TEXT)
        d.text((x0 + 520, y + 4), ai, font=f(21), fill=MUTED)
        d.text((x0 + 710, y + 4), me, font=f(21), fill=TEXT)
        d.text((x0 + 900, y + 2), res, font=f(23, True), fill=color)
        d.rectangle([x0, y + row_h - 14, W - 60, y + row_h - 13], fill=(238, 232, 221))
        y += row_h

    y += 14
    d.text((x0 + 6, y), "有我的判断和语气的活，AI 先动手就一定更慢。", font=f(23, True), fill=TEXT)

    img.save(os.path.join(OUT, "compare.png"))


# ---------------- 资料包长图 ----------------
PROMPT = [
    "我要做的活是：{一句话描述}。",
    "",
    "先不要动手。请先判断这件事该由谁做，给出结论：",
    "AI 整件做 / 人整件做 / 分工（写明谁做哪一半）。",
    "",
    "判断依据只允许用这四条：",
    "1. 成品里有没有「我自己的判断或语气」？",
    "   有就越偏人做；",
    "2. 出错我能不能一眼看出来？不能就越偏人做；",
    "3. 有没有大量搬运、格式转换、归类？",
    "   有就越偏 AI 做；",
    "4. 有没有现成的权威答案来源（医生、客服、",
    "   原文）？有就直接去问，别问我。",
    "",
    "最后写出：如果分工，第一步由谁做，",
    "验收标准是什么。",
]


def pack():
    W = 1080
    H = 2400
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    d.rectangle([0, 0, W, 12], fill=ACCENT)
    d.text((70, 74), "公众号「TraeWork」· 回复「分工」领取", font=f(22), fill=MUTED)
    d.text((70, 124), "四问判定表", font=f(50, True), fill=INK)
    d.text((70, 194), "+ 分工提示词", font=f(50, True), fill=ACCENT)
    draw_par(d, (70, 292), "先判断该不该交，再动手。", f(25), TEXT, W - 140, 40)

    def head(y, txt):
        d.rectangle([70, y, 76, y + 36], fill=ACCENT)
        d.text((92, y), txt, font=f(33, True), fill=INK)
        return y + 64

    # 一、四条依据
    y = head(400, "一、四条依据（只认这四条）")
    d.rectangle([70, y, W - 70, y + 50], fill=(232, 225, 213))
    d.text((96, y + 12), "看什么", font=f(21, True), fill=INK)
    d.text((520, y + 12), "偏向谁", font=f(21, True), fill=INK)
    y += 50
    items = [
        ("有我的判断或语气", "偏人做"),
        ("出错我看不出来", "偏人做"),
        ("大量搬运、格式转换、归类", "偏 AI 做"),
        ("有权威答案来源", "去问，别问 AI"),
    ]
    for i, (a, b) in enumerate(items):
        if i % 2 == 0:
            d.rectangle([70, y, W - 70, y + 50], fill=(251, 248, 242))
        d.text((96, y + 13), a, font=f(21), fill=TEXT)
        d.text((520, y + 13), b, font=f(21, True), fill=MUTED)
        y += 50

    # 二、三分法
    y = head(y + 40, "二、结果只有三种")
    for a, b, c in [
        ("整件交出", "搬运、归类、格式转换类", GREEN),
        ("只交一半", "它起草我改语气 / 它归堆我挑片", GREY),
        ("整件自己做", "有我的判断和语气、出错看不出来", ACCENT),
    ]:
        d.text((92, y), a, font=f(23, True), fill=c)
        d.text((300, y + 2), b, font=f(21), fill=(96, 92, 86))
        y += 50

    # 三、提示词
    y = head(y + 36, "三、提示词（照抄可用）")
    h = len(PROMPT) * 38 + 48
    d.rounded_rectangle([70, y, W - 70, y + h], radius=10, fill=INK)
    ty = y + 24
    for line in PROMPT:
        d.text((98, ty), line, font=f(20), fill=(233, 228, 218))
        ty += 38

    # 四、验收
    y = head(y + h + 46, "四、分工必须带验收")
    for t in [
        "1. 写清第一步由谁做，别停在「一起做」。",
        "2. 写清验收人是谁：我一眼看，还是得找人核。",
        "3. 顺序错了最费时间：需要你语气的活，先自己写。",
    ]:
        d.text((92, y), t, font=f(22), fill=TEXT)
        y += 48

    d.rectangle([0, H - 190, W, H], fill=INK)
    d.text((70, H - 150), "TraeWork", font=f(34, True), fill=(246, 242, 234))
    d.text((70, H - 96), "一个人用 AI 干活的实测记录", font=f(23), fill=(178, 172, 162))
    d.text((70, H - 58), "回复「分工」领取 · 先判断，再动手", font=f(21), fill=(150, 145, 136))

    img.save(os.path.join(OUT, "pack.png"))


cover()
compare()
pack()
print("ok", os.listdir(OUT))
