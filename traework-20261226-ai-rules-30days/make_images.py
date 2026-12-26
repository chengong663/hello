# -*- coding: utf-8 -*-
"""生成封面、8 条规矩存活图、资料包长图"""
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


ROWS = [
    ("发出去的东西，AI 只出初稿", "28 天", "守住", GREEN),
    ("数字从原文复制，不手打", "26 天", "守住", GREEN),
    ("判断类问题不问 AI", "24 天", "守住", GREEN),
    ("每天先用 AI 列待办", "21 天", "变形", GREY),
    ("每周让 AI 汇总进展", "18 天", "变形", GREY),
    ("少用 AI、多自己写", "—", "阵亡", ACCENT),
    ("用 AI 前先想清楚要什么", "9 天", "阵亡", ACCENT),
    ("每月换一个工具试试", "6 天", "阵亡", ACCENT),
]


# ---------------- 封面 ----------------
def cover():
    W, H = 1080, 460
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, 10], fill=ACCENT)
    d.rectangle([0, H - 10, W, H], fill=INK)

    d.text((72, 62), "一个人用 AI 干活 · 实测第 25 篇", font=f(24), fill=MUTED)

    y = 118
    for line in ["定了 8 条 AI 规矩", "30 天后只剩 3 条"]:
        d.text((72, y), line, font=f(50, True), fill=INK)
        y += 80

    d.rectangle([72, 320, 302, 326], fill=ACCENT)
    d.text((72, 350), "3 条守住 · 2 条变形 · 3 条阵亡", font=f(26), fill=TEXT)

    d.ellipse([884, 66, 1022, 204], outline=ACCENT, width=4)
    t1, f1 = "3/8", f(42, True)
    d.text((953 - d.textlength(t1, font=f1) / 2, 96), t1, font=f1, fill=ACCENT)
    t2, f2 = "守住", f(20)
    d.text((953 - d.textlength(t2, font=f2) / 2, 152), t2, font=f2, fill=ACCENT)

    img.save(os.path.join(OUT, "cover.png"))


# ---------------- 存活图 ----------------
def compare():
    W = 1080
    top = 240
    row_h = 82
    H = top + row_h * len(ROWS) + 150
    img = Image.new("RGB", (W, H), CARD)
    d = ImageDraw.Draw(img)

    d.rectangle([0, 0, W, 8], fill=ACCENT)
    d.text((60, 46), "8 条规矩，30 天后", font=f(38, True), fill=INK)
    d.text((60, 104), "贴在显示器下沿，每天打勾 · 「变形」= 还在用，但已不是原来的意思", font=f(20), fill=MUTED)

    x0 = 60
    d.text((x0 + 6, 186), "规矩", font=f(23, True), fill=TEXT)
    d.text((x0 + 600, 186), "打勾", font=f(23, True), fill=TEXT)
    d.text((x0 + 760, 186), "结果", font=f(23, True), fill=TEXT)
    d.rectangle([x0, 226, W - 60, 228], fill=LINE)

    y = top
    for i, (name, days, res, color) in enumerate(ROWS):
        if i % 2 == 1:
            d.rectangle([x0, y - 12, W - 60, y + row_h - 14], fill=(251, 248, 242))
        d.rectangle([x0, y - 12, x0 + 6, y + row_h - 14], fill=color)
        d.text((x0 + 18, y + 4), name, font=f(22), fill=TEXT)
        d.text((x0 + 606, y + 4), days, font=f(22), fill=MUTED)
        d.text((x0 + 760, y + 2), res, font=f(24, True), fill=color)
        d.rectangle([x0, y + row_h - 14, W - 60, y + row_h - 13], fill=(238, 232, 221))
        y += row_h

    y += 14
    d.text((x0 + 6, y), "活下来的三条都有：触发时刻 + 具体动作 + 一眼能验收。", font=f(23, True), fill=TEXT)

    img.save(os.path.join(OUT, "compare.png"))


