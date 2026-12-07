#!/usr/bin/env python3
"""单源多子域名路由结构检查（公开仓库 CI 卡点）

依据《多子域名站点规划（DNS已就位）》：
- 一套 Pages 源，按子域名路由到 sft / port / ship / tide 子目录；
- ou 只做跳转，不建独立目录；
- 每个页面 canonical 自指，站点导航覆盖全站；
- 五域各自 robots.txt / sitemap.xml 可用；
- 页面不出现已废弃的同源镜像入口。

用法：python verify/check_subdomain_layout.py
"""
import io
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SUBDOMAINS = ("sft", "port", "ship", "tide")
SKIP_DIRS = {".git", "node_modules", "dist", "_archive", "__pycache__"}
TEXT_EXT = {".html", ".md", ".txt", ".json", ".yaml", ".yml", ".js", ".py", ".css", ".xml"}
NAV_MARK = 'data-site-nav="domains-v1"'
CSS_HREF = "/assets/site-shell.css"
DEPRECATED_MIRROR = "open-gh.sinoshop.org"


def read(rel):
    path = os.path.join(ROOT, rel)
    if not os.path.isfile(path):
        return None
    return io.open(path, encoding="utf-8", errors="ignore").read()


def main():
    errors = []

    # 1. 子目录产物
    for name in SUBDOMAINS:
        for rel in (f"{name}/index.html", f"{name}/robots.txt", f"{name}/sitemap.xml"):
            if read(rel) is None:
                errors.append(f"MISSING_FILE: {rel}")

    # 2. 根目录产物
    for rel in ("index.html", "robots.txt", "sitemap.xml", "assets/site-shell.css"):
        if read(rel) is None:
            errors.append(f"MISSING_FILE: {rel}")

    # 3. ou 不得建目录或页面
    if os.path.isdir(os.path.join(ROOT, "ou")):
        errors.append("FORBIDDEN_DIR: ou/ (ou 仅做跳转，不建独立目录)")

    # 4. 全站导航与样式覆盖
    html_files = []
    for dp, dn, fn in os.walk(ROOT):
        dn[:] = [d for d in dn if d not in SKIP_DIRS]
        for f in fn:
            if f.lower().endswith(".html"):
                html_files.append(os.path.relpath(os.path.join(dp, f), ROOT).replace("\\", "/"))
    for rel in sorted(html_files):
        text = read(rel) or ""
        if NAV_MARK not in text:
            errors.append(f"NAV_MISSING: {rel}")
        if CSS_HREF not in text:
            errors.append(f"CSS_MISSING: {rel}")

    # 5. 子站 canonical 自指、无镜像入口
    for name in SUBDOMAINS:
        text = read(f"{name}/index.html") or ""
        want = f'rel="canonical" href="https://{name}.sinoshop.org/"'
        if want not in text:
            errors.append(f"CANONICAL_WRONG: {name}/index.html")
        if DEPRECATED_MIRROR in text:
            errors.append(f"DEPRECATED_LINK: {name}/index.html")

    # 6. robots / sitemap 域名覆盖
    root_robots = read("robots.txt") or ""
    for name in SUBDOMAINS:
        if f"Sitemap: https://{name}.sinoshop.org/sitemap.xml" not in root_robots:
            errors.append(f"ROBOTS_SITEMAP_MISSING: root robots.txt -> {name}")
        sub_robots = read(f"{name}/robots.txt") or ""
        if f"Sitemap: https://{name}.sinoshop.org/sitemap.xml" not in sub_robots:
            errors.append(f"ROBOTS_SITEMAP_MISSING: {name}/robots.txt")
        sub_map = read(f"{name}/sitemap.xml") or ""
        if f"<loc>https://{name}.sinoshop.org/</loc>" not in sub_map:
            errors.append(f"SITEMAP_LOC_WRONG: {name}/sitemap.xml")

    if "Sitemap: https://open.sinoshop.org/sitemap.xml" not in root_robots:
        errors.append("ROBOTS_SITEMAP_MISSING: root robots.txt -> open")

    # 7. 公开物料不得重新引入废弃镜像入口
    for dp, dn, fn in os.walk(ROOT):
        dn[:] = [d for d in dn if d not in SKIP_DIRS]
        for f in fn:
            if os.path.splitext(f)[1].lower() not in TEXT_EXT:
                continue
            path = os.path.join(dp, f)
            if os.path.abspath(path) == os.path.abspath(__file__):
                continue
            text = io.open(path, encoding="utf-8", errors="ignore").read()
            if DEPRECATED_MIRROR in text:
                rel_path = os.path.relpath(path, ROOT).replace("\\", "/")
                errors.append("DEPRECATED_LINK: " + rel_path)

    if errors:
        print("SUBDOMAIN_LAYOUT: FAIL")
        for err in errors:
            print(f"  [ERR] {err}")
        print(f"共 {len(errors)} 项不满足单源多子域名路由基线。")
        return 1

    print(f"SUBDOMAIN_LAYOUT: PASS —— {len(html_files)} pages navigated, 4 subdomains ready")
    return 0


if __name__ == "__main__":
    sys.exit(main())
