# -*- coding: utf-8 -*-
"""公开资料事实一致性门禁：公开页上出现的登记标识，必须能在平台公开快照中逐字核到。

依据：2026-12-07 公开规则 —— 公开资料不得公布编造的图文信息内容。
判定：命中任一无法核验的登记标识即 FAIL（退出码 2），由 CI 卡点，不接受人工放行。

问题背景（真实事故）：
    证书 PDF 内嵌扫描件为 DeviceCMYK，未做色彩空间转换时渲染为黑底，
    肉眼识读会把内容读错，导致公开页一度写入了证书上并不存在的
    「著作权人＝某某公司」。事实门禁把这类错误挡在发布之前。

白名单事实源（唯一权威）：
    verify/registry_public_facts.json
    —— 由平台公开证书详情页（匿名可达）抓取生成，字段逐条注明出处。
    任何公开页出现而白名单中不存在的登记号 / 证书编号 / 主体名 / 公司名，
    一律判 FAIL。

扫描范围＝站点自有公开内容：
    datasets/**、devlog/**、verify/**、assets/**、根级 *.html 与 *.md、
    academy 顶层页面与 academy/faq/index.html
不在范围（教学正文与制度章程类公开材料，另由人工审查清单裁定）：
    academy/textbook/**、academy/docs/**、academy/governance/**、
    academy/sandbox/**、academy/open-lab/**、p0/**
"""
import io
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SELF = os.path.abspath(__file__)
FACTS_PATH = os.path.join(ROOT, "verify", "registry_public_facts.json")

SCOPE_DIRS = ("datasets", "devlog", "verify", "assets")
SCOPE_FILES = ("index.html", "README.md", "README_CN.md", "robots.txt", "sitemap.xml",
               "academy/index.html", "academy/faq/index.html")
TEXT_EXT = (".html", ".md", ".txt", ".json", ".cff", ".yml", ".yaml")

# 公开页上出现的登记类标识，抓取后逐条到白名单里核。
# 每条：标签、匹配正则、白名单键
# 注意：位数按平台实际载明值放宽到"不少于真实长度"，避免写出只能匹配真实值、
#       反而放过伪造值的过窄正则（真实值 SZ2026110011630.1 为 13 位 + 小数）。
IDENTIFIERS = [
    ("数据登记号", r"SZ\d{6,}\.\d+", "data_registration_no"),
    ("平台证书编号", r"\b20\d{10,}\b", "platform_certificate_no"),
    ("数据申请号", r"粤\d{8,}", "data_application_no"),
    ("作品登记号", r"国作登字-?\d{4}-?[A-Z]-?\d+", "works_registration_no"),
    ("区块链存证证书编号", r"LXM-[A-Z]+-\d{10,}", "blockchain_cert_no"),
]

# 主体 / 机构类名称：命中即必须在白名单中出现。
NAME_PATTERN = re.compile(r"(?:登记主体|著作权人|数据处理者|权利人)[^<>\n]{0,20}?([\u4e00-\u9fff]{2,12}(?:公司|中心|研究院|大学|个人|工作室))")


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
            if os.path.abspath(full) in (SELF, FACTS_PATH):
                continue
            rel = os.path.relpath(full, ROOT).replace(os.sep, "/")
            if in_scope_dir or rel in SCOPE_FILES:
                out.append(rel)
    return sorted(out)


def load_facts():
    if not os.path.isfile(FACTS_PATH):
        return None
    with io.open(FACTS_PATH, encoding="utf-8") as handle:
        return json.load(handle)


def main():
    facts = load_facts()
    if facts is None:
        print("PUBLIC_FACT_CHECK=FAIL")
        print("ERRORS=1")
        print("  MISSING_FACTS:verify/registry_public_facts.json")
        return 2

    allow = set()
    for key in ("data_registration_no", "platform_certificate_no", "works_registration_no",
                "blockchain_cert_no", "data_application_no"):
        value = facts.get(key)
        if value:
            allow.add(str(value))
    for key in ("registered_subject", "registered_entity", "registered_works"):
        value = facts.get(key)
        if value:
            allow.add(str(value))
    for value in facts.get("also_allowed_names", []):
        allow.add(str(value))

    hits = []
    scanned = scope_files()
    for rel in scanned:
        path = os.path.join(ROOT, rel.replace("/", os.sep))
        try:
            text = io.open(path, encoding="utf-8", errors="ignore").read()
        except OSError:
            continue
        for label, pattern, _key in IDENTIFIERS:
            for match in re.finditer(pattern, text):
                token = match.group(0)
                if token not in allow:
                    line = text[: match.start()].count("\n") + 1
                    hits.append((rel, line, label, token))
        for match in NAME_PATTERN.finditer(text):
            token = match.group(1)
            if token not in allow:
                line = text[: match.start()].count("\n") + 1
                hits.append((rel, line, "登记主体名称", token))

    print("PUBLIC_FACT_CHECK=" + ("PASS" if not hits else "FAIL"))
    print("SCANNED_FILES=" + str(len(scanned)))
    print("ALLOWED_IDENTIFIERS=" + str(len(allow)))
    print("ERRORS=" + str(len(hits)))
    for rel, line, label, token in hits[:40]:
        print("  UNVERIFIED_PUBLIC_CLAIM:%s:%d:%s:%s" % (rel, line, label, token))
    return 0 if not hits else 2


if __name__ == "__main__":
    raise SystemExit(main())
