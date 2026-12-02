# MANIFEST.md
P0 Release 资产核对清单 | Version V1.0-r1 | 2026-12-02

> 核对说明：
> 1. 本清单收录 P0 阶段定稿文档（根目录 + docs/），逐文件 SHA-256 存证。
> 2. MANIFEST.md 自身哈希不写入本清单（自指矛盾），见发布回执。
> 3. 资产分级：A（保密，禁止公开）/ B（CLA受控）/ C（公开）。本清单全部为 C 级。
> 4. 仿真验证通过（EXIT=0）仅代表给定工况与模型版本，不替代船级社/ASME/国标实体工程认证。

## 根目录文档

| File | Bytes | SHA-256 |
|---|---:|---|
| `CONTRIBUTING.md` | 4644 | `9340428449c08fc9389e7078a5426d3a382c1d140e579d1a4535695c47851bdc` |
| `CONTRIBUTING.md-en` | 5190 | `8e46c3ceb5e2dea1de4d789d77ffccae9339bfc92a45ea9165b3b11ee2210b32` |
| `README-cn.md` | 4626 | `08135a0b1468af8c0a681455acbadb02ed58a0fefbb95f7293e13e1172e5dcd2` |
| `README.md` | 4340 | `8963925d92839ab3e12693a754ddc0bbc01a6525d95e6bb48ae3a661325630bc` |
| `RELEASE-NOTES-cn.md` | 3967 | `a1f2cd954bed31a0bff6ad0b133daece70b565828e9e7c6cf55a7f17be9eaeb3` |
| `RELEASE-NOTES-en.md` | 4707 | `e20689efadc0f0322bb2b6fa19d74452fed0e2331ee066e63713a698124c5201` |
| `SECURITY.md` | 4179 | `04275cc8a1c56e0da1e3cffba96a00a05ef28f84ec51ac3b9feb42a85ae1893d` |
| `SECURITY.md-en` | 4491 | `59ce7639f082ea209183faffe20cd196234c951f47b949f082662723a25eeb17` |

## docs/ 目录

| File | Bytes | SHA-256 |
|---|---:|---|
| `docs/README-task-board-en.md` | 4552 | `5008546ac45f8ab70b2eecd5a3c4ebe20cd46fd4c50c561ff961efe692d04dc1` |
| `docs/README-task-board.md` | 5086 | `41215fb814b88561a9ea6e11996000e0864164bfa93a6616fb1992202c84ec07` |
| `docs/content-security-review-policy-en.md` | 5168 | `9a3e98ba6d2a95a756b53e3d9e20b5b52840abe259313d9f79a240bbe053e404` |
| `docs/content-security-review-policy.md` | 9290 | `68df115eccdf7a3125488af38244ce6d88b8c5fc2d345cd5332d719e98e66e99` |
| `docs/cross-system-port-ship-task-template.md` | 1944 | `5392f34980b521dc2a9a1c8bb275c3307021a92fdb92097e7cd3104587bb6f56` |
| `docs/cross-system-port-tide-task-template.md` | 2073 | `92d44ed931823e1d16f135805f0684c246f93f6cfdeb579aae005f7f8388621b` |
| `docs/cross-system-task-template-en.md` | 3144 | `6e89971e476e8ca9b690c9402edf878a56d9eec56e876f4a2c8ce684a1d3c4ae` |
| `docs/ocean-homeland-strategy-full.md` | 8296 | `961a67b1f466cbd0c376f32313ea6d134f42b0dd38008ad323f44014c1c66cb8` |
| `docs/ocean-homeland-strategy.md` | 4592 | `e1fcf3e9f2e5ee3a9da6e27e0816fe8d66377b3fe427c2dbf7d1a0887316d375` |
| `docs/sino-port-overview-cn.md` | 4221 | `f5477f72e05069ce8e8a36c42d960fdd43596951fba6735378499d4032c57ce0` |
| `docs/sino-port-overview.md` | 5521 | `1c0846bfcc5d76d8d8c44c484ef88e45572bf162c3f274f526968dabf36606b3` |

## 验收检查项
- [x] 全部文档无 A 级涉密内容（Principle Zero 全树扫描 EXIT=0）
- [x] 沙盒免责声明按文档类型完整保留（概述/贡献/安全/Release/看板/模板）
- [x] PASS 铁律：仅 `verify_submission.py` 退出码判定，人工不得写 PASS
- [x] 资产分级、SHA-256 存证、标签体系在中英文档保持一致
- [x] 渲染图标注规则：概念草图 / 教学演示样例 / 已复现验证结果
- [x] 审核流程：AI 初审 + 授权维护者单人终审
- [x] CLA 边界：C 级免 CLA / B 级需签署
- [x] 安全上报渠道、禁止公开漏洞 POC 说明完整
- [x] 对话残留、裸米制尺寸、草稿围栏已清理

> 学会生成，更要学会验证。
