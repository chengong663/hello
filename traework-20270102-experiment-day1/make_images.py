# -*- coding: utf-8 -*-
"""生成封面、第 1 天 8 件事对比图、关键词「替代」资料包长图"""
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
SOFT = (96, 92, 86)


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


# ---------------- 封面 ----------------
def cover():
    W, H = 1080, 460
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, 10], fill=ACCENT)
    d.rectangle([0, H - 10, W, H], fill=INK)

    d.text((72, 62), "一个人用 AI 干活 · 实测第 31 篇", font=f(24), fill=MUTED)

    y = 118
    for line in ["停用手机 AI 第 1 天", "8 件事多花 27 分钟"]:
        d.text((72, y), line, font=f(48, True), fill=INK)
        y += 78

    d.rectangle([72, 320, 302, 326], fill=ACCENT)
    d.text((72, 352), "5 件绕过去 · 2 件没影响 · 1 件卡住", font=f(26), fill=TEXT)

    d.ellipse([884, 66, 1022, 204], outline=ACCENT, width=4)
    t1, f1 = "8 行", f(34, True)
    d.text((953 - d.textlength(t1, font=f1) / 2, 100), t1, font=f1, fill=ACCENT)
    t2, f2 = "逐条记", f(18)
    d.text((953 - d.textlength(t2, font=f2) / 2, 154), t2, font=f2, fill=ACCENT)

    img.save(os.path.join(OUT, "cover.png"))


# ---------------- 对比图 ----------------
ROWS = [
    ("记会议三条待办", "手写", "8 分", "绕过去", GREEN),
    ("列冰箱采购清单", "手写", "8 分", "绕过去", GREEN),
    ("核对账单某笔金额", "查原文", "3 分", "绕过去", GREEN),
    ("英文说明书查一个词", "查原文", "4 分", "绕过去", GREEN),
    ("问领导一句话怎么措辞", "问人", "4 分", "绕过去", GREEN),
    ("算房贷提前还款省多少", "记下来等电脑", "0 分", "卡住", ACCENT),
    ("40 分钟视频要不要看", "自己看完再判断", "0 分", "没影响", GREY),
    ("一个号码要不要存", "直接存", "0 分", "没影响", GREY),
]


def compare():
    W = 1080
    top = 252
    row_h = 72
    H = top + row_h * len(ROWS) + 132
    img = Image.new("RGB", (W, H), CARD)
    d = ImageDraw.Draw(img)

    d.rectangle([0, 0, W, 8], fill=ACCENT)
    d.text((60, 44), "第 1 天：8 件事，换了什么办法", font=f(38, True), fill=INK)
    d.text((60, 102), "手机上没有任何 AI，竖线记在备忘录里", font=f(21), fill=MUTED)

    x0 = 60
    for x, t in [(x0 + 6, "事"), (x0 + 452, "换的办法"), (x0 + 700, "耗时"), (x0 + 820, "结果")]:
        d.text((x, 184), t, font=f(23, True), fill=TEXT)
    d.rectangle([x0, 226, W - 60, 228], fill=LINE)

    y = top
    for i, (name, how, cost, res, color) in enumerate(ROWS):
        if i % 2 == 1:
            d.rectangle([x0, y - 12, W - 60, y + row_h - 14], fill=(251, 248, 242))
        d.rectangle([x0, y - 12, x0 + 6, y + row_h - 14], fill=color)
        d.text((x0 + 18, y + 2), name, font=f(22), fill=TEXT)
        d.text((x0 + 452, y + 2), how, font=f(21), fill=SOFT)
        d.text((x0 + 700, y + 1), cost, font=f(22, True), fill=TEXT)
        d.text((x0 + 820, y + 1), res, font=f(22, True), fill=color)
        d.rectangle([x0, y + row_h - 14, W - 60, y + row_h - 13], fill=(238, 232, 221))
        y += row_h

    y += 26
    d.text((x0 + 6, y), "绕过去的 5 件合计 27 分钟。", font=f(24, True), fill=TEXT)

    img.save(os.path.join(OUT, "compare.png"))


