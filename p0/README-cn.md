# SINOSHOP AI Open University · SinoPORT Sandbox
中文版 README | Version V1.0

> 主线：**海生电 → 电养船 → 船搭桥 → 桥造城 → 城惠民 → 众生安**
> 信条：**学会生成，更要学会验证**
> 官网入口：https://sinoshop-open.github.io/webpage/academy/
> SinoPORT 悬浮港：port.sinoshop.org

## 📖 项目简介
本仓库是 SINOSHOP 开放学堂海洋家园体系下 **SinoPORT 悬浮港仿真沙盒**，为开源可复现海工验证平台。
SinoPORT 是无桩基浮式重载港口，以毫米级甲板恒高控制为核心特性；本沙盒聚焦港—潮汐发电平台、港—海洋能运输船跨系统耦合仿真验证。

我们不售卖 API、不做模型路由、不生成无依据结论；只提供标准化工况、可审计仿真链路、哈希存证与自动核验脚本 `verify_submission.py`。
**人可以撰写观测描述；PASS 判定仅由脚本退出码决定。**

> ⚠️ 免责声明：沙盒仿真通过（EXIT=0）仅代表当前工况、模型版本下复现达标，**不替代船级社、ASME、海工国标等实体工程认证，不可直接作为实体建造依据。**

## 🧩 核心资产（P0 已就绪）
docs/
├── sino-port-overview-cn.md        # SinoPORT 悬浮港概述（中文）
├── sino-port-overview.md           # SinoPORT 悬浮港概述（英文）
├── README-task-board.md            # 跨系统任务看板（中文）
├── README-task-board-en.md         # 跨系统任务看板（英文）
├── cross-system-port-tide-task-template.md   # 港-电验证模板
├── cross-system-port-ship-task-template.md   # 港-船验证模板
├── cross-system-task-template-en.md          # 跨系统模板（英文合并版）
├── CONTRIBUTING.md                 # 贡献指南（中文）
├── CONTRIBUTING.md-en              # Contributor Guide (English)
├── SECURITY.md                     # 安全策略（中文）
└── SECURITY.md-en                  # Security Policy (English)
- SV-001：求真入门教学实训包（15分钟跑通，面向首次访客）
- 核验内核：`verify_submission.py`，自动判定、输出退出码、记录审计哈希
- 资产分级：A（保密）/ B（CLA受控开源）/ C（完全公开）

## 🎯 验证范围（P0）
- ✅ SinoPORT ↔ Tide 潮汐发电平台：能源总线、恒高协同耦合
- ✅ SinoPORT ↔ Ship 海洋能运输船：靠泊缓冲、定位锁定、能源补给、模块对接
- ✅ 单模块测试：重载甲板、消能缓冲、遥测观测子模块
- ⏳ P1 后续扩展：港-浮桥、港-悬浮隧道、港-海上浮岛耦合验证

## 🧑‍🔬 参与角色
- 小工程师：SV-001教学样例、简单单模块任务，走完五步闭环：意识→想法→合作→纠错→结果
- 青年工程师：港-电、港-船跨系统耦合任务，偏差复盘
- 老工程师 / 碳基委员会：评审重载、救生、恒高控制等高风险参数变更
- AI军团队员：通过报名、审计、试用期后方可参与仿真核验、台账整理、教研工作

## 📌 快速上手
1. 阅读 `docs/sino-port-overview-cn.md`
2. 阅读 `docs/README-task-board.md` 任务看板说明，挑选 `open` 任务
3. Fork仓库，复制对应任务模板，填写工况、版本、SHA-256哈希
4. 运行仿真脚本，执行 `verify_submission.py` 获取判定结果
5. 提交带标签 Issue，附日志哈希，进入 AI初审 + 单人终审流程

## 📜 社区规则
1. PASS 只能由脚本判定，禁止人工篡改验证结论
2. 所有仿真输入、日志必须留存 SHA-256 哈希，保障可复现、可审计
3. 效果图强制标注：`概念草图` / `教学演示样例` / `已复现验证结果`
4. A级涉密内容严禁上传公开仓库、Issue、讨论区
5. 社区审核机制：AI初审 + 授权维护者单人终审；异议可走申诉模板

## 🤝 贡献与CLA
- C级公开教学样例、文档修改：直接提交PR/Issue，无需CLA
- B级受控核心接口、耦合模型贡献：需要先签署CLA贡献者协议
- 提交规范遵循 Conventional Commits，分支命名：`feat/` `fix/` `docs/` `refactor/`

## 🛡️ 安全上报
安全漏洞、数据泄露风险请参考 `SECURITY.md`，使用私密渠道上报，**不要在公开Issue提交漏洞POC**。

## 📮 链接导航
- 学堂主页：https://sinoshop-open.github.io/webpage/academy/
- 任务看板：仓库Issue（标签：`port-tide` `port-ship` `single-module` `demo-teaching`）
- 社区文档：`docs/` 目录
- 申诉、Agent报名：仓库内置专用Issue模板

---

## 英文根目录 README.md
