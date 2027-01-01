# -*- coding: utf-8 -*-
"""生成封面、9 列砍到 6 列对比图、资料包长图"""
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


# 列名 / 是否保留 / 原因
ROWS = [
    ("日期", "留", "一行就是一次，够用", GREEN),
    ("时间", "删", "和日期重复", ACCENT),
    ("场景", "留", "事后才知道在哪儿发生", GREEN),
    ("原本想用 AI 干什么", "留", "关键列，不记就全忘", GREEN),
    ("替代动作", "留", "这才是实验的对象", GREEN),
    ("花了多久", "留", "对照时要用", GREEN),
    ("心情评分", "删", "每次都要停下来想", ACCENT),
    ("AI 省了多少时间", "删", "没用 AI，根本没这个数", ACCENT),
    ("值不值得", "删", "只能事后回答，写不进日报", ACCENT),
]


# ---------------- 封面 ----------------
def cover():
    W, H = 1080, 460
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, 10], fill=ACCENT)
    d.rectangle([0, H - 10, W, H], fill=INK)

    d.text((72, 62), "一个人用 AI 干活 · 实测第 30 篇", font=f(24), fill=MUTED)

    y = 118
    for line in ["用 1 小时设计一个 7 天实验", "3 张表就够"]:
        d.text((72, y), line, font=f(48, True), fill=INK)
        y += 78

    d.rectangle([72, 320, 302, 326], fill=ACCENT)
    d.text((72, 352), "记录 6 列 · 判定 3 档 · 对照 2 件", font=f(26), fill=TEXT)

    d.ellipse([884, 66, 1022, 204], outline=ACCENT, width=4)
    t1, f1 = "9→6", f(38, True)
    d.text((953 - d.textlength(t1, font=f1) / 2, 98), t1, font=f1, fill=ACCENT)
    t2, f2 = "砍到能填", f(18)
    d.text((953 - d.textlength(t2, font=f2) / 2, 154), t2, font=f2, fill=ACCENT)

    img.save(os.path.join(OUT, "cover.png"))


# ---------------- 对比图 ----------------
def compare():
    W = 1080
    top = 250
    row_h = 76
    H = top + row_h * len(ROWS) + 150
    img = Image.new("RGB", (W, H), CARD)
    d = ImageDraw.Draw(img)

    d.rectangle([0, 0, W, 8], fill=ACCENT)
    d.text((60, 46), "第一版 9 列，第二版 6 列", font=f(38, True), fill=INK)
    d.text((60, 104), "每多一列，就多一次「我得停下来想想」", font=f(21), fill=MUTED)

    x0 = 60
    for x, t in [(x0 + 6, "列"), (x0 + 380, "去留"), (x0 + 500, "为什么")]:
        d.text((x, 186), t, font=f(23, True), fill=TEXT)
    d.rectangle([x0, 226, W - 60, 228], fill=LINE)

    y = top
    for i, (name, keep, why, color) in enumerate(ROWS):
        if i % 2 == 1:
            d.rectangle([x0, y - 12, W - 60, y + row_h - 14], fill=(251, 248, 242))
        d.rectangle([x0, y - 12, x0 + 6, y + row_h - 14], fill=color)
        d.text((x0 + 18, y + 2), name, font=f(22), fill=TEXT if keep == "留" else MUTED)
        d.text((x0 + 380, y), keep, font=f(24, True), fill=color)
        d.text((x0 + 500, y + 2), why, font=f(21), fill=(96, 92, 86))
        d.rectangle([x0, y + row_h - 14, W - 60, y + row_h - 13], fill=(238, 232, 221))
        y += row_h

    y += 16
    d.text((x0 + 6, y), "能连填七天的表，才是能用的表。", font=f(23, True), fill=TEXT)

    img.save(os.path.join(OUT, "compare.png"))


