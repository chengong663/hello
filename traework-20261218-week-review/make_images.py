# -*- coding: utf-8 -*-
"""生成封面、时间账对比图、资料包长图"""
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
GREY = (200, 193, 182)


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


# 任务 / 实际分钟 / 不用 AI 分钟
TASKS = [
    ("讲 32 页条款", 25, 180),
    ("填 10 场景表", 25, 120),
    ("写理赔邮件", 15, 40),
    ("写这篇复盘", 30, 60),
    ("查「保证续保」", 20, 15),
    ("整理票据照片", 40, 30),
    ("问续保政策", 10, 0),
]


# ---------------- 封面 ----------------
def cover():
    W, H = 1080, 460
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, 10], fill=ACCENT)
    d.rectangle([0, H - 10, W, H], fill=INK)

    d.text((72, 62), "一个人用 AI 干活 · 实测第 17 篇", font=f(24), fill=MUTED)

    y = 118
    for line in ["一周用了 7 次 AI", "只有 3 次真省事"]:
        d.text((72, y), line, font=f(56, True), fill=INK)
        y += 82

    d.rectangle([72, 320, 302, 326], fill=ACCENT)
    d.text((72, 350), "记了 7 笔时间账 · 净省 4 小时 40 分", font=f(26), fill=TEXT)

    d.ellipse([884, 66, 1022, 204], outline=ACCENT, width=4)
    d.text((912, 84), "4.7", font=f(56, True), fill=ACCENT)
    d.text((936, 148), "小时", font=f(22), fill=ACCENT)

    img.save(os.path.join(OUT, "cover.png"))


# ---------------- 时间账对比 ----------------
def compare():
    W = 1080
    top = 214
    row_h = 92
    H = top + row_h * len(TASKS) + 190
    img = Image.new("RGB", (W, H), CARD)
    d = ImageDraw.Draw(img)

    d.rectangle([0, 0, W, 8], fill=ACCENT)
    d.text((60, 48), "7 次任务的时间账", font=f(40, True), fill=INK)
    d.text((60, 104), "浅灰 = 不用 AI 估计要花的分钟数　/　彩色 = 实际花的分钟数", font=f(21), fill=MUTED)

    d.rectangle([60, 158, 108, 168], fill=GREY)
    d.text((120, 150), "不用 AI（估）", font=f(20), fill=MUTED)
    d.rectangle([300, 158, 348, 168], fill=GREEN)
    d.text((360, 150), "实际（省了）", font=f(20), fill=MUTED)
    d.rectangle([560, 158, 608, 168], fill=ACCENT)
    d.text((620, 150), "实际（倒贴 / 空转）", font=f(20), fill=MUTED)

    d.rectangle([60, 200, W - 60, 202], fill=LINE)

    scale = 3.0
    x0 = 300
    y = top + 16
    for name, mine, base in TASKS:
        d.text((60, y - 4), name, font=f(24), fill=TEXT)
        bl = base * scale
        ml = mine * scale
        gained = base - mine
        color = GREEN if gained > 0 else ACCENT
        if base:
            d.rectangle([x0, y - 8, x0 + bl, y + 4], fill=GREY)
        d.rectangle([x0, y + 14, x0 + ml, y + 26], fill=color)
        if base == 0:
            note = "空转 %d 分" % mine
        elif gained > 0:
            note = "省 %d 分" % gained
        else:
            note = "倒贴 %d 分" % (-gained)
        d.text((x0 + max(bl, ml) + 18, y + 2), note, font=f(22, True), fill=color if gained <= 0 or base == 0 else TEXT)
        d.rectangle([60, y + 48, W - 60, y + 49], fill=(238, 232, 221))
        y += row_h

    y += 14
    d.text((60, y), "省下 5 小时 05 分，垫进去 25 分钟，净省 4 小时 40 分。", font=f(24, True), fill=TEXT)
    y += 44
    d.text((60, y), "三次划算的共同点：有原文、有边界、能验收。", font=f(22), fill=MUTED)

    img.save(os.path.join(OUT, "compare.png"))


