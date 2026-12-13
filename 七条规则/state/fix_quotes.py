# 卷一（第1—40章）英文直引号 " 统一为中文弯引号
# 规则：统计每个文件中 " 的出现次数；偶数则按出现顺序交替替换为 “ 和 ”；奇数跳过并报告
import sys

FILES = ["/workspace/七条规则.md"] + [
    f"/workspace/七条规则/chapters/ch-{i:03d}.md" for i in range(6, 41)
]

odd_files = []
converted = []

for path in FILES:
    with open(path, encoding="utf-8") as f:
        text = f.read()
    n = text.count('"')
    if n == 0:
        continue
    if n % 2 != 0:
        odd_files.append((path, n))
        continue
    out = []
    open_next = True
    for ch in text:
        if ch == '"':
            out.append("\u201c" if open_next else "\u201d")
            open_next = not open_next
        else:
            out.append(ch)
    with open(path, "w", encoding="utf-8") as f:
        f.write("".join(out))
    converted.append((path, n))

print(f"converted={len(converted)} files, total_quotes={sum(n for _, n in converted)}")
for p, n in converted:
    print(f"  OK  {p}  {n}")
print(f"skipped_odd={len(odd_files)}")
for p, n in odd_files:
    print(f"  ODD {p}  {n}")
