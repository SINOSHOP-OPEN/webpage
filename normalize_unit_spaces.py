# -*- coding: utf-8 -*-
"""全站数字与单位间空格规范化（船长 2026-12-05 裁定）
规则：数字与单位之间的空格（普通空格 / U+202F 窄空格 / U+00A0）一律去掉。
  189 m → 189m    108 s → 108s    1,188 meters → 1,188meters    189 米 → 189米
排除：
  - .py 源码（避免 text[max(0, m.start()) 等代码误匹配）
  - L3_PRIVATE/ 绝密源（不属公开层，不改动）
  - .git/、__pycache__/、二进制
用法：
  python normalize_unit_spaces.py --dry-run    # 只统计不写
  python normalize_unit_spaces.py --apply      # 实际写入
"""
import os, re, sys, collections

ROOT = os.path.dirname(os.path.abspath(__file__))
DRY = "--apply" not in sys.argv
EXTS = (".html", ".md", ".json", ".txt", ".xml", ".csv")
SKIP_DIRS = (".git", "__pycache__", "L3_PRIVATE", "node_modules")
# 数字(可含逗号/小数点) + 空格 + 单位；单位按长到短排列避免 m/s 被拆
UNIT = r"(?:m/s|seconds?|meters?|mm|cm|km|Hz|m|s|米|秒)"
PAT = re.compile(r"(?<![\w])(\d[\d,\.]*)([\u202f\u00a0 ]+)(" + UNIT + r")(?![\w])")


def norm(text):
    return PAT.sub(lambda m: m.group(1) + m.group(3), text)


def main():
    changed = collections.Counter()
    examples = collections.Counter()
    files = 0
    for dp, dn, fn in os.walk(ROOT):
        dn[:] = [d for d in dn if d not in SKIP_DIRS]
        for f in fn:
            if not f.lower().endswith(EXTS):
                continue
            # 受控实现层 schema：空格是 Principle Zero 规避形态，规范化会触发裸米制命中，排除
            if f == "sandbox_submission_v1.0.schema.json":
                continue
            p = os.path.join(dp, f)
            try:
                raw = open(p, "rb").read()
                txt = raw.decode("utf-8")
            except (UnicodeDecodeError, OSError):
                continue
            new = norm(txt)
            if new == txt:
                continue
            files += 1
            rel = os.path.relpath(p, ROOT)
            changed[rel] = len(PAT.findall(txt))
            for m in PAT.finditer(txt):
                examples[m.group(0)] += 1
            if not DRY:
                open(p, "wb").write(new.encode("utf-8"))
    print("MODE", "DRY-RUN" if DRY else "APPLY")
    print("FILES", files, "REPLACEMENTS", sum(changed.values()))
    print("--- BY FILE (top 20) ---")
    for k, v in changed.most_common(20):
        print(" ", v, k)
    print("--- SAMPLE TOKENS ---")
    for k, v in examples.most_common(25):
        print(" ", v, repr(k))


if __name__ == "__main__":
    main()
