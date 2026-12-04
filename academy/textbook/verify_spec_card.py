#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""C 级规格卡一致性校验：逐字等式 + 字段齐全 + 禁区词零命中。"""
import hashlib
import json
import sys

AUTHORIZED_EQUATION = (
    "海面浮桥宽1188米，包括左悬浮红树林消浪发电防波堤宽300米+左2水道宽3米"
    "+左生活区透明外壳隧道（长轴189米高短轴36米）+左1水道宽7.5米"
    "+中间交通区透明外壳隧道（长轴189米高短轴36米）+右1水道宽7.5米"
    "+右生活区透明外壳隧道（长轴189米高短轴36米）+右2水道宽3米"
    "+右悬浮红树林消浪发电防波堤宽300米。"
)
REQUIRED_FIELDS = ["module_pitch", "connector_pitch", "tunnel_section", "breakwater_bands"]
BANNED_TERMS = ["壁厚", "配比", "控制律", "标定值"]


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        h.update(f.read())
    return h.hexdigest()


def main(path):
    try:
        raw = open(path, "r", encoding="utf-8").read()
        card = json.loads(raw)
    except FileNotFoundError:
        print(json.dumps({"status": "BLOCKED", "msg": "规格卡文件缺失"}, ensure_ascii=False))
        return 2
    except Exception as exc:
        print(json.dumps({"status": "BLOCKED", "msg": f"规格卡解析失败: {exc}"}, ensure_ascii=False))
        return 2

    errors = []
    if card.get("authorized_equation") != AUTHORIZED_EQUATION:
        errors.append("唯一授权等式与公开口径不一致")
    for key in REQUIRED_FIELDS:
        if not card.get(key):
            errors.append(f"字段缺失: {key}")
    for term in BANNED_TERMS:
        if term in raw:
            errors.append(f"禁区词命中: {term}")

    verdict = "EXIT=0" if not errors else "EXIT=1"
    print(json.dumps({
        "assertion_id": "SPEC-C-001",
        "exit_code": verdict,
        "errors": errors,
        "source_sha256": sha256_file(path),
    }, ensure_ascii=False, indent=2))
    return 0 if not errors else 1


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("usage: python verify_spec_card.py spec_card_C_public.json")
        sys.exit(2)
    sys.exit(main(sys.argv[1]))
