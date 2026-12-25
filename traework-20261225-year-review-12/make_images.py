# -*- coding: utf-8 -*-
"""生成封面、12 件事分组图、资料包长图"""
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


GROUPS = [
    ("还会再干", "6 件 · 155 分钟", GREEN, [
        ("体检数字抄表", "40 分"),
        ("会议纪要转待办", "20 分"),
        ("条款逐条对照", "25 分"),
        ("账单分类", "35 分"),
        ("复查清单", "20 分"),
        ("周报素材整理", "15 分"),
    ]),
    ("只干一次", "2 件 · 290 分钟", GREY, [
        ("PPT 美化", "50 分"),
        ("整理一年照片", "240 分"),
    ]),
    ("不会再干", "4 件 · 80 分钟", ACCENT, [
        ("代写整篇周报", "30 分"),
        ("问政策类问题", "15 分"),
        ("读手写小票", "25 分"),
        ("判断「严重吗」", "10 分"),
    ]),
]


# ---------------- 封面 ----------------
def cover():
    W, H = 1080, 460
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, 10], fill=ACCENT)
    d.rectangle([0, H - 10, W, H], fill=INK)

    d.text((72, 62), "一个人用 AI 干活 · 实测第 24 篇", font=f(24), fill=MUTED)

    y = 118
    for line in ["这一年用 AI 干了 12 件事", "4 件不会再干第二遍"]:
        d.text((72, y), line, font=f(50, True), fill=INK)
        y += 80

    d.rectangle([72, 320, 302, 326], fill=ACCENT)
    d.text((72, 350), "6 件再干 · 2 件一次 · 4 件不再干", font=f(25), fill=TEXT)

    d.ellipse([884, 66, 1022, 204], outline=ACCENT, width=4)
    t1, f1 = "12", f(46, True)
    d.text((953 - d.textlength(t1, font=f1) / 2, 92), t1, font=f1, fill=ACCENT)
    t2, f2 = "件事", f(20)
    d.text((953 - d.textlength(t2, font=f2) / 2, 152), t2, font=f2, fill=ACCENT)

    img.save(os.path.join(OUT, "cover.png"))


# ---------------- 分组图 ----------------
def compare():
    W = 1080
    H = 860
    img = Image.new("RGB", (W, H), CARD)
    d = ImageDraw.Draw(img)

    d.rectangle([0, 0, W, 8], fill=ACCENT)
    d.text((60, 46), "12 件事，按「还愿不愿意再干一遍」分组", font=f(34, True), fill=INK)
    d.text((60, 102), "合计约 8 小时 45 分钟 · 每件后面的数字是耗时", font=f(21), fill=MUTED)

    y = 160
    for name, sub, color, items in GROUPS:
        d.rounded_rectangle([60, y, W - 60, y + 60], radius=8, fill=color)
        d.text((88, y + 14), name, font=f(28, True), fill=(255, 255, 255))
        d.text((W - 88 - d.textlength(sub, font=f(22)), y + 20), sub, font=f(22), fill=(255, 255, 255))
        y += 60

        rows = (len(items) + 1) // 2
        for i, (t, tm) in enumerate(items):
            col = i % 2
            row = i // 2
            x = 68 + col * 480
            yy = y + 14 + row * 52
            d.ellipse([x, yy + 14, x + 8, yy + 22], fill=color)
            d.text((x + 20, yy), t, font=f(23), fill=TEXT)
            d.text((x + 400, yy), tm, font=f(21), fill=MUTED)
        y += 14 + rows * 52 + 26

    d.text((60, y + 6), "越往下越不值得调提示词：低频的活，卡片明年就忘了。", font=f(22), fill=TEXT)

    img.save(os.path.join(OUT, "compare.png"))


# ---------------- 资料包长图 ----------------
PROMPT = [
    "下面是今年我用 AI 做过的 12 件事，每件附耗时和结果。",
    "",
    "请对每件回答三个问题，并各打 1–5 分：",
    "① 省下的时间是不是我的（核对、返工要扣分）；",
    "② 出错我能不能一眼发现；",
    "③ 假设明年从零开始，我还会不会主动再做一遍，",
    "   说明理由。",
    "",
    "最后把 12 件分成三栏：再干、只干一次、不再干，",
    "每栏按分数从高到低排。",
    "不要给新建议，只做排序和说明。",
]

