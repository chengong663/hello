# -*- coding: utf-8 -*-
"""生成封面、三方对比图、资料包长图"""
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


# ---------------- 封面 ----------------
def cover():
    W, H = 1080, 460
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, 10], fill=ACCENT)
    d.rectangle([0, H - 10, W, H], fill=INK)

    d.text((72, 62), "一个人用 AI 干活 · 实测第 18 篇", font=f(24), fill=MUTED)

    y = 118
    for line in ["3 个 AI 读同一份体检数据", "错了 7 个数字"]:
        d.text((72, y), line, font=f(54, True), fill=INK)
        y += 82

    d.rectangle([72, 320, 302, 326], fill=ACCENT)
    d.text((72, 350), "4 份报告 · 11 项指标 · 两段提示词", font=f(26), fill=TEXT)

    d.ellipse([884, 66, 1022, 204], outline=ACCENT, width=4)
    d.text((912, 86), "44", font=f(56, True), fill=ACCENT)
    d.text((930, 150), "个数字", font=f(22), fill=ACCENT)

    img.save(os.path.join(OUT, "cover.png"))


# ---------------- 三方对比 ----------------
COLS = ["通用 A", "通用 B", "数据分析 C"]
ROWS = [
    ("44 个数字错几个", ["6 个", "0 个", "1 个"], [ACCENT, GREEN, ACCENT]),
    ("能不能直接出图", ["能", "不能", "能"], [TEXT, ACCENT, TEXT]),
    ("图能不能用", ["不能，刻度是编的", "无图，要自己做", "能，带参考区间"], [ACCENT, ACCENT, GREEN]),
    ("耗时", ["2 分钟", "15 分钟（抄表）", "6 分钟"], [TEXT, TEXT, TEXT]),
]


def compare():
    W = 1080
    top = 232
    row_h = 108
    H = top + row_h * len(ROWS) + 76
    img = Image.new("RGB", (W, H), CARD)
    d = ImageDraw.Draw(img)

    d.rectangle([0, 0, W, 8], fill=ACCENT)
    d.text((60, 50), "同一份数据，三个 AI 的答卷", font=f(40, True), fill=INK)
    d.text((60, 108), "4 份体检 · 11 项指标 · 44 个数字 · 同一句提问", font=f(22), fill=MUTED)

    x0, lab_w, cw = 60, 200, 256

    def cx_of(i):
        return x0 + lab_w + cw * i

    d.text((x0 + 6, 176), "项目", font=f(23, True), fill=TEXT)
    for i, c in enumerate(COLS):
        d.text((cx_of(i) + cw / 2 - d.textlength(c, font=f(23, True)) / 2, 176), c, font=f(23, True), fill=TEXT)
    d.rectangle([x0, 216, x0 + lab_w + cw * 3, 218], fill=LINE)

    y = top
    for r, (name, vals, colors) in enumerate(ROWS):
        if r % 2 == 1:
            d.rectangle([x0, y - 14, x0 + lab_w + cw * 3, y + row_h - 16], fill=(251, 248, 242))
        d.text((x0 + 6, y + 6), name, font=f(23), fill=MUTED)
        for i, (v, c) in enumerate(zip(vals, colors)):
            font = f(23, True) if c in (ACCENT, GREEN) else f(23)
            d.text((cx_of(i) + cw / 2 - d.textlength(v, font=font) / 2, y), v, font=font, fill=c)
        d.rectangle([x0, y + row_h - 18, x0 + lab_w + cw * 3, y + row_h - 17], fill=(238, 232, 221))
        y += row_h

    y += 12
    d.text((x0 + 6, y), "要数字找 B，要图找 C，要好看找 A——A 的图别信。", font=f(23, True), fill=TEXT)

    img.save(os.path.join(OUT, "compare.png"))


# ---------------- 资料包长图 ----------------
ITEMS = [
    ("总胆固醇", "mmol/L"),
    ("甘油三酯", "mmol/L"),
    ("低密度脂蛋白", "mmol/L"),
    ("高密度脂蛋白", "mmol/L"),
    ("空腹血糖", "mmol/L"),
    ("尿酸", "μmol/L"),
    ("谷丙转氨酶", "U/L"),
    ("肌酐", "μmol/L"),
    ("血红蛋白", "g/L"),
    ("促甲状腺激素", "mIU/L"),
    ("维生素 D", "ng/mL"),
]

