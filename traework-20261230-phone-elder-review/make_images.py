# -*- coding: utf-8 -*-
"""生成封面、两次选购对比图、资料包长图"""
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


ROWS = [
    ("候选型号", "14 个", "8 个"),
    ("参数能砍掉", "11 个（79%）", "2 个（25%）"),
    ("到店", "1 次，55 分钟", "2 次，3 小时"),
    ("退货", "0", "1 台"),
    ("总耗时", "2 小时 10 分", "5 天"),
]


# ---------------- 封面 ----------------
def cover():
    W, H = 1080, 460
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, 10], fill=ACCENT)
    d.rectangle([0, H - 10, W, H], fill=INK)

    d.text((72, 62), "一个人用 AI 干活 · 实测第 28 篇", font=f(24), fill=MUTED)

    y = 118
    for line in ["同一套选购法用两次", "冰箱 2 小时，手机拖 5 天"]:
        d.text((72, y), line, font=f(48, True), fill=INK)
        y += 78

    d.rectangle([72, 320, 302, 326], fill=ACCENT)
    d.text((72, 350), "参数砍掉 79% vs 25% · 中间差一个「能量化吗」", font=f(23), fill=TEXT)

    d.ellipse([884, 66, 1022, 204], outline=ACCENT, width=4)
    t1, f1 = "1 台", f(36, True)
    d.text((953 - d.textlength(t1, font=f1) / 2, 100), t1, font=f1, fill=ACCENT)
    t2, f2 = "退货", f(20)
    d.text((953 - d.textlength(t2, font=f2) / 2, 152), t2, font=f2, fill=ACCENT)

    img.save(os.path.join(OUT, "cover.png"))


# ---------------- 对比图 ----------------
def compare():
    W = 1080
    top = 250
    row_h = 88
    H = top + row_h * len(ROWS) + 140
    img = Image.new("RGB", (W, H), CARD)
    d = ImageDraw.Draw(img)

    d.rectangle([0, 0, W, 8], fill=ACCENT)
    d.text((60, 46), "同一套方法，两次结果", font=f(38, True), fill=INK)
    d.text((60, 104), "同一张提示词模板，只换了开头那行硬约束", font=f(21), fill=MUTED)

    x0, cw = 60, 330
    d.text((x0 + 6, 186), "看什么", font=f(23, True), fill=TEXT)
    for i, t in enumerate(["换冰箱", "给爸妈挑手机"]):
        x = x0 + cw + 200 + i * 290
        d.text((x, 186), t, font=f(23, True), fill=TEXT)
    d.rectangle([x0, 226, W - 60, 228], fill=LINE)

    y = top
    for i, (name, a, b) in enumerate(ROWS):
        if i % 2 == 1:
            d.rectangle([x0, y - 12, W - 60, y + row_h - 14], fill=(251, 248, 242))
        d.text((x0 + 6, y + 6), name, font=f(22), fill=MUTED)
        d.text((x0 + cw + 200, y + 4), a, font=f(23, True), fill=GREEN)
        d.text((x0 + cw + 490, y + 4), b, font=f(23, True), fill=ACCENT)
        d.rectangle([x0, y + row_h - 14, W - 60, y + row_h - 13], fill=(238, 232, 221))
        y += row_h

    y += 16
    d.text((x0 + 6, y), "差的那 54 个百分点，就是「能不能量」的差别。", font=f(23, True), fill=TEXT)

    img.save(os.path.join(OUT, "compare.png"))


# ---------------- 资料包长图 ----------------
CHECKS = [
    ("把字体调到最大", "消息时间、设置按钮是否被挤出屏幕"),
    ("单手举 3 分钟", "手腕是否要换手、机器是否打滑"),
    ("来一个电话", "姓名和号码能否一眼看清"),
    ("在嘈杂处接听", "听筒音量能否听清对方"),
    ("连点三下首页", "是否有广告弹窗挡住操作"),
    ("放大后打开微信", "一屏能看到几条消息"),
    ("打开相机拍一张", "按钮是否够大、是否误触"),
    ("调到静音再恢复", "是否两步内能找回声音"),
    ("通电看一会儿视频", "是否发热、是否卡顿"),
    ("让长辈自己操作一次", "需不需要你在旁提示"),
]