BLANK = ["", "", "", "", "", "", "", "", "", "", "", ""]


def pack():
    W = 1080
    H = 2500
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    d.rectangle([0, 0, W, 12], fill=ACCENT)
    d.text((70, 74), "公众号「TraeWork」· 回复「清单」领取", font=f(22), fill=MUTED)
    d.text((70, 124), "12 件事评分表", font=f(50, True), fill=INK)
    d.text((70, 194), "+ 排序提示词", font=f(50, True), fill=ACCENT)
    draw_par(d, (70, 292), "不问省了多少，先问明年还愿不愿意再干一遍。", f(25), TEXT, W - 140, 40)

    def head(y, txt):
        d.rectangle([70, y, 76, y + 36], fill=ACCENT)
        d.text((92, y), txt, font=f(33, True), fill=INK)
        return y + 64

    # 一、三问
    y = head(400, "一、三个问题（有一个答不上就不算）")
    d.rectangle([70, y, W - 70, y + 50], fill=(232, 225, 213))
    d.text((96, y + 12), "问什么", font=f(21, True), fill=INK)
    d.text((430, y + 12), "扣分的情况", font=f(21, True), fill=INK)
    y += 50
    qs = [
        ("省的是不是我的时间", "返工、核对、重写的时间要算回来"),
        ("出错我会不会发现", "看不到错、只能靠感觉判断的活"),
        ("明年还愿不愿意再来一遍", "开始前要做心理建设的活"),
    ]
    for i, (a, b) in enumerate(qs):
        if i % 2 == 0:
            d.rectangle([70, y, W - 70, y + 52], fill=(251, 248, 242))
        d.text((96, y + 14), a, font=f(21), fill=TEXT)
        d.text((430, y + 14), b, font=f(21), fill=(96, 92, 86))
        y += 52

    # 二、空表
    y = head(y + 40, "二、照着填（12 行）")
    d.rectangle([70, y, W - 70, y + 50], fill=(232, 225, 213))
    for x, t in [(96, "第几件"), (200, "做的事"), (600, "耗时"), (760, "①/②/③"), (940, "结论")]:
        d.text((x, y + 12), t, font=f(20, True), fill=INK)
    y += 50
    for i in range(12):
        if i % 2 == 0:
            d.rectangle([70, y, W - 70, y + 40], fill=(251, 248, 242))
        d.text((96, y + 9), "%02d" % (i + 1), font=f(19), fill=MUTED)
        d.line([(200, y + 36), (580, y + 36)], fill=(224, 217, 205), width=1)
        d.line([(600, y + 36), (740, y + 36)], fill=(224, 217, 205), width=1)
        d.line([(760, y + 36), (920, y + 36)], fill=(224, 217, 205), width=1)
        d.line([(940, y + 36), (1000, y + 36)], fill=(224, 217, 205), width=1)
        y += 40

    # 三、提示词
    y = head(y + 44, "三、提示词（照抄可用）")
    h = len(PROMPT) * 38 + 48
    d.rounded_rectangle([70, y, W - 70, y + h], radius=10, fill=INK)
    ty = y + 24
    for line in PROMPT:
        d.text((98, ty), line, font=f(20), fill=(233, 228, 218))
        ty += 38

    # 四、一条
    y = head(y + h + 46, "四、只看一栏")
    d.text((92, y), "结论只有三个值：再干 / 一次 / 不再干。", font=f(22), fill=TEXT)
    y += 48
    d.text((92, y), "写「看情况」的，本质是还没想清楚。", font=f(22), fill=TEXT)

    d.rectangle([0, H - 190, W, H], fill=INK)
    d.text((70, H - 150), "TraeWork", font=f(34, True), fill=(246, 242, 234))
    d.text((70, H - 96), "一个人用 AI 干活的实测记录", font=f(23), fill=(178, 172, 162))
    d.text((70, H - 58), "回复「清单」领取 · 年底填一次就够", font=f(21), fill=(150, 145, 136))

    img.save(os.path.join(OUT, "pack.png"))


cover()
compare()
pack()
print("ok", os.listdir(OUT))
