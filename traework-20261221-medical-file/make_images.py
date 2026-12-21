# -*- coding: utf-8 -*-
"""生成封面、三份档案对比图、资料包长图"""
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


COLS = ["通用 A", "通用 B", "结构化 C"]
ROWS = [
    ("四类字段齐全", ["缺过敏史", "齐", "齐（过敏史写未见）"], [ACCENT, GREEN, GREEN]),
    ("用药剂量准确", ["错 1 处", "混 2 处", "准确"], [ACCENT, ACCENT, GREEN]),
    ("就诊时间线", ["正确", "合并 2 次", "正确"], [GREEN, ACCENT, GREEN]),
    ("能否给医生看", ["不能", "不能", "能用，手补过敏史"], [ACCENT, ACCENT, GREEN]),
]


# ---------------- 封面 ----------------
def cover():
    W, H = 1080, 460
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, 10], fill=ACCENT)
    d.rectangle([0, H - 10, W, H], fill=INK)

    d.text((72, 62), "一个人用 AI 干活 · 实测第 20 篇", font=f(24), fill=MUTED)

    y = 118
    for line in ["同一份就医材料，3 个 AI 整理", "只有 1 份能直接给医生"]:
        d.text((72, y), line, font=f(50, True), fill=INK)
        y += 80

    d.rectangle([72, 320, 302, 326], fill=ACCENT)
    d.text((72, 350), "四类字段 · 一页纸 · 可复制提示词", font=f(26), fill=TEXT)

    d.ellipse([884, 66, 1022, 204], outline=ACCENT, width=4)
    d.text((908, 88), "1 页", font=f(48, True), fill=ACCENT)
    d.text((930, 152), "就够", font=f(22), fill=ACCENT)

    img.save(os.path.join(OUT, "cover.png"))


# ---------------- 对比图 ----------------
def compare():
    W = 1080
    top = 236
    row_h = 112
    H = top + row_h * len(ROWS) + 80
    img = Image.new("RGB", (W, H), CARD)
    d = ImageDraw.Draw(img)

    d.rectangle([0, 0, W, 8], fill=ACCENT)
    d.text((60, 46), "三份档案，各差在哪", font=f(38, True), fill=INK)
    d.text((60, 104), "6 张病历 + 3 张处方 + 4 份报告 · 同一条要求：一页纸、按人分栏", font=f(21), fill=MUTED)

    x0, lab_w, cw = 60, 210, 250

    def cx_of(i):
        return x0 + lab_w + cw * i

    d.text((x0 + 6, 180), "看什么", font=f(23, True), fill=TEXT)
    for i, c in enumerate(COLS):
        d.text((cx_of(i) + cw / 2 - d.textlength(c, font=f(23, True)) / 2, 180), c, font=f(23, True), fill=TEXT)
    d.rectangle([x0, 220, x0 + lab_w + cw * 3, 222], fill=LINE)

    y = top
    for i, (name, vals, colors) in enumerate(ROWS):
        if i % 2 == 1:
            d.rectangle([x0, y - 14, x0 + lab_w + cw * 3, y + row_h - 16], fill=(251, 248, 242))
        d.text((x0 + 6, y + 20), name, font=f(23), fill=MUTED)
        for j, (v, c) in enumerate(zip(vals, colors)):
            d.text((cx_of(j) + cw / 2 - d.textlength(v, font=f(22, True)) / 2, y + 18), v, font=f(22, True), fill=c)
        d.rectangle([x0, y + row_h - 18, x0 + lab_w + cw * 3, y + row_h - 17], fill=(238, 232, 221))
        y += row_h

    y += 10
    d.text((x0 + 6, y), "要故事找 A，要读图找 B，要能递给医生，只有 C。", font=f(23, True), fill=TEXT)

    img.save(os.path.join(OUT, "compare.png"))


