# -*- coding: utf-8 -*-
"""
把每个公国(d_)块内的「首府伯爵领」c_ 块移动到该公国所有 c_ 子块的第一位。

判定（基于父子关系，不用缩进数——中国区公国比其他地区多缩进一层）：
  - 公国   = key 以 d_ 开头、直接父块是 k_
  - 伯爵领 = key 以 c_ 开头、直接父块是 d_
  - 首府   = 公国块直接属性区里的 `capital = c_xxx`

用法：
  python _sort_duchy_capital_first.py          # 只读统计
  python _sort_duchy_capital_first.py --apply  # 实际写入（临时文件 + os.replace）
"""
import os
import re
import sys

PATH = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
    "common", "landed_titles", "00_landed_titles.txt",
)

APPLY = "--apply" in sys.argv

RE_BLOCK = re.compile(r"^([A-Za-z0-9_.\-]+)\s*=\s*\{$")
RE_CAPITAL = re.compile(r"^capital\s*=\s*(c_[A-Za-z0-9_\-]+)$")


def scan_blocks(lines):
    """返回 (key, start, end, indent, parent)，行号为 0 基。"""
    blocks = []
    stack = []  # (key, start, indent, parent)
    for i, line in enumerate(lines):
        s = line.strip()
        if not s or s.startswith("#"):
            continue
        o, c = s.count("{"), s.count("}")
        if o == 1 and c == 0:
            m = RE_BLOCK.match(s)
            if m:
                ind = len(line) - len(line.lstrip("\t"))
                parent = stack[-1][0] if stack else None
                stack.append((m.group(1), i, ind, parent))
                continue
        if c and o == 0:
            for _ in range(c):
                if stack:
                    key, start, ind, parent = stack.pop()
                    blocks.append((key, start, i, ind, parent))
    return blocks


def main():
    with open(PATH, "rb") as f:
        data = f.read()

    assert data[:3] == b"\xef\xbb\xbf", "预期 UTF-8 BOM"
    body = data[3:].decode("utf-8")
    assert body.count("\r\n") == body.count("\n"), "预期纯 CRLF"
    lines = body.split("\r\n")

    blocks = scan_blocks(lines)
    duchies = [b for b in blocks if b[0].startswith("d_") and b[4] and b[4].startswith("k_")]
    counties = [b for b in blocks if b[0].startswith("c_") and b[4] and b[4].startswith("d_")]
    counties.sort(key=lambda x: x[1])

    moves = []
    no_capital = []
    cap_missing = []
    already_first = []
    single = []
    empty = []

    for dkey, ds, de, dind, _ in duchies:
        children = [c for c in counties if c[1] > ds and c[2] < de and c[4] == dkey]
        if not children:
            empty.append(dkey)
            continue
        cap = None
        for i in range(ds + 1, de):
            if len(lines[i]) - len(lines[i].lstrip("\t")) != dind + 1:
                continue
            m = RE_CAPITAL.match(lines[i].strip())
            if m:
                cap = m.group(1)
                break
        if cap is None:
            no_capital.append(dkey)
            continue
        target = next((c for c in children if c[0] == cap), None)
        if target is None:
            cap_missing.append((dkey, cap))
            continue
        if len(children) == 1:
            single.append(dkey)
            continue
        first = children[0]
        if target[1] == first[1]:
            already_first.append(dkey)
            continue
        moves.append((dkey, first[1], target[1], target[2], cap))

    print("公国块总数            :", len(duchies))
    print("无 c_ 子块            :", len(empty), empty[:10])
    print("无 capital 字段       :", len(no_capital), no_capital[:10])
    print("capital 不在本块内    :", len(cap_missing))
    for dk, ck in cap_missing:
        print("    %-26s capital=%s" % (dk, ck))
    print("仅 1 个 c_ 块(无需动) :", len(single))
    print("首府已在第一位        :", len(already_first))
    print("需要移动              :", len(moves))
    print("--- 前 10 条待移动 ---")
    for m in moves[:10]:
        print("  %-28s %s -> 第一位" % (m[0], m[4]))

    if not APPLY:
        print("\n[只读] 未写入。加 --apply 执行。")
        return

    if not moves:
        print("\n没有需要移动的块。")
        return

    new_lines = list(lines)
    for dkey, fs, ts, te, cap in sorted(moves, key=lambda x: x[1], reverse=True):
        new_lines[fs:te + 1] = new_lines[ts:te + 1] + new_lines[fs:ts]

    out = "\ufeff" + "\r\n".join(new_lines)
    assert len(out.split("\r\n")) == len(lines), "行数变化，异常"

    tmp = PATH + ".tmp_sortcap"
    with open(tmp, "wb") as f:
        f.write(out.encode("utf-8"))
    os.replace(tmp, PATH)
    print("\n已写入 %s（移动 %d 个公国）" % (PATH, len(moves)))


if __name__ == "__main__":
    main()