P1 = [
    "下面是我 4 年的体检报告图片。只做一件事：",
    "把 11 项指标的数值抄成 CSV。",
    "格式：指标名,2022,2023,2024,2025,单位,参考区间。",
    "规则：",
    "1. 只抄报告上写的数字，不许换算、不许推算；",
    "2. 看不清或没有这一项，写 NA，不要猜；",
    "3. 单位按报告原文写，同一项单位不一致要单独标出；",
    "4. 不许把参考区间当成数值。",
]
P2 = [
    "基于上面这份 CSV，写一段 Python 代码画图：",
    "一项一张折线图，横轴年份，纵轴数值，",
    "画出参考区间。缺失年份留空，不要插值。",
    "不要修改任何数字。",
]


def pack():
    W = 1080
    H = 2560
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    d.rectangle([0, 0, W, 12], fill=ACCENT)
    d.text((70, 74), "公众号「TraeWork」· 回复「体检」领取", font=f(22), fill=MUTED)
    d.text((70, 124), "体检趋势 CSV 模板", font=f(48, True), fill=INK)
    d.text((70, 192), "+ 两段提示词", font=f(48, True), fill=ACCENT)
    draw_par(d, (70, 288), "先把数字抄准，再让 AI 画图。顺序反了，图就会骗你。", f(25), TEXT, W - 140, 40)

    def head(y, txt):
        d.rectangle([70, y, 76, y + 36], fill=ACCENT)
        d.text((92, y), txt, font=f(33, True), fill=INK)
        return y + 64

    # 一、表头
    y = head(392, "一、CSV 表头（照着建一行）")
    d.rounded_rectangle([70, y, W - 70, y + 84], radius=8, fill=INK)
    d.text((96, y + 28), "指标名,2022,2023,2024,2025,单位,参考区间", font=f(22), fill=(233, 228, 218))
    y += 84 + 26

    # 二、11 项
    y = head(y, "二、11 项指标与单位")
    d.rectangle([70, y, W - 70, y + 52], fill=(232, 225, 213))
    for x, t in [(96, "指标"), (420, "常用单位"), (640, "2022–2025")]:
        d.text((x, y + 13), t, font=f(22, True), fill=INK)
    y += 52
    for i, (name, unit) in enumerate(ITEMS):
        if i % 2 == 0:
            d.rectangle([70, y, W - 70, y + 48], fill=(251, 248, 242))
        d.text((96, y + 12), name, font=f(22), fill=TEXT)
        d.text((420, y + 12), unit, font=f(22), fill=TEXT)
        d.text((640, y + 12), "＿＿＿", font=f(22), fill=(200, 193, 182))
        y += 48

    # 三、提示词
    y = head(y + 40, "三、两段提示词（分开跑）")
    d.text((92, y), "第一段 · 只抄不加", font=f(24, True), fill=ACCENT)
    y += 44
    h1 = len(P1) * 40 + 48
    d.rounded_rectangle([70, y, W - 70, y + h1], radius=10, fill=INK)
    ty = y + 24
    for line in P1:
        d.text((98, ty), line, font=f(21), fill=(233, 228, 218))
        ty += 40

    y += h1 + 28
    d.text((92, y), "第二段 · 只画不算", font=f(24, True), fill=ACCENT)
    y += 44
    h2 = len(P2) * 40 + 48
    d.rounded_rectangle([70, y, W - 70, y + h2], radius=10, fill=INK)
    ty = y + 24
    for line in P2:
        d.text((98, ty), line, font=f(21), fill=(233, 228, 218))
        ty += 40

    # 四、核对三处
    y = head(y + h2 + 48, "四、抄完只核三处")
    for t in [
        "1. 单位：同一项 4 年是不是一致，有没有混 mmol/L 和 mg/dL。",
        "2. 年份：每个指标是不是都有 4 个值，缺的应该是 NA，不是空格。",
        "3. 端点：某年数值恰好等于参考区间端点，多半是把区间抄成了结果。",
    ]:
        d.text((92, y), t, font=f(22), fill=TEXT)
        y += 48

    d.rectangle([0, H - 190, W, H], fill=INK)
    d.text((70, H - 150), "TraeWork", font=f(34, True), fill=(246, 242, 234))
    d.text((70, H - 96), "一个人用 AI 干活的实测记录", font=f(23), fill=(178, 172, 162))
    d.text((70, H - 58), "回复「体检」领取 · 先抄准，再画图", font=f(21), fill=(150, 145, 136))

    img.save(os.path.join(OUT, "pack.png"))


cover()
compare()
pack()
print("ok", os.listdir(OUT))