# ---------------- 资料包长图 ----------------
PROMPT = [
    "下面是我给自己定的 AI 使用规矩，一共 8 条。",
    "",
    "请逐条检查三件事，缺一项就标「不合格」：",
    "① 触发时刻：在什么具体时刻、什么动作之前",
    "   会想起这条？",
    "② 具体动作：是「改一句」「复制不手打」这种",
    "   可直接执行的动作，还是「少用」「谨慎」",
    "   这种形容？",
    "③ 可验收：怎么判断今天守没守住？",
    "",
    "然后给出修改版：每条控制在 20 字内，必须含",
    "①②③。最后从改好的里面挑 3 条，说明为什么",
    "是这 3 条、其余为什么可以删。",
    "",
    "不要加新规矩，只做筛选和改写。",
]

TEMPLATES = [
    ("发出去之前", "AI 只出初稿，我至少改一句。"),
    ("写进表格之前", "数字从原文复制，不手打。"),
    ("想问「行不行」时", "判断类问题不问 AI，问人或查原文。"),
]


def pack():
    W = 1080
    H = 2360
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    d.rectangle([0, 0, W, 12], fill=ACCENT)
    d.text((70, 74), "公众号「TraeWork」· 回复「规矩」领取", font=f(22), fill=MUTED)
    d.text((70, 124), "3 条规矩模板", font=f(50, True), fill=INK)
    d.text((70, 194), "+ 自检表", font=f(50, True), fill=ACCENT)
    draw_par(d, (70, 292), "规矩不是决心，得有三个零件。", f(25), TEXT, W - 140, 40)

    def head(y, txt):
        d.rectangle([70, y, 76, y + 36], fill=ACCENT)
        d.text((92, y), txt, font=f(33, True), fill=INK)
        return y + 64

    # 一、三个零件
    y = head(400, "一、三个零件，缺一不可")
    parts = [
        ("触发时刻", "在哪个具体动作之前会想起它"),
        ("具体动作", "改一句 / 复制不手打 —— 能直接做"),
        ("可验收", "一眼能看出今天守没守住"),
    ]
    for i, (a, b) in enumerate(parts):
        d.rounded_rectangle([70, y, 260, y + 56], radius=6, fill=(232, 225, 213))
        d.text((96, y + 14), a, font=f(23, True), fill=INK)
        d.text((286, y + 16), b, font=f(21), fill=TEXT)
        y += 70

    # 二、三条模板
    y = head(y + 16, "二、照着抄的三条")
    for a, b in TEMPLATES:
        d.rectangle([70, y, W - 70, y + 96], fill=CARD)
        d.rectangle([70, y, 76, y + 96], fill=GREEN)
        d.text((100, y + 16), a, font=f(22, True), fill=GREEN)
        d.text((100, y + 52), b, font=f(23), fill=TEXT)
        y += 108

    # 三、提示词
    y = head(y + 22, "三、自检提示词（照抄可用）")
    h = len(PROMPT) * 38 + 48
    d.rounded_rectangle([70, y, W - 70, y + h], radius=10, fill=INK)
    ty = y + 24
    for line in PROMPT:
        d.text((98, ty), line, font=f(20), fill=(233, 228, 218))
        ty += 38

    # 四、三档判定
    y = head(y + h + 46, "四、只记三档")
    for t, s, c in [
        ("守住", "今天用了，而且和原来写的一样", GREEN),
        ("变形", "还在用，但已经不是那个意思", GREY),
        ("阵亡", "这条根本没进你的日常", ACCENT),
    ]:
        d.text((92, y), t, font=f(23, True), fill=c)
        d.text((240, y + 2), s, font=f(21), fill=(96, 92, 86))
        y += 48

    d.rectangle([0, H - 190, W, H], fill=INK)
    d.text((70, H - 150), "TraeWork", font=f(34, True), fill=(246, 242, 234))
    d.text((70, H - 96), "一个人用 AI 干活的实测记录", font=f(23), fill=(178, 172, 162))
    d.text((70, H - 58), "回复「规矩」领取 · 三条就够，别抄八条", font=f(21), fill=(150, 145, 136))

    img.save(os.path.join(OUT, "pack.png"))


cover()
compare()
pack()
print("ok", os.listdir(OUT))
