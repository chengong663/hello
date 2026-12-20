# -*- coding: utf-8 -*-
"""生成封面、复查清单配图、资料包长图"""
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


# 查什么 / 什么时候 / 找谁开单 / 检查前
ROWS = [
    ("甲状腺超声", "12 个月", "普外科", "不用空腹"),
    ("血脂四项", "3 个月 / LDL>3.4", "内分泌科", "空腹 8 小时"),
    ("尿酸", "3 个月", "内分泌科", "空腹"),
    ("肝功能", "停药后 6 周", "消化内科", "空腹"),
    ("维生素 D", "3 个月", "内分泌科", "不用空腹"),
    ("幽门螺杆菌", "先做呼气试验", "消化内科", "空腹 2 小时"),
]


# ---------------- 封面 ----------------
def cover():
    W, H = 1080, 460
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, 10], fill=ACCENT)
    d.rectangle([0, H - 10, W, H], fill=INK)

    d.text((72, 62), "一个人用 AI 干活 · 实测第 19 篇", font=f(24), fill=MUTED)

    y = 118
    for line in ["4 份体检压成 1 张复查表", "6 件事管住 12 个月"]:
        d.text((72, y), line, font=f(52, True), fill=INK)
        y += 80

    d.rectangle([72, 320, 302, 326], fill=ACCENT)
    d.text((72, 350), "三列表 · 触发条件 · 20 分钟做完", font=f(26), fill=TEXT)

    d.ellipse([884, 66, 1022, 204], outline=ACCENT, width=4)
    d.text((914, 84), "20", font=f(58, True), fill=ACCENT)
    d.text((936, 150), "分钟", font=f(22), fill=ACCENT)

    img.save(os.path.join(OUT, "cover.png"))


# ---------------- 复查清单 ----------------
def compare():
    W = 1080
    top = 236
    row_h = 86
    H = top + row_h * len(ROWS) + 96
    img = Image.new("RGB", (W, H), CARD)
    d = ImageDraw.Draw(img)

    d.rectangle([0, 0, W, 8], fill=ACCENT)
    d.text((60, 48), "6 件事：查什么、什么时候、找谁开单", font=f(36, True), fill=INK)
    d.text((60, 106), "4 份体检 → 7 项异常 + 4 条建议 → 去重后 6 件", font=f(22), fill=MUTED)

    x0 = 60
    cols = [(x0 + 6, "查什么"), (x0 + 250, "什么时候"), (x0 + 500, "找谁开单"), (x0 + 710, "检查前")]
    for x, t in cols:
        d.text((x, 180), t, font=f(23, True), fill=TEXT)
    d.rectangle([x0, 220, W - 60, 222], fill=LINE)

    y = top
    for i, (a, b, c, e) in enumerate(ROWS):
        if i % 2 == 1:
            d.rectangle([x0, y - 12, W - 60, y + row_h - 12], fill=(251, 248, 242))
        d.text((x0 + 6, y + 4), a, font=f(24), fill=TEXT)
        d.text((x0 + 250, y + 4), b, font=f(23, True), fill=ACCENT if "停药" in b else TEXT)
        d.text((x0 + 500, y + 4), c, font=f(23), fill=TEXT)
        d.text((x0 + 710, y + 5), e, font=f(21), fill=(110, 105, 98))
        d.rectangle([x0, y + row_h - 14, W - 60, y + row_h - 13], fill=(238, 232, 221))
        y += row_h

    y += 8
    d.text((x0 + 6, y), "能按数值就别按时间：数值是身体给的信号，日历不是。", font=f(23, True), fill=TEXT)

    img.save(os.path.join(OUT, "compare.png"))


# ---------------- 资料包长图 ----------------
PROMPT = [
    "下面是 6 个复查项，每项包含：项目、最近数值、",
    "检查日期、参考区间。",
    "",
    "请为每一项补两列，输出一张表：",
    "1. 该挂哪个科、开什么检查单；",
    "2. 检查前的要求：是否空腹、是否避开经期、",
    "   是否需要停药。",
    "",
    "规则：",
    "1. 不许修改我给的项目和数值；",
    "2. 不许给治疗建议、不许推荐药物或补剂品牌；",
    "3. 拿不准就写「以医生开单为准」，不要编；",
    "4. 最后按「时间 / 数值 / 事件」三类，",
    "   帮我排出接下来 12 个月的顺序。",
]


