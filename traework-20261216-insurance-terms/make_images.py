# -*- coding: utf-8 -*-
"""生成封面、对比配图、资料包长图"""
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

    d.text((72, 62), "一个人用 AI 干活 · 实测第 15 篇", font=f(24), fill=MUTED)

    y = 120
    for line in ["同一份 32 页保险条款", "3 个 AI 漏了 5 个免责项"]:
        d.text((72, y), line, font=f(58, True), fill=INK)
        y += 82

    d.rectangle([72, 322, 302, 328], fill=ACCENT)
    d.text((72, 352), "免责 9 项逐条对 · 5 个场景实测 · 可直接复制的提示词", font=f(26), fill=TEXT)

    d.ellipse([884, 66, 1022, 204], outline=ACCENT, width=4)
    d.text((916, 92), "32", font=f(58, True), fill=ACCENT)
    d.text((944, 162), "页", font=f(22), fill=ACCENT)

    img.save(os.path.join(OUT, "cover.png"))


# ---------------- 对比图 ----------------
ITEMS = [
    ("既往症", 0, 1, 1),
    ("等待期 90 天", 0, 1, 1),
    ("私立医院", 0, 1, 1),
    ("院外购药", 0, 1, 1),
    ("康复治疗", 0, 0, 1),
    ("中医理疗", 1, 1, 0),
    ("整形美容", 1, 1, 1),
    ("高风险运动", 1, 1, 1),
    ("酒驾", 1, 1, 1),
]


def compare():
    W = 1080
    left, right = 60, W - 60
    head_h = 250
    row_h = 62
    tail_h = 118
    H = head_h + row_h * len(ITEMS) + tail_h
    img = Image.new("RGB", (W, H), CARD)
    d = ImageDraw.Draw(img)

    d.rectangle([0, 0, W, 8], fill=ACCENT)
    d.text((left, 54), "9 个免责项，谁漏了", font=f(46, True), fill=INK)
    d.text((left, 118), "同一份 32 页医疗险条款 · 同一组问题 · 只数漏项", font=f(24), fill=MUTED)

    col_x = [left + 40, 620, 760, 900]
    labels = ["免责项", "通用 A", "通用 B", "垂类 AI"]
    for x, lb in zip(col_x, labels):
        w = d.textlength(lb, font=f(24, True))
        d.text((x if x == col_x[0] else x - w / 2, 192), lb, font=f(24, True), fill=TEXT)
    d.rectangle([left, 236, right, 238], fill=LINE)

    y = head_h
    for name, a, b, c in ITEMS:
        d.text((col_x[0], y + 16), name, font=f(26), fill=TEXT)
        for x, v in zip(col_x[1:], (a, b, c)):
            if v:
                d.text((x - 10, y + 14), "✓", font=f(30, True), fill=(70, 120, 90))
            else:
                d.text((x - 12, y + 14), "×", font=f(34, True), fill=ACCENT)
        d.rectangle([left, y + row_h - 2, right, y + row_h - 1], fill=(238, 232, 221))
        y += row_h

    y += 26
    for txt, fill in [
        ("漏项： 通用 A  5 个   /   通用 B  3 个   /   垂类 AI  1 个", TEXT),
        ("✓ = 提到了   × = 完全没提", MUTED),
    ]:
        d.text((left, y), txt, font=f(24, True) if fill == TEXT else f(22), fill=fill)
        y += 46

    img.save(os.path.join(OUT, "compare.png"))


