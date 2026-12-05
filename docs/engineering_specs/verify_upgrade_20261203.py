# -*- coding: utf-8 -*-
"""U 型动线终版升级回执校验：路径、字节、SHA-256、禁字零命中。"""
import os
import hashlib

EXPECTED = [
    # path, bytes, sha256
    (r"D:/workbudy/2026-12-02-13-27-09/webpage_publish/docs/engineering_specs/SINOSFT_标准模块体系与U型动线终版公开参数_V1.1_20261203.md", 6665, "c3f3d76433802a45852641b677e7b4e57f0679755bebf6d7b36f199912c32c48"),
    (r"D:/workbudy/2026-12-02-13-27-09/webpage_publish/docs/engineering_specs/SINOSFT_标准模块外观规格与布局公开参数_U型动线终版_V1.0_20261203.md", 4793, "2a2a83ce17213d4439c41932e2e3f2f0abe6ee47590bda8b80ad1bf05b875373"),
    (r"D:/workbudy/2026-12-02-13-27-09/webpage_publish/docs/engineering_specs/SINOSFT_标准模块外观规格与布局公开参数_U型动线终版_V1.0_20261203.txt", 3762, "90417b9635f9db35304fd7528a5bd1accad585e673d1e3b17bcf0cbf95838990"),
    (r"D:/workbudy/2026-12-02-13-27-09/webpage_publish/docs/engineering_specs/README.md", 1469, "02f675e1404eaf9ed01c6e4deef9f354149b5577fe5cfc7d86b35d06834b8a7d"),
    (r"D:/workbudy/2026-12-02-13-27-09/webpage_publish/docs/engineering_specs/MANIFEST.md", 3423, "855695fa9f70a3a2fbc429301bfea648eef02f6e57b11e5266aebb5497645387"),
    (r"D:/workbudy/2026-12-02-13-27-09/webpage_publish/docs/engineering_specs/index.html", 6117, "accb95068816d9b82b7de8d3b14a26f3a9c76ff05809ed8f2761c525cfc55848"),
    (r"D:/workbudy/2026-12-02-13-27-09/webpage_publish/academy/aigc/prompts.md", 8615, "838c7e6c41f4576d70ba417a0c6f1b6c8e43e7a60908c8f645e11418ac203072"),
    (r"D:/workbudy/2026-12-02-13-27-09/webpage_publish/academy/sandbox/TASK_BOARD_V0.1.md", 6618, "971ca7a18b2a83cf6488094ccf0eca9190a999eb39853432b9992b439e083196"),
    (r"D:/workbudy/2026-12-02-13-27-09/webpage_publish/sinosft-whitepaper.html", 17345, "44cb8b0e1e555680989d1a1721e13a5c7432d6b1a5a75973541e7b11e0062c76"),
    (r"D:/workbudy/2026-12-02-13-27-09/webpage_publish/whitepaper.html", 20175, "927ae2d882444195de61a710111ed268d64ec60b6377a54280e5db0b30eb75f6"),
    (r"D:/workbudy/2026-12-02-13-27-09/webpage_publish/whitepaper.en.html", 21118, "40969a0f306bf82e7b9238ba0cc9034d2cf2ff9be27dd3b3021ef9d60c37d45a"),
    (r"D:/workbudy/2026-12-02-13-27-09/webpage_publish/index.html", 81432, "3fa759342410b0c368a1ce3d46ef3d10faa3e91177f617d36721d59e5b4fe85f"),
    (r"D:/SinoSir/SinoSFT/01_技术白皮书/202602_琼州海峡体系_V28系/SINOSHOP 海洋城市基础平台技术白皮书V27.22_U型动线终版_20261203.txt", 56190, "df62e58808ba023fecd7e85ca90ee7e08a6f8c2738ed76eb8b7105e26a8a48d3"),
    (r"D:/SinoSir/SinoSFT/工程专著/00_全面更新交付包_20261123/SINOSHOP_海洋家园工程_V3.8_U型动线终版_20261203.html", 4477319, "34259276e7e1bf500a22ef44fb3abaa92db4148978e3e7f4170a793f0984d4ae"),
    (r"D:/SinoSir/SinoSFT/工程专著/SINOSHOP_海洋家园工程_公开脱敏简略版导读册_V1.2_U型动线终版_20261203.md", 16000, "840e994286afd2df7c4e1b0aaa86abe9c7a500b59a95dc1db113347878644940"),
    (r"D:/SinoSir/指挥部/AIGC/海面浮桥3D实景视频_20261203/将参考图重新诠释为_V3_版海上交通枢纽浮岛夜景_宽_118_2026-12-03T04-42-53.png", 2678102, "f03d7fb0bcd03c6682c72a1c50517c3e23e02dbf2eda35bef3471e8e2fdc635f"),
    (r"D:/workbudy/2026-12-02-13-27-09/webpage_publish/docs/engineering_specs/L3_PRIVATE/sources/SinoSFT 悬浮隧道浮桥海洋家园工程标准模块外观规格与布局参数总结.txt", 3720, "1021bc80c2462e7e2315db66dcebd6643e6a56ee0dd12d38c27811e7e5e930c1"),
    (r"D:/workbudy/2026-12-02-13-27-09/webpage_publish/docs/engineering_specs/L3_PRIVATE/sources/SinoSFT悬浮隧道浮桥海洋家园工程 标准模块.txt", 2150, "d3ba302c504a24952e3191731d2e028431e255290c039fca73a12cbcb8ee5abc"),
    (r"D:/workbudy/2026-12-02-13-27-09/webpage_publish/docs/engineering_specs/L3_PRIVATE/sources/SinoSFT悬浮隧道浮桥海洋家园工程标准模块的外观规格与布局公开参数20261203.txt", 3753, "2633c8eb482d700416e84eb37e7619a42a59cc2e78ebef6f8a4a8d1febcb2abf"),
    (r"D:/workbudy/2026-12-02-13-27-09/webpage_publish/docs/engineering_specs/UPGRADE_RECEIPT_20261203.md", 7406, "ed1346bae12943b7c9aba2209e211b1270a1da38405085eafc7c52f9d271ffc3"),
    (r"D:/workbudy/2026-12-02-13-27-09/webpage_publish/docs/engineering_specs/UPGRADE_RECEIPT_20261203.md.sha256", 165, "a339cec1a5ead3524d08b300610f1de79930430c0958cd16b3892739f72c916e"),
]

for path, size, sha in EXPECTED:
    assert os.path.isfile(path), f"MISSING {path}"
    actual_size = os.path.getsize(path)
    actual_sha = hashlib.sha256(open(path, "rb").read()).hexdigest()
    assert actual_size == size, (path, "SIZE", actual_size, size)
    assert actual_sha == sha, (path, "SHA", actual_sha, sha)
    print("OK", os.path.basename(path), actual_size, actual_sha[:16])

text_exts = (".py", ".json", ".md", ".txt", ".sha256", ".svg", ".html")
bad = []
for path in EXPECTED:
    if path[0].lower().endswith(text_exts):
        text = open(path[0], "r", encoding="utf-8", errors="ignore").read()
        if "\u6B7B" in text:
            bad.append(path[0])
assert not bad, bad
print("OK forbidden_char_hits 0")
print("EXIT=0")
