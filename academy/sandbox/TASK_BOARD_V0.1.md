# SINOPORT-Sandbox 首批实训任务看板 V0.1｜First Training Task Board

> 版本 · Version：V0.1（首批 · first batch）· 2026-11-30
> 依据 · Basis：《SINOPORT 模块化接口与数据协同规范 V1.0》（`docs/`）· 工况集固化 · CLA 已生效
> 判定总则 · Verdict rule：**PASS 仅由脚本 `EXIT=0` 判定**；`WARNING` 保留记录不阻断；`FAIL` 退出码 `EXIT=1`；数据源缺失标记 `BLOCKED`。任何人不得手工标记 PASS。

---

## 任务一 · 材料任务 T-M01｜Materials Task

**不同弹性模量复合材料浮体，15 米浪高工况形变校核**
**Deformation check of composite floating bodies with different elastic moduli under the 15 m wave sea state**

| 项目 | 要求 |
|---|---|
| 适用对象 | 浮体复合材料试样 / 构件（弹性模量可不同，批量提交时按 `unit_id` 区分） |
| 默认工况 | 工况 B｜浪高 15m，周期 12s，洋流 1.5m/s（版本固化，不可修改） |
| 提交参数 | 必填：`E`、`ν`、`ρ`（结构类另需 `σ_y` 与疲劳极限）、`mass_kg`、`center_of_gravity`、`hydro`；材料试样尺寸按规范 2.3（150mm × 150mm × 6~20mm） |
| 校验脚本标准 | ① 包络与试样尺寸校验（超限 → `FAIL`）② 质量 / 重心校验（超限 → `FAIL`）③ 固有频率落入 0.12–0.45Hz → `WARNING` ④ 形变趋势复现比对基准断言库，偏差在阈值内且全部脚本通过 → `EXIT=0` |
| 交付物格式 | 1. `submission.json`（符合 `schema/sandbox_submission_v1.0.schema.json`）2. 仿真工程文件 3. 运行日志 4. 形变输出曲线（ASME 绘图标准：坐标轴、误差棒、工况边界、置信区间）5. 参数-形变对照表（不同 E 值逐条列出） |
| PASS 判定说明 | 几何、重心、共振校验全部通过 **且** 形变响应趋势与基准断言一致（误差在置信区间内）→ `EXIT=0`，记 PASS 并 SHA256 存证 |
| FAIL 判定说明 | 任一硬校验不过（包络/质量/重心/必填缺失）或形变基准比对超阈值 → `EXIT=1`，报告附 FAIL 项清单 |

---

## 任务二 · 装备任务 T-E01｜Equipment Task

**自研微型波浪发电机，验证对冲浮体模块上的发电稳定性**
**Power-stability verification of a self-developed micro wave-energy generator mounted on the offset float module**

| 项目 | 要求 |
|---|---|
| 适用对象 | 波浪能发电子装备（微型机组）；接入工位须满足规范 2.1/2.2 包络与质量约束 |
| 默认工况 | 工况 A → 工况 B 递进：先 2.5m 常规耐久，再 15m 强浪基准（两态均须提交） |
| 提交参数 | 必填：`mass_kg`、`center_of_gravity`、`mechanical`、`hydro`（含 `natural_freq_hz`）；`functional_params` 填写 P-波浪特征曲线（功率-浪高/周期特征） |
| 校验脚本标准 | ① 包络 / 质量 / 重心校验（超限 → `FAIL`）② `natural_freq_hz` 落入 0.12–0.45Hz → `WARNING`（记录不驳回）③ 发电稳定性：两工况下功率输出时序的波动率与均值达标比对基准断言 ④ 全部脚本通过 → `EXIT=0` |
| 交付物格式 | 1. `submission.json` 2. 仿真工程文件 3. 运行日志 4. 功率时序曲线与 P-波浪特征曲线（ASME 绘图标准）5. 两工况稳定性对照说明 |
| PASS 判定说明 | 机械 / 水动力校验全通过 **且** 两工况稳定性指标达到预设阈值 → `EXIT=0`，记 PASS 并 SHA256 存证 |
| FAIL 判定说明 | 任一硬校验不过或稳定性未达标 → `EXIT=1`；共振风险仅计 `WARNING`，不直接驳回 |

---

## 提交方式 · How to submit

1. 接受《CLA 贡献者协议》（`CLA.md`）；
2. 按 `schema/sandbox_submission_v1.0.schema.json` 组织 `submission.json`；
3. 在学堂【实训沙盒】板块表单生成 JSON 并复制，或直接到 GitHub Issues 以标题 `SANDBOX / 任务编号 / 团队代号`（如 `SANDBOX / T-M01 / team-x`）提交，正文附 JSON 与交付物清单/链接；
4. 每一份受理提交自动生成 SHA256 哈希，记入 `devlog/DEVLOG.md` 台账。

## 结果分级 · Result grading

- `PASS` 成果：写入成果台账，署名公开，优先参与协同孵化；
- `WARNING` 成果：保留记录并标注风险边界，可修订参数后重新提交；
- 优质方案进入技术提升提案库分级收录（L1 教学参考 / L2 备选方案 / L3 纳入工程迭代并署名）。
