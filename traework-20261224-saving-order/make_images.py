# -*- coding: utf-8 -*-
"""生成封面、七条建议对比图、资料包长图"""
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


# 建议 / 声称月省 / 我能不能做到 / 实际月省
ROWS = [
    ("少点外卖", "420", "难（加班靠它）", "0"),
    ("外卖默认地址改快餐", "180", "易（改一次）", "180"),
    ("便利店改周末集中买", "250", "易（挪时间）", "250"),
    ("取消视频会员", "25", "已年付，退不了", "0"),
    ("自己做饭", "600", "难（每天 40 分钟）", "0"),
    ("少喝咖啡", "150", "难（第 3 天破功）", "0"),
    ("通勤改地铁", "90", "中（多 20 分钟）", "0"),
]


# ---------------- 封面 ----------------
def cover():
    W, H = 1080, 460
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, 10], fill=ACCENT)
    d.rectangle([0, H - 10, W, H], fill=INK)

    d.text((72, 62), "一个人用 AI 干活 · 实测第 23 篇", font=f(24), fill=MUTED)

    y = 118
    for line in ["AI 给了 7 条省钱建议", "我一个月只做到 2 条"]:
        d.text((72, y), line, font=f(50, True), fill=INK)
        y += 80

    d.rectangle([72, 320, 302, 326], fill=ACCENT)
    d.text((72, 350), "理论省 1715 元 · 实际省 430 元", font=f(26), fill=TEXT)

    d.ellipse([884, 66, 1022, 204], outline=ACCENT, width=4)
    t1, f1 = "2/7", f(42, True)
    d.text((953 - d.textlength(t1, font=f1) / 2, 96), t1, font=f1, fill=ACCENT)
    t2, f2 = "真做到", f(20)
    d.text((953 - d.textlength(t2, font=f2) / 2, 152), t2, font=f2, fill=ACCENT)

    img.save(os.path.join(OUT, "cover.png"))


# ---------------- 对比图 ----------------
def compare():
    W = 1080
    top = 232
    row_h = 86
    H = top + row_h * len(ROWS) + 150
    img = Image.new("RGB", (W, H), CARD)
    d = ImageDraw.Draw(img)

    d.rectangle([0, 0, W, 8], fill=ACCENT)
    d.text((60, 48), "7 条建议：声称能省多少，实际省多少", font=f(36, True), fill=INK)
    d.text((60, 104), "同一份账单数据 · 同一句提问 · 一个月后回访", font=f(21), fill=MUTED)

    x0 = 60
    cols = [(x0 + 6, "建议"), (x0 + 330, "声称"), (x0 + 450, "我能不能做到"), (x0 + 790, "实际")]
    for x, t in cols:
        d.text((x, 178), t, font=f(23, True), fill=TEXT)
    d.rectangle([x0, 218, W - 60, 220], fill=LINE)

    y = top
    for i, (a, b, c, e) in enumerate(ROWS):
        ok = e != "0"
        if i % 2 == 1:
            d.rectangle([x0, y - 12, W - 60, y + row_h - 14], fill=(251, 248, 242))
        if ok:
            d.rectangle([x0, y - 12, x0 + 6, y + row_h - 14], fill=GREEN)
        d.text((x0 + 16, y + 4), a, font=f(23), fill=TEXT)
        d.text((x0 + 330, y + 4), b, font=f(23, True), fill=MUTED)
        d.text((x0 + 450, y + 5), c, font=f(21), fill=(110, 105, 98))
        d.text((x0 + 790, y + 4), e, font=f(23, True), fill=GREEN if ok else ACCENT)
        d.rectangle([x0, y + row_h - 14, W - 60, y + row_h - 13], fill=(238, 232, 221))
        y += row_h

    y += 12
    d.text((x0 + 6, y), "合计：声称 1715 元 / 实际 430 元。两条都是「改默认值」。", font=f(23, True), fill=TEXT)

    img.save(os.path.join(OUT, "compare.png"))