# ---------------- 资料包长图 ----------------
LEVELS = [
    ("卡住", "当场彻底做不了", ACCENT),
    ("绕过去", "换个办法能完成，只是变慢", GREEN),
    ("没影响", "本来就不该拿 AI 处理", GREY),
    ("延迟", "等回电脑再做，不算做不了", (60, 96, 140)),
]

PATHS = [
    ("手写", "待办写进纸质本、清单写在冰箱贴上；慢，但写完记得住"),
    ("查原文", "账单看明细、说明书看目录页；数字自己核一遍"),
    ("问人", "只问一句、只问一次；先想好两句背景再开口"),
    ("等回电脑", "需要算、需要排版、需要成文的，一律不在手机上做"),
]

PROMPT = [
    "我接下来一周会在手机上停用 AI 工具。请针对下面这件事，",
    "先不要替我做完，只给我三种替代路径，并各写一句成本和风险：",
    "",
    "要办的事：{一句话}。",
    "",
    "三种路径固定为：",
    "1. 手写：具体写在哪、大概几分钟；",
    "2. 查原文：该查哪份材料、哪一栏，大概几分钟；",
    "3. 问人：该问谁、要讲清哪两句背景，会不会占用对方时间。",
    "",
    "最后标出：哪条路径的结果最容易验收，哪条路径的成本",
    "最容易被低估。如果三条都不合适，直接说「等回电脑再做」。",
]


def pack():
    W, CANVAS = 1080, 2800
    img = Image.new("RGB", (W, CANVAS), PAPER)
    d = ImageDraw.Draw(img)

    d.rectangle([0, 0, W, 12], fill=ACCENT)
    d.text((70, 74), "公众号「TraeWork」· 回复「替代」领取", font=f(22), fill=MUTED)
    d.text((70, 124), "替代动作清单", font=f(50, True), fill=INK)
    d.text((70, 194), "+ 三种路径提示词", font=f(50, True), fill=ACCENT)
    draw_par(d, (70, 292), "关掉 AI 之后，每一件事都还有第二条路。", f(25), TEXT, W - 140, 40)

    def head(y, txt):
        d.rectangle([70, y, 76, y + 36], fill=ACCENT)
        d.text((92, y), txt, font=f(33, True), fill=INK)
        return y + 64

    # 一、四档
    y = head(400, "一、结果只记四档")
    for a, b, c in LEVELS:
        d.text((92, y), a, font=f(23, True), fill=c)
        d.text((230, y + 2), b, font=f(21), fill=SOFT)
        y += 48

    # 二、替代动作
    y = head(y + 40, "二、替代动作就这四种")
    for a, b in PATHS:
        d.text((92, y), a, font=f(23, True), fill=TEXT)
        yy = draw_par(d, (230, y + 2), b, f(20), SOFT, W - 300, 32)
        y = max(yy, y + 40) + 14

    # 三、省时的判断
    y = head(y + 30, "三、先问一句：这件事要多快")
    for t in [
        "要当场给结果 → 手写或问人，别指望更优雅的办法。",
        "要准 → 查原文，AI 给的数字也只能当线索。",
        "要成文、要算 → 等回电脑，手机上的替代都是将就。",
    ]:
        y = draw_par(d, (92, y), t, f(22), TEXT, W - 190, 36) + 10

    # 四、提示词
    y = head(y + 28, "四、提示词（照抄可用）")
    h = len(PROMPT) * 36 + 46
    d.rounded_rectangle([70, y, W - 70, y + h], radius=10, fill=INK)
    ty = y + 22
    for line in PROMPT:
        d.text((98, ty), line, font=f(19), fill=(233, 228, 218))
        ty += 36
    y += h + 30

    footer_top = y + 10
    d.rectangle([0, footer_top, W, footer_top + 190], fill=INK)
    d.text((70, footer_top + 40), "TraeWork", font=f(34, True), fill=(246, 242, 234))
    d.text((70, footer_top + 94), "一个人用 AI 干活的实测记录", font=f(23), fill=(178, 172, 162))
    d.text((70, footer_top + 132), "回复「替代」领取 · 先想替代，再想工具", font=f(21), fill=(150, 145, 136))

    img.crop((0, 0, W, footer_top + 190)).save(os.path.join(OUT, "pack.png"))


cover()
compare()
pack()
print("ok", sorted(os.listdir(OUT)))