# ---------------- 资料包长图 ----------------
PROMPT = [
    "下面是我家 3 位家庭成员今年的病历、处方和",
    "检查报告。请整理成一份「一页纸就医档案」。",
    "",
    "格式：每人一栏，只写四类字段——诊断、",
    "用药（药名 / 剂量 / 频次 / 起止时间）、",
    "过敏史、最近检查结果。",
    "",
    "规则：",
    "1. 不许合并就诊记录，每次就诊单独一行，写清日期；",
    "2. 用药剂量和频次照处方原文抄，不许合并、不许换算；",
    "3. 过敏史没有记录就写「未见记录」，不要写「无」；",
    "4. 不许写病情叙述、不许给治疗建议；",
    "5. 总长度控制在一页内，超出就删形容词，不要删字段。",
]


def pack():
    W = 1080
    H = 2200
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    d.rectangle([0, 0, W, 12], fill=ACCENT)
    d.text((70, 74), "公众号「TraeWork」· 回复「档案」领取", font=f(22), fill=MUTED)
    d.text((70, 124), "一页纸就医档案", font=f(50, True), fill=INK)
    d.text((70, 194), "模板 + 字段提示词", font=f(50, True), fill=ACCENT)
    draw_par(d, (70, 292), "四类字段，一人一栏，门诊一分钟能看完。", f(25), TEXT, W - 140, 40)

    def head(y, txt):
        d.rectangle([70, y, 76, y + 36], fill=ACCENT)
        d.text((92, y), txt, font=f(33, True), fill=INK)
        return y + 64

    # 一、四类字段
    y = head(396, "一、只写四类字段")
    for t, s in [
        ("诊断", "病名 + 日期，每次就诊单独一行，不许合并。"),
        ("用药", "药名 / 剂量 / 频次 / 起止时间，照处方抄。"),
        ("过敏史", "没有记录写「未见记录」，不要写「无」。"),
        ("最近检查", "项目 + 日期 + 关键数值，只写最近一次。"),
    ]:
        d.text((96, y), t, font=f(25, True), fill=ACCENT)
        d.text((260, y + 3), s, font=f(22), fill=TEXT)
        y += 56

    # 二、填写示例
    y = head(y + 34, "二、照着填（示例两行）")
    d.rectangle([70, y, W - 70, y + 52], fill=(232, 225, 213))
    for x, t in [(96, "字段"), (300, "写法")]:
        d.text((x, y + 13), t, font=f(22, True), fill=INK)
    y += 52
    demo = [
        ("用药", "阿莫西林 0.5g / 每日两次 / 饭后 / 3.2–3.9"),
        ("用药", "奥美拉唑 20mg / 每日一次 / 早餐前 / 3.2–3.9"),
        ("过敏史", "青霉素（皮疹），2023 年记录"),
        ("检查", "甲功五项，2025.9，TSH 2.1（参考 0.3–4.5）"),
    ]
    for i, (a, b) in enumerate(demo):
        if i % 2 == 0:
            d.rectangle([70, y, W - 70, y + 52], fill=(251, 248, 242))
        d.text((96, y + 14), a, font=f(22), fill=MUTED)
        d.text((300, y + 14), b, font=f(21), fill=TEXT)
        y += 52

    # 三、提示词
    y = head(y + 40, "三、字段提示词（照抄可用）")
    h = len(PROMPT) * 38 + 48
    d.rounded_rectangle([70, y, W - 70, y + h], radius=10, fill=INK)
    ty = y + 24
    for line in PROMPT:
        d.text((98, ty), line, font=f(20), fill=(233, 228, 218))
        ty += 38

    # 四、三条纪律
    y = head(y + h + 46, "四、三条纪律")
    for t in [
        "1. 先填字段，再压成一页；顺序反了会漏整行。",
        "2. 核的时候只盯剂量和频次两列，一列列往下看。",
        "3. 过敏史一定手写补上，写在诊断下面。",
    ]:
        d.text((92, y), t, font=f(22), fill=TEXT)
        y += 48

    d.rectangle([0, H - 190, W, H], fill=INK)
    d.text((70, H - 150), "TraeWork", font=f(34, True), fill=(246, 242, 234))
    d.text((70, H - 96), "一个人用 AI 干活的实测记录", font=f(23), fill=(178, 172, 162))
    d.text((70, H - 58), "回复「档案」领取 · 换医院前更新一次", font=f(21), fill=(150, 145, 136))

    img.save(os.path.join(OUT, "pack.png"))


cover()
compare()
pack()
print("ok", os.listdir(OUT))