# ---------------- 资料包长图 ----------------
PROMPT = [
    "下面是我这一年的支出分类和 Top 商户。",
    "请给 6 条省钱建议，每条按四项打分（1–5 分）",
    "并说明理由：",
    "① 省下的金额；② 是否需要我每天做决定；",
    "③ 每周额外花的时间；④ 会不会影响工作状态。",
    "",
    "硬约束：",
    "1. 不许出现「少买 / 戒掉 / 多克制」这类以意志力",
    "   为核心的方案；",
    "2. 不许推荐购买任何新物品或新服务；",
    "3. 每条必须落到一个具体动作，例如「把某处的",
    "   默认设置改成什么」；",
    "4. 按「②为 5 分、③低于 30 分钟」优先排序，",
    "   金额只作参考。",
    "",
    "最后一行写出：如果只能做一条，做哪条。",
]


def pack():
    W = 1080
    H = 2320
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    d.rectangle([0, 0, W, 12], fill=ACCENT)
    d.text((70, 74), "公众号「TraeWork」· 回复「省钱」领取", font=f(22), fill=MUTED)
    d.text((70, 124), "可执行性评分表", font=f(50, True), fill=INK)
    d.text((70, 194), "+ 排序提示词", font=f(50, True), fill=ACCENT)
    draw_par(d, (70, 292), "别问能省多少，先问我会不会真的做。", f(25), TEXT, W - 140, 40)

    def head(y, txt):
        d.rectangle([70, y, 76, y + 36], fill=ACCENT)
        d.text((92, y), txt, font=f(33, True), fill=INK)
        return y + 64

    # 一、四项打分
    y = head(400, "一、四项打分（1–5 分）")
    d.rectangle([70, y, W - 70, y + 50], fill=(232, 225, 213))
    d.text((96, y + 12), "看什么", font=f(21, True), fill=INK)
    d.text((480, y + 12), "为什么看它", font=f(21, True), fill=INK)
    y += 50
    score = [
        ("省下金额", "只作参考，不作排序依据。"),
        ("要不要每天做决定", "4 分以上才是「改一次」，低分是「天天打仗」。"),
        ("每周额外时间", "超过 30 分钟，省的钱多半等于白省。"),
        ("影响工作状态", "伤害效率的建议，最后一定被放弃。"),
    ]
    for i, (a, b) in enumerate(score):
        if i % 2 == 0:
            d.rectangle([70, y, W - 70, y + 50], fill=(251, 248, 242))
        d.text((96, y + 13), a, font=f(21), fill=TEXT)
        d.text((480, y + 13), b, font=f(21), fill=(96, 92, 86))
        y += 50

    # 二、黑名单
    y = head(y + 40, "二、五个字拉黑")
    d.rounded_rectangle([70, y, W - 70, y + 76], radius=8, fill=(232, 225, 213))
    d.text((96, y + 24), "少　戒　控制　克制　尽量", font=f(30, True), fill=ACCENT)
    y += 76 + 18
    d.text((96, y), "出现这些词的建议，等于把决定权还给你，不是方案。", font=f(21), fill=MUTED)

    # 三、提示词
    y = head(y + 62, "三、提示词（照抄可用）")
    h = len(PROMPT) * 38 + 48
    d.rounded_rectangle([70, y, W - 70, y + h], radius=10, fill=INK)
    ty = y + 24
    for line in PROMPT:
        d.text((98, ty), line, font=f(20), fill=(233, 228, 218))
        ty += 38

    # 四、最后一行
    y = head(y + h + 46, "四、只要一句话")
    d.text((92, y), "让它写「如果只能做一条，做哪条」，你按这条开始。", font=f(22), fill=TEXT)
    y += 48
    d.text((92, y), "一条做完再做第二条，比同时开七条有用得多。", font=f(22), fill=TEXT)

    d.rectangle([0, H - 190, W, H], fill=INK)
    d.text((70, H - 150), "TraeWork", font=f(34, True), fill=(246, 242, 234))
    d.text((70, H - 96), "一个人用 AI 干活的实测记录", font=f(23), fill=(178, 172, 162))
    d.text((70, H - 58), "回复「省钱」领取 · 先挑一条能一次改完的", font=f(21), fill=(150, 145, 136))

    img.save(os.path.join(OUT, "pack.png"))


cover()
compare()
pack()
print("ok", os.listdir(OUT))
