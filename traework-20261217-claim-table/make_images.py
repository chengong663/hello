# -*- coding: utf-8 -*-
"""生成封面、场景对照表配图、资料包长图"""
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
AMBER = (186, 130, 40)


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


# 场景 / 结论 / 依据
ROWS = [
    ("普通住院", "赔", "超 1 万按 80% 报，5.2"),
    ("门诊手术", "不赔", "仅保住院责任，6.1"),
    ("住院前门诊检查", "赔", "限住院前 7 天，5.3"),
    ("出院后复查", "赔", "限出院后 30 天，5.4"),
    ("靶向药", "不赔", "院外购药免责，8.4"),
    ("进口耗材", "需确认", "限目录内，5.6"),
    ("体检异常后住院", "不赔", "既往症，8.1"),
    ("异地就医", "需确认", "未备案降比例，7.2"),
    ("住院期间中医理疗", "不赔", "康复理疗免责，8.6"),
    ("转院", "不赔", "未申请转院，7.5"),
]
CMAP = {"赔": GREEN, "不赔": ACCENT, "需确认": AMBER}


# ---------------- 封面 ----------------
def cover():
    W, H = 1080, 460
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, 10], fill=ACCENT)
    d.rectangle([0, H - 10, W, H], fill=INK)

    d.text((72, 62), "一个人用 AI 干活 · 实测第 16 篇", font=f(24), fill=MUTED)

    y = 118
    for line in ["把 32 页条款压成 1 张表", "10 个场景一次查完"]:
        d.text((72, y), line, font=f(56, True), fill=INK)
        y += 82

    d.rectangle([72, 320, 302, 326], fill=ACCENT)
    d.text((72, 350), "两段提示词 · 25 分钟做完 · 三个坑", font=f(26), fill=TEXT)

    d.ellipse([884, 66, 1022, 204], outline=ACCENT, width=4)
    d.text((914, 86), "25", font=f(58, True), fill=ACCENT)
    d.text((936, 152), "分钟", font=f(22), fill=ACCENT)

    img.save(os.path.join(OUT, "cover.png"))


# ---------------- 场景对照表 ----------------
def compare():
    W = 1080
    left, right = 60, W - 60
    head_h = 232
    row_h = 62
    tail_h = 150
    H = head_h + row_h * len(ROWS) + tail_h
    img = Image.new("RGB", (W, H), CARD)
    d = ImageDraw.Draw(img)

    d.rectangle([0, 0, W, 8], fill=ACCENT)
    d.text((left, 52), "住院能不能赔：10 个场景一张表", font=f(40, True), fill=INK)
    d.text((left, 112), "同一个问题逐个问 · 每行都带条款号 · 结论只有三种", font=f(23), fill=MUTED)

    c1, c2, c3 = left + 30, 700, 800
    for x, lb in [(c1, "场景"), (c2, "结论"), (c3, "依据")]:
        d.text((x if x == c1 else x - d.textlength(lb, font=f(23, True)) / 2, 176), lb, font=f(23, True), fill=TEXT)
    d.rectangle([left, 216, right, 218], fill=LINE)

    y = head_h
    for i, (a, b, c) in enumerate(ROWS):
        if i % 2 == 1:
            d.rectangle([left, y, right, y + row_h], fill=(251, 248, 242))
        d.text((c1, y + 16), a, font=f(25), fill=TEXT)
        d.text((c2 - d.textlength(b, font=f(24, True)) / 2, y + 17), b, font=f(24, True), fill=CMAP[b])
        d.text((c3, y + 19), c, font=f(21), fill=(110, 105, 98))
        d.rectangle([left, y + row_h - 1, right, y + row_h], fill=(238, 232, 221))
        y += row_h

    y += 26
    d.text((c1, y), "赔 3 个   /   不赔 5 个   /   需确认 2 个", font=f(24, True), fill=TEXT)
    y += 42
    d.text((c1, y), "需确认的两行，当天打电话问完再写回表里。", font=f(21), fill=MUTED)

    img.save(os.path.join(OUT, "compare.png"))