# ---------------- 资料包长图 ----------------
PROMPT = [
    "我准备做一件事：{在这里写任务}。",
    "你先不要做，只回答三个问题：",
    "1. 这件事有没有明确原文可依？有 / 没有；",
    "2. 结论能不能逐条核对？能 / 不能；",
    "3. 需不需要外部信息（政策、进度、",
    "   价格、审批结果）？需要 / 不需要。",
    "",
    "然后给判断：能做 / 只能做一半 / 别做，",
    "并指出我该自己干哪一部分。",
    "判断标准：三个问题里有一个是",
    "「没有 / 不能 / 需要」，就不要写「能做」。",
]


def pack():
    W = 1080
    H = 1980
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    d.rectangle([0, 0, W, 12], fill=ACCENT)
    d.text((70, 74), "公众号「TraeWork」· 回复「复盘」领取", font=f(22), fill=MUTED)
    d.text((70, 124), "AI 时间账模板", font=f(50, True), fill=INK)
    d.text((70, 194), "+ 任务分诊提示词", font=f(50, True), fill=ACCENT)
    draw_par(d, (70, 292), "先记一周，再决定哪件事该交给 AI。", f(25), TEXT, W - 140, 40)

    def head(y, txt):
        d.rectangle([70, y, 76, y + 36], fill=ACCENT)
        d.text((92, y), txt, font=f(33, True), fill=INK)
        return y + 64

    # 一、模板
    y = head(392, "一、时间账模板（四列）")
    d.rectangle([70, y, W - 70, y + 52], fill=(232, 225, 213))
    for x, t in [(96, "任务"), (430, "我花了"), (600, "不用 AI"), (790, "差值")]:
        d.text((x, y + 13), t, font=f(22, True), fill=INK)
    y += 52
    rows = [
        ("讲 32 页条款", "25 分", "180 分", "+155"),
        ("填 10 场景表", "25 分", "120 分", "+95"),
        ("写理赔邮件", "15 分", "40 分", "+25"),
        ("查「保证续保」", "20 分", "15 分", "−5"),
        ("整理票据照片", "40 分", "30 分", "−10"),
        ("问续保政策", "10 分", "—", "空转"),
    ]
    for i, (a, b, c, dd) in enumerate(rows):
        if i % 2 == 0:
            d.rectangle([70, y, W - 70, y + 52], fill=(251, 248, 242))
        d.text((96, y + 14), a, font=f(23), fill=TEXT)
        d.text((430, y + 14), b, font=f(23), fill=TEXT)
        d.text((600, y + 14), c, font=f(23), fill=TEXT)
        d.text((790, y + 14), dd, font=f(23, True), fill=GREEN if dd.startswith("+") else ACCENT)
        y += 52
    d.text((96, y + 14), "记法：开始记时间，结束记时间，差值用上次同类活的实际耗时当基准。", font=f(20), fill=MUTED)

    # 二、提示词
    y = head(y + 84, "二、任务分诊提示词")
    h = len(PROMPT) * 40 + 48
    d.rounded_rectangle([70, y, W - 70, y + h], radius=10, fill=INK)
    ty = y + 24
    for line in PROMPT:
        d.text((98, ty), line, font=f(22), fill=(233, 228, 218))
        ty += 40

    # 三、三条判断
    y = head(y + h + 60, "三、三条判断规则")
    for t in [
        "1. 有原文才交给它：能翻回原文的结论才算结论。",
        "2. 有边界才交给它：场景自己定，不定范围它就会编。",
        "3. 要外部信息的别交给它：政策、进度、价格，去打电话。",
    ]:
        d.text((92, y), t, font=f(23), fill=TEXT)
        y += 48

    d.rectangle([0, H - 190, W, H], fill=INK)
    d.text((70, H - 150), "TraeWork", font=f(34, True), fill=(246, 242, 234))
    d.text((70, H - 96), "一个人用 AI 干活的实测记录", font=f(23), fill=(178, 172, 162))
    d.text((70, H - 58), "回复「复盘」领取 · 建议先记一周再用", font=f(21), fill=(150, 145, 136))

    img.save(os.path.join(OUT, "pack.png"))


cover()
compare()
pack()
print("ok", os.listdir(OUT))
