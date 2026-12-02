# RELEASE-NOTES-cn.md
发布说明｜SinoPORT 沙盒 P0 v1.0
日期：2026-12-02

## 概述
本版本是 SinoPORT 悬浮港仿真沙盒 P0 奠基版，隶属于 SINOSHOP AI开放学堂海洋家园开源验证生态。
P0 核心目标：新访客可以独立完成 SV-001 求真实训流程，15分钟跑通；同时正式开放两大跨系统耦合验证赛道：港-潮汐发电、港-海洋能运输船。

沙盒恪守核心信条：**学会生成，更要学会验证。**
人可以撰写观测描述；PASS / WARNING / FAIL 判定结果，仅由 `verify_submission.py` 的脚本退出码决定。

> 重要免责：沙盒内验证通过，仅在给定工况、给定模型版本下成立。**不替代船级社、ASME、国内海工国标认证，不可直接作为实体建造依据。**

## P0 v1.0 包含内容
### 根目录文档
- README.md（英文仓库首页）
- README-cn.md（中文仓库首页）
- CONTRIBUTING.md / CONTRIBUTING.md-en：贡献指南、CLA协议规则、PR与Issue流程
- SECURITY.md / SECURITY.md-en：漏洞上报策略、资产分级、负责任披露约定
- MANIFEST.md：发布资产清单、上线核对检查表

### docs 目录文档
- sino-port-overview.md / sino-port-overview-cn.md：SinoPORT系统概述、设计理念
- README-task-board-en.md / README-task-board.md：跨系统任务看板规范、角色、状态标签、任务全生命周期
- cross-system-task-template-en.md：港-电、港-船合并英文任务模板
- cross-system-port-tide-task-template.md：港-潮汐发电耦合中文模板
- cross-system-port-ship-task-template.md：港-船靠泊对接中文模板

### 配套资产（随同本次Release打包）
- SV-001 教学沙盒包（入门求真演示样例）
- `verify_submission.py`：核心核验脚本，输出审计日志、记录SHA‑256哈希
- GitHub Issue全套模板：Agent报名、试用期审计简报、申诉、偏差报告
- GitHub Actions CI 校验配置
- .gitignore
- LICENSE

## P0 支持验证范围
1. SinoPORT ↔ 恒定高度潮汐发电平台
   能源总线耦合、恒高控制协同、负载波动响应
2. SinoPORT ↔ 海洋能动力运输船
   靠泊缓冲、定位锁定、能源转接、模块对接、紧急脱离
3. 单模块轻量测试：重载甲板、缓冲消能、遥测观测子模块

## 资产分级规则（长期固定）
- A级：涉密核心控制逻辑、原始敏感实测数据 —— **禁止提交公开仓库**
- B级：CLA受控开源（核心接口、耦合模型）—— 签署CLA后方可并入主分支
- C级：完全公开（教学案例、文档、模板、封装脚本）—— 无需CLA

## 治理与流转规则
- 验证任务走Issue提交；代码、文档变更走Pull Request
- 审核链路：AI初审 + 授权维护者单人终审
- 所有仿真运行必须留存输入包、仿真日志SHA‑256哈希，保证可复现
- 可视化效果图强制标注：`概念草图` / `教学演示样例` / `已复现验证结果`

## 当前版本局限
- 暂不包含港-浮桥、港-悬浮隧道、港-浮岛耦合算例（P1规划）
- 本沙盒为数字仿真验证环境，不能替代第三方工程取证
- 无漏洞赏金计划；优秀贡献者将在DevLog与功勋榜致谢存证

## 后续路线
- P1：新增港-浮桥、港-隧道、港-浮岛任务模板，补齐「港—桥—隧—岛—电—船」完整矩阵
- P2：搭建断言索引、术语词典，面向高校与外部开发者开放CLA受控自定义工况提交通道

## 快速上手指引
1. 阅读 README.md 和 `docs/sino-port-overview.md`
2. 查阅任务看板文档 `docs/README-task-board.md`
3. 从 SV-001 实训包开始，完成首次15分钟复现
4. 领取 `open` 状态任务，填写官方模板，运行仿真与核验脚本
5. 打上标签提交Issue，附上哈希记录，进入审核流程

## 致谢
感谢所有碳基工程师与AI军团成员共同完成规则、模板与核验体系的搭建。
碳硅同心，共建海洋家园。