# ---------------- 资料包长图 ----------------
COLS = ["日期", "场景", "原本想用 AI 干什么", "替代动作", "花了多久", "结果"]
LEVELS = [
    ("卡住", "没 AI 干不成，或质量掉一档", ACCENT),
    ("绕过去", "换个办法能完成，耗时变长", GREEN),
    ("没影响", "本来就不该用它", GREY),
]
PROMPT = [
    "我在做一个 7 天实验：不用手机上的 AI 工具。",
    "下面是今天的零碎记录：{随手记的几句话}。",
    "",
    "请整理成表格，列固定为这 6 列：日期 / 场景 /",
    "原本想用 AI 干什么 / 替代动作 / 花了多久 / 结果。",
    "",
    "结果只能填「卡住」「绕过去」「没影响」三档之一，",
    "不许用其他形容词；如果我的记录里看不出是哪一档，",
    "就写「待补」，不要替我猜。",
    "",
    "最后用一句话说明：今天有没有哪件事，是我原本",
    "以为必须用 AI、实际不用也行。",
]


def pack():
    W = 1080
    H = 2180
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    d.rectangle([0, 0, W, 12], fill=ACCENT)
    d.text((70, 74), "公众号「TraeWork」· 回复「实验」领取", font=f(22), fill=MUTED)
    d.text((70, 124), "实验设计三张表", font=f(50, True), fill=INK)
    d.text((70, 194), "+ 每晚记录提示词", font=f(50, True), fill=ACCENT)
    draw_par(d, (70, 292), "先设计，再开始；能填七天，才算能用。", f(25), TEXT, W - 140, 40)

    def head(y, txt):
        d.rectangle([70, y, 76, y + 36], fill=ACCENT)
        d.text((92, y), txt, font=f(33, True), fill=INK)
        return y + 64

    # 一、6 列
    y = head(400, "一、记录表只留 6 列")
    d.rectangle([70, y, W - 70, y + 50], fill=(232, 225, 213))
    d.text((96, y + 12), "列名", font=f(21, True), fill=INK)
    d.text((560, y + 12), "填什么", font=f(21, True), fill=INK)
    y += 50
    hint = [
        ("01 日期", "1/1 …"),
        ("02 场景", "在哪儿、干什么的时候"),
        ("03 原本想用 AI 干什么", "那句话照实写，别美化"),
        ("04 替代动作", "手写 / 查原文 / 问人 / 放弃"),
        ("05 花了多久", "分钟，估的也写"),
        ("06 结果", "卡住 / 绕过去 / 没影响 / 破功"),
    ]
    for i, (a, b) in enumerate(hint):
        if i % 2 == 0:
            d.rectangle([70, y, W - 70, y + 50], fill=(251, 248, 242))
        d.text((96, y + 13), a, font=f(21), fill=TEXT)
        d.text((560, y + 13), b, font=f(21), fill=(96, 92, 86))
        y += 50

    # 二、三档
    y = head(y + 40, "二、判定只有三档")
    for a, b, c in LEVELS:
        d.text((92, y), a, font=f(23, True), fill=c)
        d.text((260, y + 2), b, font=f(21), fill=(96, 92, 86))
        y += 50

    # 三、对照
    y = head(y + 34, "三、留两件对照")
    for t in [
        "1. 选两件你每天都做、都有明确产出的事。",
        "2. 一次用 AI、一次不用，记两次耗时。",
        "3. 两次至少隔一天，避免熟练度干扰。",
    ]:
        d.text((92, y), t, font=f(22), fill=TEXT)
        y += 48

    # 四、提示词
    y = head(y + 30, "四、提示词（照抄可用）")
    h = len(PROMPT) * 38 + 48
    d.rounded_rectangle([70, y, W - 70, y + h], radius=10, fill=INK)
    ty = y + 24
    for line in PROMPT:
        d.text((98, ty), line, font=f(20), fill=(233, 228, 218))
        ty += 38

    d.rectangle([0, H - 190, W, H], fill=INK)
    d.text((70, H - 150), "TraeWork", font=f(34, True), fill=(246, 242, 234))
    d.text((70, H - 96), "一个人用 AI 干活的实测记录", font=f(23), fill=(178, 172, 162))
    d.text((70, H - 58), "回复「实验」领取 · 先设计，再开始", font=f(21), fill=(150, 145, 136))

    img.save(os.path.join(OUT, "pack.png"))


cover()
compare()
pack()
print("ok", os.listdir(OUT))
