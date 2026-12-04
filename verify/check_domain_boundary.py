#!/usr/bin/env python3
"""品牌域名边界检查（发布 SOP 卡点）

依据船长 2026-12-04 裁定：
- sinosft.com 防御性封存：公开物料禁止引用该域名（商标混淆风险）
- sinoshop.com 仅保留：公开物料禁止绑定或引用为生产地址
- 主站 open.sinoshop.org 为唯一对外开源入口

脚本判定，不手写 PASS。命中即 exit 1，阻断发布。
"""
import io
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FORBIDDEN = ("sinosft.com", "sinoshop.com")
SKIP_DIRS = {".git", "node_modules", "_archive", "__pycache__", "dist"}
# dist/ 为本地就绪快照（已 gitignore，非发布源），其内脚本副本含域名字符串属自检样本，不计入公开物料命中
TEXT_EXT = {".html", ".md", ".txt", ".json", ".yaml", ".yml", ".js", ".py", ".css"}


def scan():
    hits = []
    for dp, dn, fn in os.walk(ROOT):
        dn[:] = [d for d in dn if d not in SKIP_DIRS]
        for f in fn:
            if os.path.splitext(f)[1].lower() not in TEXT_EXT:
                continue
            if os.path.abspath(os.path.join(dp, f)) == os.path.abspath(__file__):
                continue  # 本脚本自身含域名字符串，跳过
            p = os.path.join(dp, f)
            try:
                text = io.open(p, encoding="utf-8", errors="ignore").read()
            except OSError:
                continue
            for bad in FORBIDDEN:
                if bad in text.lower():
                    hits.append((os.path.relpath(p, ROOT).replace("\\", "/"), bad))
    return hits


def main():
    hits = scan()
    if hits:
        print("DOMAIN_BOUNDARY: FAIL")
        for path, bad in hits:
            print(f"  [HIT] {path} -> {bad}")
        print("公开物料禁止出现上述域名引用（品牌隔离 SOP）。")
        return 1
    print("DOMAIN_BOUNDARY: PASS —— 0 forbidden domain references")
    return 0


if __name__ == "__main__":
    sys.exit(main())