# ---------------- 资料包长图 ----------------
def pack():
    W = 1080
    H = 2750
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    d.rectangle([0, 0, W, 12], fill=ACCENT)
    d.text((70, 76), "公众号「TraeWork」· 回复「条款」领取", font=f(22), fill=MUTED)
    y = 128
    d.text((70, y), "医疗险条款解读", font=f(52, True), fill=INK)
    y += 76
    d.text((70, y), "资料包", font=f(52, True), fill=ACCENT)
    y += 100
    y = draw_par(d, (70, y), "9 项免责清单 + 解读提示词 + 5 个场景测试表，照着自己的保单填一遍。", f(25), TEXT, W - 140, 40)

    # 区块一：9 项免责
    y = 470
    d.rectangle([70, y, 76, y + 36], fill=ACCENT)
    d.text((92, y), "一、9 项免责 / 限制清单", font=f(34, True), fill=INK)
    y += 62

    tips = [
        ("1  既往症", "投保前已有的病、体检异常，通常不赔。"),
        ("2  等待期 90 天", "保单生效后 90 天内出险，不赔。"),
        ("3  私立医院", "多数产品只认二级及以上公立医院普通部。"),
        ("4  院外购药", "住院期间外购的药，要看有没有写进责任。"),
        ("5  康复治疗", "康复、理疗、疗养类，多数列为免责。"),
        ("6  中医理疗", "针灸、推拿、拔罐，常藏在免责最后一行。"),
        ("7  整形美容", "含整形、美容、矫形目的的治疗。"),
        ("8  高风险运动", "潜水、攀岩、跳伞、赛车等。"),
        ("9  酒驾 / 无证", "违法驾驶导致的事故。"),
    ]
    for t, s in tips:
        d.text((92, y), t, font=f(27, True), fill=TEXT)
        d.text((330, y + 2), s, font=f(23), fill=(96, 92, 86))
        y += 52
        d.rectangle([92, y - 12, W - 92, y - 11], fill=(232, 225, 213))

    # 区块二：提示词
    y = 1058
    d.rectangle([70, y, 76, y + 36], fill=ACCENT)
    d.text((92, y), "二、可直接复制的提示词", font=f(34, True), fill=INK)
    y += 66
    box = [
        "你是一个保险条款解读助手。下面是一份医疗险条款。",
        "",
        "请输出三张表：",
        "1. 赔什么：项目、条件、限额、条款号；",
        "2. 不赔什么：免责项、原文摘录、条款号、",
        "   最容易误解的点；",
        "3. 场景测试：我给的场景逐条判断能不能赔，",
        "   引用条款号。",
        "",
        "规则：",
        "1. 每条必须引用条款号和原文，不要只写结论；",
        "2. 不确定就写「需确认」，不要猜；",
        "3. 不要推荐产品，不要写「建议购买」；",
        "4. 免责项要列全，不要只列最常见的 3 条。",
    ]
    box_h = len(box) * 44 + 56
    d.rounded_rectangle([70, y, W - 70, y + box_h], fill=INK, radius=10)
    ty = y + 28
    for line in box:
        d.text((98, ty), line, font=f(23), fill=(233, 228, 218))
        ty += 44

    # 区块三：场景表
    y += box_h + 70
    d.rectangle([70, y, 76, y + 36], fill=ACCENT)
    d.text((92, y), "三、5 个场景测试表", font=f(34, True), fill=INK)
    y += 68

    d.rectangle([70, y, W - 70, y + 54], fill=(232, 225, 213))
    hx = [96, 380, 720]
    for x, t in zip(hx, ["场景", "结论", "依据"]):
        d.text((x, y + 14), t, font=f(23, True), fill=INK)
    y += 54

    rows = [
        ("普通住院", "按比例赔", "免赔 1 万 + 社保内"),
        ("门诊手术", "多数不赔", "限住院责任"),
        ("靶向药", "看目录", "院内 / 院外分开算"),
        ("体检异常后住院", "不赔", "既往症"),
        ("异地就医", "看备案", "未备案降比例"),
    ]
    for i, (a, b, c) in enumerate(rows):
        if i % 2 == 0:
            d.rectangle([70, y, W - 70, y + 56], fill=(251, 248, 242))
        d.text((96, y + 15), a, font=f(23), fill=TEXT)
        d.text((380, y + 15), b, font=f(23, True), fill=ACCENT)
        d.text((720, y + 15), c, font=f(22), fill=(96, 92, 86))
        y += 56

    # 区块四：三句必问
    y += 70
    d.rectangle([70, y, 76, y + 36], fill=ACCENT)
    d.text((92, y), "四、必须问业务员的三句", font=f(34, True), fill=INK)
    y += 66
    for t in ["1. 既往症怎么算？体检异常要不要告知？",
              "2. 续保要不要重新审核？",
              "3. 院外购药报不报？报多少？"]:
        d.text((92, y), t, font=f(26), fill=TEXT)
        y += 50

    # 底部
    d.rectangle([0, H - 190, W, H], fill=INK)
    d.text((70, H - 150), "TraeWork", font=f(34, True), fill=(246, 242, 234))
    d.text((70, H - 96), "一个人用 AI 干活的实测记录", font=f(23), fill=(178, 172, 162))
    d.text((70, H - 58), "回复「条款」领取 · 建议收藏后对着保单看", font=f(21), fill=(150, 145, 136))

    img.save(os.path.join(OUT, "pack.png"))


cover()
compare()
pack()
print("ok", os.listdir(OUT))
