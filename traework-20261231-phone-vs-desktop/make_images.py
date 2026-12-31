# -*- coding: utf-8 -*-
"""生成封面、手机 vs 电脑对比图、资料包长图"""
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


# 任务 / 手机 / 电脑 / 谁赢
ROWS = [
    ("读 12 页 PDF 找 3 个数", "14 分", "4 分", "电脑", GREEN),
    ("改一段 600 字文案", "14 分", "5 分", "电脑", GREEN),
    ("20 行表格理成对比", "6 分（没做完）", "3 分", "电脑", GREEN),
    ("拍手写便签转文字", "3 分", "8 分", "手机", ACCENT),
    ("口述一段初稿", "4 分", "9 分", "手机", ACCENT),
]


# ---------------- 封面 ----------------
def cover():
    W, H = 1080, 460
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, 10], fill=ACCENT)
    d.rectangle([0, H - 10, W, H], fill=INK)

    d.text((72, 62), "一个人用 AI 干活 · 实测第 29 篇", font=f(24), fill=MUTED)

    y = 118
    for line in ["同一批活，手机 41 分钟", "电脑 29 分钟"]:
        d.text((72, y), line, font=f(50, True), fill=INK)
        y += 80

    d.rectangle([72, 320, 302, 326], fill=ACCENT)
    d.text((72, 355), "采集在手机，加工在电脑", font=f(26), fill=TEXT)

    d.ellipse([884, 66, 1022, 204], outline=ACCENT, width=4)
    t1, f1 = "5 件", f(38, True)
    d.text((953 - d.textlength(t1, font=f1) / 2, 100), t1, font=f1, fill=ACCENT)
    t2, f2 = "各做一遍", f(19)
    d.text((953 - d.textlength(t2, font=f2) / 2, 154), t2, font=f2, fill=ACCENT)

    img.save(os.path.join(OUT, "cover.png"))


# ---------------- 对比图 ----------------
def compare():
    W = 1080
    top = 250
    row_h = 84
    H = top + row_h * len(ROWS) + 150
    img = Image.new("RGB", (W, H), CARD)
    d = ImageDraw.Draw(img)

    d.rectangle([0, 0, W, 8], fill=ACCENT)
    d.text((60, 46), "5 件事：手机一遍，电脑一遍", font=f(38, True), fill=INK)
    d.text((60, 104), "同一个账号、同一个模型版本 · 计时含找文件和复制粘贴", font=f(20), fill=MUTED)

    x0 = 60
    for x, t in [(x0 + 6, "做的事"), (x0 + 470, "手机"), (x0 + 650, "电脑"), (x0 + 820, "谁赢")]:
        d.text((x, 186), t, font=f(23, True), fill=TEXT)
    d.rectangle([x0, 226, W - 60, 228], fill=LINE)

    y = top
    for i, (name, ph, pc, win, color) in enumerate(ROWS):
        if i % 2 == 1:
            d.rectangle([x0, y - 12, W - 60, y + row_h - 14], fill=(251, 248, 242))
        d.rectangle([x0, y - 12, x0 + 6, y + row_h - 14], fill=color)
        d.text((x0 + 18, y + 4), name, font=f(22), fill=TEXT)
        d.text((x0 + 470, y + 4), ph, font=f(22), fill=MUTED)
        d.text((x0 + 650, y + 4), pc, font=f(22), fill=TEXT)
        d.text((x0 + 820, y + 2), win, font=f(23, True), fill=color)
        d.rectangle([x0, y + row_h - 14, W - 60, y + row_h - 13], fill=(238, 232, 221))
        y += row_h

    y += 14
    d.text((x0 + 6, y), "手机赢在「输入」，电脑赢在「能改」。", font=f(23, True), fill=TEXT)
    d.text((x0 + 6, y + 42), "合计 41 分钟 vs 29 分钟；手机那 41 分钟里有 6 分钟是白花的。", font=f(20), fill=MUTED)

    img.save(os.path.join(OUT, "compare.png"))


