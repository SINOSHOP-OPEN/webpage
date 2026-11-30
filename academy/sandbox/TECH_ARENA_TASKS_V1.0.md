# SINOSHOP 大舞台 · 首批挑战任务看板 V1.0｜Tech Arena · First Challenge Task Board

> 版本 · Version：V1.0（首批六域 · first batch, six domains）· 2026-11-30
> 依据 · Basis：《SINOPORT 模块化接口与数据协同规范 V1.0》（`docs/`）· 《演习管理制度与流程规范 V1.0》· 既有任务看板 `TASK_BOARD_V0.1.md` · CLA 已生效
> 判定总则 · Verdict rule：**PASS 仅由脚本 `EXIT=0` 判定**；数据源缺失标记 `BLOCKED`；任何人不写 PASS。设计类成果以存证脚本 `EXIT=0` 为受理前提，美学与方案评审结论由人工评审组记入台账，不冒充脚本判定。
> 存证总则 · Attestation rule：所有提交经 `verify/attest_submission.py` 自动安检、计算 SHA-256、写入 `devlog/DEVLOG.md` 台账；安检不过即拒收（`EXIT=1`）。

---

## 六大领域 · 六大实战招募令｜Six Domains · Six Open Calls

| 领域 Domain | 任务编号 Task ID | 首批挑战任务 Challenge |
|---|---|---|
| 环境设计 · Environment Design | `T-D01` | 悬浮平台公共空间与灯光外观设计：提交与海洋生态共融的极简东方美学方案（效果图 + 设计说明） |
| 生态环保 · Eco-Protection | `T-P01` | 盐水腐蚀环境下长寿命环保防污涂层方案模拟：提交腐蚀仿真报告，寿命目标不少于 20 年 |
| 新能源 · New Energy | `T-N01` | 抗狂浪微型波浪能发电机外壳设计：按既有工况 B（浪高 15m，版本固化）提交外壳结构强度校核 |
| 智能交通 · Intelligent Transport | `T-T01` | 长航程悬浮隧道区段无人接驳车防碰撞逻辑推演：提交安全间距与制动逻辑推演报告及仿真 |
| 智能物联网 · Intelligent IoT | `T-I01` | 海洋结构健康监测传感网络数据回传方案：提交多传感时序数据完整性校验与低功耗回传设计 |
| 新材料结构 · New Materials & Structures | `T-S01` | 复合桁架构件狂浪工况疲劳与应力仿真：按接口规范 2.3 提交试样参数与形变输出曲线 |

> 工况声明 · Sea-state note：15m 浪高为公开口径的外部环境工况（既有任务看板已固化引用）；本看板不公开任何模块实现参数、配比或控制律。

---

## 通用提交与存证流程 · Universal Submission & Attestation Flow

1. **接约 · Sign**：接受《CLA 贡献者协议》（`CLA.md`）——权属以贡献者协议为准，贡献者保留原创知识产权；
2. **组织 · Prepare**：仿真类任务按 `schema/sandbox_submission_v1.0.schema.json` 组织 `submission.json`；设计类任务提交效果图与说明（PDF/PNG/MD 均可）；
3. **提交 · Submit**：GitHub Issues 标题 `ARENA / 任务编号 / 团队代号`（如 `ARENA / T-N01 / team-x`），正文附交付物清单或链接；
4. **自动存证 · Auto-attest**：受理脚本自动执行——①安检（禁字零容忍、密钥泄漏模式拦截、公开层参数扫描）②计算每份交付物 SHA-256 ③生成 UTC 时间戳与存证编号 ④追加写入 `devlog/DEVLOG.md` 台账。**安检不过即拒收，绝不存证。**
5. **复核 · Verify**：任何人可依台账哈希独立复核文件内容——哈希一致即证明成果未被篡改。

## 结果分级 · Result grading

- `PASS`（脚本 `EXIT=0`）：写入成果台账，署名公开，优先参与协同孵化；
- `WARNING`：保留记录并标注风险边界，修订后可重新提交；
- 设计类成果：存证后进入人工评审通道，评审结论与署名单独记入台账；
- 优质方案分级收录（L1 教学参考 / L2 备选方案 / L3 纳入工程迭代并署名），权属以贡献者协议为准。