PROMPT = [
    "使用手机的人：68 岁，老花，用右手，日常只做三件事",
    "——接电话、看微信、和家人视频。预算 2000 元以内。",
    "",
    "不要推荐型号。请给我一张「到店试机清单」，10 条",
    "以内，每条都是我可以当场做的一个动作，并写明",
    "「看到什么算不合格」。",
    "",
    "重点覆盖：字体调到最大后界面是否被挤、单手举",
    "10 分钟是否吃力、来电时姓名和号码是否一眼可见、",
    "误触少不少、声音在嘈杂环境能不能听清、设置能",
    "不能两步内调回默认。",
    "",
    "规则：只写可以当场验证的动作，不许写「支持 XX",
    "功能」这类规格描述。",
]


def pack():
    W = 1080
    H = 2500
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    d.rectangle([0, 0, W, 12], fill=ACCENT)
    d.text((70, 74), "公众号「TraeWork」· 回复「适老」领取", font=f(22), fill=MUTED)
    d.text((70, 124), "10 条试机清单", font=f(50, True), fill=INK)
    d.text((70, 194), "+ 到店提示词", font=f(50, True), fill=ACCENT)
    draw_par(d, (70, 292), "参数只写「有的」，试机才能看见「缺的」。", f(25), TEXT, W - 140, 40)

    def head(y, txt):
        d.rectangle([70, y, 76, y + 36], fill=ACCENT)
        d.text((92, y), txt, font=f(33, True), fill=INK)
        return y + 64

    # 一、10 条
    y = head(400, "一、到店做这 10 个动作")
    d.rectangle([70, y, W - 70, y + 48], fill=(232, 225, 213))
    d.text((96, y + 11), "动作", font=f(20, True), fill=INK)
    d.text((470, y + 11), "看到什么算不合格", font=f(20, True), fill=INK)
    y += 48
    for i, (a, b) in enumerate(CHECKS):
        if i % 2 == 0:
            d.rectangle([70, y, W - 70, y + 52], fill=(251, 248, 242))
        d.text((96, y + 6), "%02d" % (i + 1), font=f(19), fill=MUTED)
        d.text((140, y + 4), a, font=f(21), fill=TEXT)
        for j, ln in enumerate(wrap(d, b, f(20), 520)):
            d.text((470, y + 3 + j * 26), ln, font=f(20), fill=(96, 92, 86))
        y += 52 if len(wrap(d, b, f(20), 520)) == 1 else 62

    # 二、提示词
    y = head(y + 24, "二、提示词（照抄可用）")
    h = len(PROMPT) * 38 + 48
    d.rounded_rectangle([70, y, W - 70, y + h], radius=10, fill=INK)
    ty = y + 24
    for line in PROMPT:
        d.text((98, ty), line, font=f(20), fill=(233, 228, 218))
        ty += 38

    # 三、三条
    y = head(y + h + 46, "三、三条纪律")
    for t in [
        "1. 字体必须调到最大再试，别用默认字号。",
        "2. 让人自己操作一遍，要提示就说明不合格。",
        "3. 退货政策当场问清，卡顿这类问题回家才发现。",
    ]:
        d.text((92, y), t, font=f(22), fill=TEXT)
        y += 48

    d.rectangle([0, H - 190, W, H], fill=INK)
    d.text((70, H - 150), "TraeWork", font=f(34, True), fill=(246, 242, 234))
    d.text((70, H - 96), "一个人用 AI 干活的实测记录", font=f(23), fill=(178, 172, 162))
    d.text((70, H - 58), "回复「适老」领取 · 带到店里，一条条做", font=f(21), fill=(150, 145, 136))

    img.save(os.path.join(OUT, "pack.png"))


cover()
compare()
pack()
print("ok", os.listdir(OUT))
