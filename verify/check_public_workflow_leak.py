# -*- coding: utf-8 -*-
"""公开资料发布门禁：内部工作流程图文不得进入公开材料。

依据：统帅部 2026-12-07 裁定 —— 公开资料不得公布有关内部工作流程的任何图文信息。
判定：命中任一内部流程词即 FAIL（退出码 2），由 CI 卡点，不接受人工放行。

扫描范围＝站点自有内容（公开页面、公开文档、公开脚本）：
    datasets/**、devlog/**、verify/**、assets/**、根级 *.html 与 *.md、
    academy 顶层页面与 academy/faq/index.html
不在范围（教学正文与制度章程类公开材料，另由人工审查清单裁定）：
    academy/textbook/**、academy/docs/**、academy/governance/**、academy/sandbox/**、
    academy/open-lab/**、p0/**
"""
import io
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SELF = os.path.abspath(__file__)

SCOPE_DIRS = ("datasets", "devlog", "verify", "assets")
SCOPE_FILES = ("index.html", "README.md", "README_CN.md", "robots.txt", "sitemap.xml",
               "academy/index.html", "academy/faq/index.html")
TEXT_EXT = (".html", ".md", ".txt", ".json", ".py", ".cff", ".yml", ".yaml")

# 内部流程词表（高置信）：内部指令链、内部状态流转、内部审批链、内部处理动作
FORBIDDEN = [
    ("统帅部", "统帅" + "部"),
    ("总指挥部", "总指挥" + "部"),
    ("待回填", "待回" + "填"),
    ("待下发", "待下" + "发"),
    ("申请中", "申请" + "中"),
    ("版式稿", "版式" + "稿"),
    ("内部封存", "内部封" + "存"),
    ("封存版本", "封存版" + "本"),
    ("撤回公开", "撤回公" + "开"),
    ("一并挂出", "一并挂" + "出"),
    ("上线流程", "上线流" + "程"),
    ("脱敏审查状态", "脱敏审查状" + "态"),
    ("脱敏审查结论", "脱敏审查结" + "论"),
    ("待命清单", "待命清" + "单"),
    ("内部工作流程", "内部工作流" + "程"),
    ("内部流程", "内部流" + "程"),
    ("内部留存", "内部留" + "存"),
]


def scope_files():
    out = []
    for base, dirs, files in os.walk(ROOT):
        dirs[:] = [d for d in dirs if d not in {".git", "__pycache__", "node_modules"}]
        rel_dir = os.path.relpath(base, ROOT).replace(os.sep, "/")
        top = rel_dir.split("/")[0] if rel_dir != "." else ""
        in_scope_dir = top in SCOPE_DIRS
        for name in files:
            if not name.lower().endswith(TEXT_EXT):
                continue
            full = os.path.join(base, name)
            if os.path.abspath(full) == SELF:
                continue
            rel = os.path.relpath(full, ROOT).replace(os.sep, "/")
            if in_scope_dir or rel in SCOPE_FILES:
                out.append(rel)
    return sorted(out)


def main():
    hits = []
    for rel in scope_files():
        path = os.path.join(ROOT, rel.replace("/", os.sep))
        try:
            text = io.open(path, encoding="utf-8", errors="ignore").read()
        except OSError:
            continue
        for label, token in FORBIDDEN:
            for match in re.finditer(re.escape(token), text):
                line = text[: match.start()].count("\n") + 1
                hits.append((rel, line, label))
    print("PUBLIC_WORKFLOW_LEAK=" + ("PASS" if not hits else "FAIL"))
    print("SCANNED_FILES=" + str(len(scope_files())))
    print("ERRORS=" + str(len(hits)))
    for rel, line, label in hits[:40]:
        print("  INTERNAL_WORKFLOW_LEAK:%s:%d:%s" % (rel, line, label))
    return 0 if not hits else 2


if __name__ == "__main__":
    raise SystemExit(main())
