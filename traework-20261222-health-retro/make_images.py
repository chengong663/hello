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


# 任务 / 省下分钟 / 添的麻烦分钟
TASKS = [
    ("抄 44 个数字", 70, 12),
    ("画四张趋势图", 55, 20),
    ("排复查清单", 60, 0),
    ("整一页档案", 65, 25),
    ("补科室与空腹", 35, 3),
    ("写饮食清单", 25, 0),
    ("问「严重吗」", 0, 20),
]


# ---------------- 封面 ----------------
def cover():
    W, H = 1080, 460
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, 10], fill=ACCENT)
    d.rectangle([0, H - 10, W, H], fill=INK)

    d.text((72, 62), "一个人用 AI 干活 · 实测第 21 篇", font=f(24), fill=MUTED)

    y = 118
    for line in ["两周 9 次 AI：省了 5 小时", "也添了 75 分钟麻烦"]:
        d.text((72, y), line, font=f(50, True), fill=INK)
        y += 80

    d.rectangle([72, 320, 302, 326], fill=ACCENT)
    d.text((72, 350), "4 件成品 · 7 笔账 · 净省 3 小时 55 分", font=f(25), fill=TEXT)

    d.ellipse([884, 66, 1022, 204], outline=ACCENT, width=4)
    d.text((908, 88), "9 次", font=f(48, True), fill=ACCENT)
    d.text((930, 152), "调用", font=f(22), fill=ACCENT)

    img.save(os.path.join(OUT, "cover.png"))


# ---------------- 时间账 ----------------
def compare():
    W = 1080
    top = 226
    row_h = 92
    H = top + row_h * len(TASKS) + 200
    img = Image.new("RGB", (W, H), CARD)
    d = ImageDraw.Draw(img)

    d.rectangle([0, 0, W, 8], fill=ACCENT)
    d.text((60, 48), "两周的账：省下的和添上的", font=f(38, True), fill=INK)
    d.text((60, 104), "每行两条：绿 = 省下的分钟，红 = 核对 / 返工 / 手补花掉的分钟", font=f(21), fill=MUTED)

    d.rectangle([60, 150, 106, 160], fill=GREEN)
    d.text((116, 142), "省下", font=f(20), fill=MUTED)
    d.rectangle([230, 150, 276, 160], fill=ACCENT)
    d.text((286, 142), "添的麻烦", font=f(20), fill=MUTED)
    d.rectangle([60, 182, W - 60, 184], fill=LINE)

    scale = 6.0
    x0 = 330
    y = top + 14
    for name, save, cost in TASKS:
        d.text((60, y + 8), name, font=f(24), fill=TEXT)
        if save:
            d.rectangle([x0, y, x0 + save * scale, y + 16], fill=GREEN)
        if cost:
            d.rectangle([x0, y + 24, x0 + cost * scale, y + 36], fill=ACCENT)
        if save and cost:
            note = "省 %d / 添 %d 分" % (save, cost)
        elif save:
            note = "省 %d 分" % save
        else:
            note = "白搭 %d 分" % cost
        d.text((x0 + max(save, cost) * scale + 20, y + 4), note, font=f(21), fill=MUTED)
        d.rectangle([60, y + 52, W - 60, y + 53], fill=(238, 232, 221))
        y += row_h

    y += 16
    d.text((60, y), "省 310 分钟，添 75 分钟，净 235 分钟。", font=f(25, True), fill=TEXT)
    y += 46
    d.text((60, y), "省下来的几乎都是抄写和排版；判断类的活，一分钟也没省。", font=f(22), fill=MUTED)

    img.save(os.path.join(OUT, "compare.png"))


# ---------------- 资料包长图 ----------------
PROMPT = [
    "我要做的活是：{场景}。",
    "",
    "按四步走，一步一步来，每步等我确认再进下一步：",
    "1. 抽数据：只从原文抽取，输出表格，",
    "   缺失写 NA，不许推算；",
    "2. 核数据：列出你不确定的 3 处，",
    "   标注原文位置，供我核对；",
    "3. 出结果：基于我确认后的表格输出成品",
    "   （图 / 清单 / 一页纸），不许改数字；",
    "4. 标空缺：列出你没有把握、需要我补充",
    "   或问医生的字段。",
    "",
    "规则：不写病情判断、不给用药建议、",
    "不推荐产品。",
]


def pack():
    W = 1080
    H = 2250
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    d.rectangle([0, 0, W, 12], fill=ACCENT)
    d.text((70, 74), "公众号「TraeWork」· 回复「流程」领取", font=f(22), fill=MUTED)
    d.text((70, 124), "四步流程卡", font=f(50, True), fill=INK)
    d.text((70, 194), "+ 三个提示词", font=f(50, True), fill=ACCENT)
    draw_par(d, (70, 292), "抽数据 / 核数据 / 出结果 / 标空缺，每步停下确认。", f(25), TEXT, W - 140, 40)

    def head(y, txt):
        d.rectangle([70, y, 76, y + 36], fill=ACCENT)
        d.text((92, y), txt, font=f(33, True), fill=INK)
        return y + 64

    # 一、四步
    y = head(396, "一、四步，别跳")
    steps = [
        ("1  抽数据", "只从原文抽，输出表，缺失写 NA，不许推算。"),
        ("2  核数据", "让它列不确定的 3 处，标原文位置。"),
        ("3  出结果", "基于你确认过的表出图 / 清单 / 一页纸。"),
        ("4  标空缺", "没把握的字段单独列，由你补或问医生。"),
    ]
    for t, s in steps:
        d.text((96, y), t, font=f(25, True), fill=ACCENT)
        d.text((300, y + 3), s, font=f(22), fill=TEXT)
        y += 58

    # 二、提示词
    y = head(y + 36, "二、提示词（照抄可用）")
    h = len(PROMPT) * 40 + 48
    d.rounded_rectangle([70, y, W - 70, y + h], radius=10, fill=INK)
    ty = y + 24
    for line in PROMPT:
        d.text((98, ty), line, font=f(21), fill=(233, 228, 218))
        ty += 40

    # 三、三张卡
    y = head(y + h + 50, "三、值得固化的三张卡")
    for t, s in [
        ("抽数据卡", "任何「把图片变成表」的活，都套这一张。"),
        ("排清单卡", "把结果压成能一眼看完的几行。"),
        ("整档案卡", "字段固定，限制一页，别让它讲故事。"),
    ]:
        d.text((96, y), t, font=f(24, True), fill=TEXT)
        d.text((300, y + 2), s, font=f(22), fill=(96, 92, 86))
        y += 52

    # 四、记账
    y = head(y + 34, "四、两笔账都要记")
    for t in [
        "1. 省下的时间：抄写、排版、格式转换，这些能量化。",
        "2. 添的麻烦：核对、返工、手补，这些最容易被漏记。",
        "3. 两个数相减才是净收益；只记前者，会高估一倍。",
    ]:
        d.text((92, y), t, font=f(22), fill=TEXT)
        y += 48

    d.rectangle([0, H - 190, W, H], fill=INK)
    d.text((70, H - 150), "TraeWork", font=f(34, True), fill=(246, 242, 234))
    d.text((70, H - 96), "一个人用 AI 干活的实测记录", font=f(23), fill=(178, 172, 162))
    d.text((70, H - 58), "回复「流程」领取 · 先记账，再决定要不要复用", font=f(21), fill=(150, 145, 136))

    img.save(os.path.join(OUT, "pack.png"))


cover()
compare()
pack()
print("ok", os.listdir(OUT))