# ---------------- 资料包长图 ----------------
PROMPT_1 = [
    "下面是一份医疗险条款。只做一件事：",
    "拆成「赔什么」「不赔什么」两栏。",
    "每条的格式：项目 / 条件 / 条款号。",
    "不赔的那栏，必须附原文摘录。",
    "不要总结，不要评价，不要推荐产品。",
    "缺条款号的条目单独列在最后，标「待补」。",
]
PROMPT_2 = [
    "基于上面两栏，我逐个给你场景，",
    "你只回答当前这一个：",
    "1. 结论：赔 / 不赔 / 需确认（只选一个）；",
    "2. 条件：一句话说清前提；",
    "3. 条款号：必须引用，",
    "   找不到就写「条款中未明确」。",
    "不要顺带回答其他场景。",
]


def pack():
    W = 1080
    H = 2450
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    d.rectangle([0, 0, W, 12], fill=ACCENT)
    d.text((70, 74), "公众号「TraeWork」· 回复「对照表」领取", font=f(22), fill=MUTED)
    d.text((70, 124), "「住院查表」", font=f(50, True), fill=INK)
    d.text((70, 194), "10 场景空表 + 两段提示词", font=f(50, True), fill=ACCENT)
    y = draw_par(d, (70, 292), "照着填一遍，把 32 页条款变成一屏能看完的表。", f(25), TEXT, W - 140, 40)

    def head(y, txt):
        d.rectangle([70, y, 76, y + 36], fill=ACCENT)
        d.text((92, y), txt, font=f(33, True), fill=INK)
        return y + 64

    # 一、空表
    y = head(400, "一、10 场景空表（直接抄进备忘录）")
    d.rectangle([70, y, W - 70, y + 52], fill=(232, 225, 213))
    for x, t in [(96, "场景"), (600, "结论"), (760, "条款号")]:
        d.text((x, y + 13), t, font=f(22, True), fill=INK)
    y += 52
    blanks = [r[0] for r in ROWS]
    for i, name in enumerate(blanks):
        if i % 2 == 0:
            d.rectangle([70, y, W - 70, y + 52], fill=(251, 248, 242))
        d.text((96, y + 14), name, font=f(23), fill=TEXT)
        d.text((600, y + 14), "＿＿", font=f(23), fill=(200, 193, 182))
        d.text((760, y + 14), "＿＿", font=f(23), fill=(200, 193, 182))
        y += 52

    # 二、提示词
    y = head(y + 60, "二、两段提示词（分开跑，别合并）")
    d.text((92, y), "第一段 · 拆两栏", font=f(24, True), fill=ACCENT)
    y += 44
    h1 = len(PROMPT_1) * 40 + 48
    d.rounded_rectangle([70, y, W - 70, y + h1], radius=10, fill=INK)
    ty = y + 24
    for line in PROMPT_1:
        d.text((98, ty), line, font=f(22), fill=(233, 228, 218))
        ty += 40

    y += h1 + 30
    d.text((92, y), "第二段 · 逐个填场景", font=f(24, True), fill=ACCENT)
    y += 44
    h2 = len(PROMPT_2) * 40 + 48
    d.rounded_rectangle([70, y, W - 70, y + h2], radius=10, fill=INK)
    ty = y + 24
    for line in PROMPT_2:
        d.text((98, ty), line, font=f(22), fill=(233, 228, 218))
        ty += 40

    # 三、三条纪律
    y = head(y + h2 + 60, "三、填表三条纪律")
    for t in [
        "1. 结论只写三种：赔 / 不赔 / 需确认，别加「部分赔」。",
        "2. 一次只问一个场景，批量问会抹平差异。",
        "3. 需确认当天问客服，问完写回表并标日期。",
    ]:
        d.text((92, y), t, font=f(24), fill=TEXT)
        y += 48

    d.rectangle([0, H - 190, W, H], fill=INK)
    d.text((70, H - 150), "TraeWork", font=f(34, True), fill=(246, 242, 234))
    d.text((70, H - 96), "一个人用 AI 干活的实测记录", font=f(23), fill=(178, 172, 162))
    d.text((70, H - 58), "回复「对照表」领取 · 建议先存再做", font=f(21), fill=(150, 145, 136))

    img.save(os.path.join(OUT, "pack.png"))


cover()
compare()
pack()
print("ok", os.listdir(OUT))