# ---------------- 资料包长图 ----------------
PROMPT = [
    "我要做的是：{一句话描述}。",
    "素材是：{PDF / 照片 / 表格 / 一段想法}。",
    "",
    "先不要动手。请把这件事拆成两段，并说明理由：",
    "1. 手机段：哪些部分适合在手机上做（拍照、",
    "   口述、抓住碎片时间时就能完成）；",
    "2. 电脑段：哪些部分必须在电脑上做（要对照",
    "   原文、要精确改字、要处理多行表格）。",
    "",
    "每段写清：输入是什么、输出是什么、做完怎么",
    "交给下一段（复制到哪里、存成什么）。",
    "",
    "如果整件事只适合一头做完，直接说，不要硬拆。",
]


def pack():
    W = 1080
    H = 2320
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    d.rectangle([0, 0, W, 12], fill=ACCENT)
    d.text((70, 74), "公众号「TraeWork」· 回复「切换」领取", font=f(22), fill=MUTED)
    d.text((70, 124), "两端分工表", font=f(50, True), fill=INK)
    d.text((70, 194), "+ 拆活提示词", font=f(50, True), fill=ACCENT)
    draw_par(d, (70, 292), "采集在手机，加工在电脑。", f(25), TEXT, W - 140, 40)

    def head(y, txt):
        d.rectangle([70, y, 76, y + 36], fill=ACCENT)
        d.text((92, y), txt, font=f(33, True), fill=INK)
        return y + 64

    # 一、分栏
    y = head(400, "一、什么活放哪头")
    d.rectangle([70, y, W - 70, y + 48], fill=(232, 225, 213))
    d.text((96, y + 11), "活", font=f(20, True), fill=INK)
    d.text((560, y + 11), "放哪头", font=f(20, True), fill=INK)
    y += 48
    items = [
        ("拍纸上的字、拍便签", "手机"),
        ("走路时口述初稿", "手机"),
        ("碎片 5 分钟内能收尾的", "手机"),
        ("要对照原文改数字", "电脑"),
        ("改长文、调语序", "电脑"),
        ("多行表格、批量整理", "电脑"),
        ("要跨应用复制排版的", "电脑"),
    ]
    for i, (a, b) in enumerate(items):
        if i % 2 == 0:
            d.rectangle([70, y, W - 70, y + 50], fill=(251, 248, 242))
        d.text((96, y + 13), a, font=f(21), fill=TEXT)
        d.text((560, y + 13), b, font=f(21, True), fill=ACCENT if b == "手机" else GREEN)
        y += 50

    # 二、提示词
    y = head(y + 40, "二、拆活提示词（照抄可用）")
    h = len(PROMPT) * 38 + 48
    d.rounded_rectangle([70, y, W - 70, y + h], radius=10, fill=INK)
    ty = y + 24
    for line in PROMPT:
        d.text((98, ty), line, font=f(20), fill=(233, 228, 218))
        ty += 38

    # 三、三条
    y = head(y + h + 46, "三、三条纪律")
    for t in [
        "1. 手机上别顺手整理，整理必然要重来。",
        "2. 切换一次损失约 3 分钟，尽量一头做完。",
        "3. 手机只存纯文本，排版留给电脑。",
    ]:
        d.text((92, y), t, font=f(22), fill=TEXT)
        y += 48

    d.rectangle([0, H - 190, W, H], fill=INK)
    d.text((70, H - 150), "TraeWork", font=f(34, True), fill=(246, 242, 234))
    d.text((70, H - 96), "一个人用 AI 干活的实测记录", font=f(23), fill=(178, 172, 162))
    d.text((70, H - 58), "回复「切换」领取 · 先分工，再动手", font=f(21), fill=(150, 145, 136))

    img.save(os.path.join(OUT, "pack.png"))


cover()
compare()
pack()
print("ok", os.listdir(OUT))
