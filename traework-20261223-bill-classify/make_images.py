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


COLS = ["通用 A", "表格 B", "结构化 C"]
ROWS = [
    ("全年支出", ["9.2 万（差 6000）", "8.6 万（准）", "8.58 万（差 200）"], [ACCENT, GREEN, ACCENT]),
    ("品类数量", ["8 类", "4 类", "11 类"], [TEXT, ACCENT, GREEN]),
    ("「其他」占比", ["18%", "31%", "9%"], [TEXT, ACCENT, GREEN]),
    ("主要问题", ["还款当消费", "分类太粗", "退款未冲抵"], [ACCENT, ACCENT, ACCENT]),
]


# ---------------- 封面 ----------------
def cover():
    W, H = 1080, 460
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, 10], fill=ACCENT)
    d.rectangle([0, H - 10, W, H], fill=INK)

    d.text((72, 62), "一个人用 AI 干活 · 实测第 22 篇", font=f(24), fill=MUTED)

    y = 118
    for line in ["同一份 1 年账单，3 个 AI 算", "支出差了 6000 块"]:
        d.text((72, y), line, font=f(50, True), fill=INK)
        y += 80

    d.rectangle([72, 320, 302, 326], fill=ACCENT)
    d.text((72, 350), "2147 笔 · 清洗后 1836 笔 · 11 个品类", font=f(24), fill=TEXT)

    d.ellipse([884, 66, 1022, 204], outline=ACCENT, width=4)
    t1, f1 = "6000", f(38, True)
    d.text((953 - d.textlength(t1, font=f1) / 2, 100), t1, font=f1, fill=ACCENT)
    t2, f2 = "元之差", f(20)
    d.text((953 - d.textlength(t2, font=f2) / 2, 156), t2, font=f2, fill=ACCENT)

    img.save(os.path.join(OUT, "cover.png"))


# ---------------- 对比图 ----------------
def compare():
    W = 1080
    top = 232
    row_h = 112
    H = top + row_h * len(ROWS) + 80
    img = Image.new("RGB", (W, H), CARD)
    d = ImageDraw.Draw(img)

    d.rectangle([0, 0, W, 8], fill=ACCENT)
    d.text((60, 48), "同一份账单，三个答案", font=f(38, True), fill=INK)
    d.text((60, 104), "标准答案 8.6 万（我自己用表格算的）· 1836 笔 · 同一句提问", font=f(21), fill=MUTED)

    x0, lab_w, cw = 60, 210, 250

    def cx(i):
        return x0 + lab_w + cw * i

    d.text((x0 + 6, 178), "看什么", font=f(23, True), fill=TEXT)
    for i, c in enumerate(COLS):
        d.text((cx(i) + cw / 2 - d.textlength(c, font=f(23, True)) / 2, 178), c, font=f(23, True), fill=TEXT)
    d.rectangle([x0, 218, x0 + lab_w + cw * 3, 220], fill=LINE)

    y = top
    for i, (name, vals, colors) in enumerate(ROWS):
        if i % 2 == 1:
            d.rectangle([x0, y - 14, x0 + lab_w + cw * 3, y + row_h - 16], fill=(251, 248, 242))
        d.text((x0 + 6, y + 20), name, font=f(23), fill=MUTED)
        for j, (v, c) in enumerate(zip(vals, colors)):
            font = f(21, True) if c in (ACCENT, GREEN) else f(23, True)
            d.text((cx(j) + cw / 2 - d.textlength(v, font=font) / 2, y + 20), v, font=font, fill=c)
        d.rectangle([x0, y + row_h - 18, x0 + lab_w + cw * 3, y + row_h - 17], fill=(238, 232, 221))
        y += row_h

    y += 10
    d.text((x0 + 6, y), "总额最准的 B，其实最不能用——它的「其他」占了三成。", font=f(23, True), fill=TEXT)

    img.save(os.path.join(OUT, "compare.png"))


# ---------------- 资料包长图 ----------------
CATS = [
    ("餐饮", "堂食、外卖、咖啡、便利店"),
    ("买菜", "超市、生鲜、菜市场"),
    ("交通", "地铁、公交、打车、加油"),
    ("居住", "房租、物业、水电燃气"),
    ("医疗", "挂号、药品、检查"),
    ("日用", "纸品、清洁、小家电"),
    ("服饰", "衣服、鞋、配饰"),
    ("娱乐", "电影、会员、游戏"),
    ("学习", "书、课程、工具订阅"),
    ("人情", "红包、礼物、随礼"),
    ("其他", "判不准的都放这里，逐笔复核"),
]

