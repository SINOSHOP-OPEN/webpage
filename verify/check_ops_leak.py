#!/usr/bin/env python3
"""运维操作细节泄露检查（公开仓库 CI 卡点）

背景：2026-12-04 曾误将完整 disaster-recovery 运维预案推入公开仓库，
暴露 DNS 双记录 / 切换步骤 / 高危审批 / 演练留痕等内部操作细节。
本脚本把这些红线固化为脚本判定：公开仓库不得出现运维操作层敏感词。

判定口径：
- 只扫公开仓库实际发布文件（排除 .git / node_modules / dist / _archive）；
- 命中即 exit 1，阻断发布；
- 完整运维预案只允许存于私有库（_private/），不在本仓库范围内。

用法：python verify/check_ops_leak.py
"""
import io
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKIP_DIRS = {".git", "node_modules", "dist", "_archive", "__pycache__"}
TEXT_EXT = {".html", ".md", ".txt", ".json", ".yaml", ".yml", ".js", ".py", ".css"}
# 本地就绪快照清单（已 gitignore，非公开发布物）
SKIP_FILES = {"DIST_READY_MANIFEST_20261204.md"}

# 内部运维操作层敏感词（对读者无收益，泄露提供攻击路径）
# 只锁定中文运维文档特有的操作标注，避免 CSS 类名 .ttl / 英文 proxied paths 等误报
OPS_TERMS = (
    r"(橙云|灰云)[^。\n]{0,12}Proxied",   # "Proxied（橙云）"式状态标注
    r"\bDNS[- ]only\b", r"\bCNAME\b",     # DNS 记录类型
    r"双人确认", r"高危操作", r"运维主责", r"备责", r"快照保留",
    r"DevLog留痕", r"DNS Check in Progress",
    r"185\.199", r"104\.21", r"172\.67",  # 源站/代理 IP 段
)
# 注："演练"在治理文档中为"仿真提交演练"，非运维切换演练，不列为敏感词


def _compile():
    return [(term, re.compile(term, re.IGNORECASE)) for term in OPS_TERMS]


def scan():
    hits = []
    compiled = _compile()
    for dp, dn, fn in os.walk(ROOT):
        dn[:] = [d for d in dn if d not in SKIP_DIRS]
        for f in fn:
            if f in SKIP_FILES or os.path.splitext(f)[1].lower() not in TEXT_EXT:
                continue
            p = os.path.join(dp, f)
            # 本脚本自身含敏感词样本，跳过
            if os.path.abspath(p) == os.path.abspath(__file__):
                continue
            try:
                text = io.open(p, encoding="utf-8", errors="ignore").read()
            except OSError:
                continue
            for term, rx in compiled:
                m = rx.search(text)
                if m:
                    ctx = text[max(0, m.start() - 25):m.end() + 25].replace("\n", " ")
                    hits.append((os.path.relpath(p, ROOT).replace("\\", "/"), term, ctx))
    return hits


def main():
    hits = scan()
    if hits:
        print("OPS_LEAK_CHECK: FAIL")
        for path, bad, ctx in hits:
            print(f"  [HIT] {path} -> {bad} | ctx: {ctx}")
        print("公开仓库禁止出现运维操作层细节（完整预案仅存私有库）。")
        return 1
    print("OPS_LEAK_CHECK: PASS —— 0 operational detail leaks")
    return 0


if __name__ == "__main__":
    sys.exit(main())
