# 合成《七条规则》全本：第1—5章（七条规则.md）+ 第6—120章（chapters/ch-XXX.md）
# 清洗规则：删纯 --- 行；# 标题行转纯文本章题行（仅保留"第X章 标题"，其余#行视为脚手架删除）；
# 删除所有 **；删除（第X章完）行；章间空行分隔；卷标插在第1/41/81章前；UTF-8-BOM 输出。
import re

BASE = "/workspace/七条规则"
OUT = "/workspace/七条规则_全本.txt"

CN = "一二三四五六七八九十百零〇0-9"
RE_CH_TITLE = re.compile(r"^第[" + CN + r"]+章")
RE_CH_END = re.compile(r"^（第[" + CN + r"]+章完）$")

VOLS = {1: "【卷一·规则降临】", 41: "【卷二·另一个我】", 81: "【卷三·第七日】"}


def clean(text):
    out = []
    for line in text.split("\n"):
        s = line.strip()
        if s == "---":
            continue
        if s.startswith("#"):
            title = s.lstrip("#").strip()
            if RE_CH_TITLE.match(title):
                out.append(title)
            continue
        if RE_CH_END.match(s):
            continue
        out.append(line.replace("**", ""))
    merged = "\n".join(out)
    merged = re.sub(r"\n{3,}", "\n\n", merged)
    return merged.strip()


chapters = {}

main = open("/workspace/七条规则.md", encoding="utf-8").read()
parts = re.split(r"(?m)^## (第[一二三四五]章[^\n]*)$", main)
assert len(parts) == 11, f"main split parts = {len(parts)}"
for i in range(5):
    title = parts[1 + 2 * i].strip()
    chapters[i + 1] = (title + "\n\n" + clean(parts[2 + 2 * i])).strip()

for n in range(6, 121):
    text = open(f"{BASE}/chapters/ch-{n:03d}.md", encoding="utf-8").read()
    chapters[n] = clean(text)

pieces = ["七条规则\n\n悬疑灵异·都市怪谈流\n\n全书 120 章 · 三卷"]
for n in range(1, 121):
    if n in VOLS:
        pieces.append(
            f"\n\n\n========================================\n{VOLS[n]}\n========================================\n\n"
            + chapters[n]
        )
    else:
        pieces.append("\n\n" + chapters[n])

full = "".join(pieces) + "\n"
with open(OUT, "w", encoding="utf-8-sig") as f:
    f.write(full)

print("written:", OUT)
print("chapters:", len(chapters))
print("no-space chars:", len(re.sub(r"\s", "", full)))