CLEAN = ["还款", "转账", "退款", "红包", "管理费用（申赎）", "分期手续费"]

PROMPT = [
    "下面是我一年的账单 CSV（已剔除还款、转账、",
    "退款、红包）。",
    "",
    "第一步：只做分类，不改金额。品类只能从这 11 个",
    "里选：餐饮、买菜、交通、居住、医疗、日用、服饰、",
    "娱乐、学习、人情、其他。判不准就选「其他」，",
    "不要编新品类。",
    "",
    "第二步：输出三张表——①各品类合计与占比；",
    "②「其他」里的每一笔及金额；③金额 Top 10 商户",
    "及所属品类。",
    "",
    "第三步：指出分类可能有争议的 5 笔，说明理由。",
    "",
    "规则：不合并记录，退款不算支出，合计必须等于",
    "我给的总额。",
]


def pack():
    W = 1080
    H = 2560
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    d.rectangle([0, 0, W, 12], fill=ACCENT)
    d.text((70, 74), "公众号「TraeWork」· 回复「账单」领取", font=f(22), fill=MUTED)
    d.text((70, 124), "11 品类表", font=f(50, True), fill=INK)
    d.text((70, 194), "+ 分类提示词", font=f(50, True), fill=ACCENT)
    draw_par(d, (70, 292), "清洗、写死品类、核三个数，再谈省钱。", f(25), TEXT, W - 140, 40)

    def head(y, txt):
        d.rectangle([70, y, 76, y + 36], fill=ACCENT)
        d.text((92, y), txt, font=f(33, True), fill=INK)
        return y + 64

    # 一、清洗
    y = head(396, "一、先删这六类")
    cy = y
    for i, t in enumerate(CLEAN):
        col = i % 3
        row = i // 3
        x = 92 + col * 320
        yy = cy + row * 46
        d.text((x, yy), "×  " + t, font=f(22), fill=TEXT)
    y = cy + 2 * 46 + 20
    d.text((92, y), "删完把总数抄下来，后面所有答案都对着这个数比。", font=f(20), fill=MUTED)

    # 二、11 品类
    y = head(y + 62, "二、11 个品类（写死，不许新增）")
    d.rectangle([70, y, W - 70, y + 50], fill=(232, 225, 213))
    d.text((96, y + 12), "品类", font=f(21, True), fill=INK)
    d.text((330, y + 12), "包含什么", font=f(21, True), fill=INK)
    y += 50
    for i, (a, b) in enumerate(CATS):
        if i % 2 == 0:
            d.rectangle([70, y, W - 70, y + 46], fill=(251, 248, 242))
        d.text((96, y + 11), a, font=f(21), fill=TEXT)
        d.text((330, y + 11), b, font=f(21), fill=(96, 92, 86))
        y += 46

    # 三、提示词
    y = head(y + 40, "三、提示词（照抄可用）")
    h = len(PROMPT) * 38 + 48
    d.rounded_rectangle([70, y, W - 70, y + h], radius=10, fill=INK)
    ty = y + 24
    for line in PROMPT:
        d.text((98, ty), line, font=f(20), fill=(233, 228, 218))
        ty += 38

    # 四、核三个数
    y = head(y + h + 46, "四、只看三个数")
    for t in [
        "1. 总额：和你抄下来的数一致吗。",
        "2. 最大单类占比：和你直觉一致吗。",
        "3. 「其他」占比：超过 15% 就让它逐笔列出来。",
    ]:
        d.text((92, y), t, font=f(22), fill=TEXT)
        y += 48

    d.rectangle([0, H - 190, W, H], fill=INK)
    d.text((70, H - 150), "TraeWork", font=f(34, True), fill=(246, 242, 234))
    d.text((70, H - 96), "一个人用 AI 干活的实测记录", font=f(23), fill=(178, 172, 162))
    d.text((70, H - 58), "回复「账单」领取 · 先清洗，再分类", font=f(21), fill=(150, 145, 136))

    img.save(os.path.join(OUT, "pack.png"))


cover()
compare()
pack()
print("ok", os.listdir(OUT))