def pack():
    W = 1080
    H = 2400
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    d.rectangle([0, 0, W, 12], fill=ACCENT)
    d.text((70, 74), "公众号「TraeWork」· 回复「复查」领取", font=f(22), fill=MUTED)
    d.text((70, 124), "复查清单模板", font=f(50, True), fill=INK)
    d.text((70, 194), "+ 补列提示词", font=f(50, True), fill=ACCENT)
    draw_par(d, (70, 292), "三列就够：查什么、什么时候、找谁开单。20 分钟做完。", f(25), TEXT, W - 140, 40)

    def head(y, txt):
        d.rectangle([70, y, 76, y + 36], fill=ACCENT)
        d.text((92, y), txt, font=f(33, True), fill=INK)
        return y + 64

    # 一、表头
    y = head(400, "一、表格长这样（三列 + 一个空位）")
    d.rectangle([70, y, W - 70, y + 52], fill=(232, 225, 213))
    for x, t in [(96, "查什么"), (420, "什么时候"), (680, "找谁开单"), (900, "✓")]:
        d.text((x, y + 13), t, font=f(22, True), fill=INK)
    y += 52
    for i, (a, b, c, _) in enumerate(ROWS):
        if i % 2 == 0:
            d.rectangle([70, y, W - 70, y + 50], fill=(251, 248, 242))
        d.text((96, y + 13), a, font=f(22), fill=TEXT)
        d.text((420, y + 13), b, font=f(21), fill=TEXT)
        d.text((680, y + 13), c, font=f(21), fill=TEXT)
        d.text((900, y + 13), "□", font=f(22), fill=(200, 193, 182))
        y += 50
    d.text((96, y + 14), "做完打勾。一年的清单留一张纸，不要做成待办清单。", font=f(20), fill=MUTED)

    # 二、三类触发
    y = head(y + 82, "二、触发条件只有三类")
    for t, s in [
        ("按时间", "3 个月 / 6 个月 / 12 个月，按医嘱抄。"),
        ("按数值", "如 LDL 超过 3.4 就提前查，阈值抄参考区间上限。"),
        ("按事件", "换药后 4 周、停药后 6 周、手术后 3 个月。"),
    ]:
        d.text((96, y), t, font=f(24, True), fill=ACCENT)
        d.text((240, y + 2), s, font=f(22), fill=TEXT)
        y += 50

    # 三、提示词
    y = head(y + 30, "三、补列提示词（照抄可用）")
    h = len(PROMPT) * 40 + 48
    d.rounded_rectangle([70, y, W - 70, y + h], radius=10, fill=INK)
    ty = y + 24
    for line in PROMPT:
        d.text((98, ty), line, font=f(21), fill=(233, 228, 218))
        ty += 40

    # 四、减法
    y = head(y + h + 50, "四、三个减法")
    for t in [
        "1. 建议栏里的套话先删掉，拿不准的挑两项问医生。",
        "2. 清单不超过 6 行，每行对应一个具体动作。",
        "3. 写进日历，不留在备忘录；提醒设在到期前 7 天。",
    ]:
        d.text((92, y), t, font=f(22), fill=TEXT)
        y += 48

    d.rectangle([0, H - 190, W, H], fill=INK)
    d.text((70, H - 150), "TraeWork", font=f(34, True), fill=(246, 242, 234))
    d.text((70, H - 96), "一个人用 AI 干活的实测记录", font=f(23), fill=(178, 172, 162))
    d.text((70, H - 58), "回复「复查」领取 · 先删到 6 行再开始", font=f(21), fill=(150, 145, 136))

    img.save(os.path.join(OUT, "pack.png"))


cover()
compare()
pack()
print("ok", os.listdir(OUT))
