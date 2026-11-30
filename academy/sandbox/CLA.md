# SINOPORT-Sandbox 贡献者协议（CLA）｜Contributor License Agreement

> 版本 · Version：V1.0 · 生效日期 · Effective date：2026-11-30
> 项目 · Project：SINOSHOP-OPEN/SINOPORT-Sandbox（含站点侧 `SINOPORT-Sandbox/` 目录镜像）
> 许可框架 · License framework：Apache-2.0（见仓库根目录 `LICENSE`）

---

## 一、协议目的 · Purpose

本协议规范个人与组织向 SINOPORT 开源硬件沙盒（含接口规范、任务看板、提交参数、仿真脚本、文档与示例）贡献成果时的权利授予、权属划分与存证规则。

**中文**：签署本协议（或在提交 JSON 中将 `submitter.cla_agreed` 置为 `true`，即视为对本协议全文的接受）后，贡献方可按本规范向沙盒提交材料、装备与子系统参数，参与联合验证与协同孵化。

**English**: By signing this CLA (or setting `submitter.cla_agreed` to `true` in a submission JSON, which constitutes full acceptance of this agreement), a contributor may submit material, equipment and subsystem parameters to the sandbox and participate in joint verification and collaborative incubation.

## 二、版权与专利授予 · License Grants

1. **版权授予**：贡献方授予项目及全体下游使用者对其贡献内容永久、全球、免费、不可撤销的复制、修改、分发与公开权利，依 Apache-2.0 条款执行。
2. **专利授予**：贡献方依 Apache-2.0 第 3 条对其贡献中可授权专利实施权利。
3. **原权保留**：贡献方保留其贡献的原始知识产权；本项目不侵占、不冒领、不抹除任何贡献方的权属。

1. **Copyright license**: the contributor grants the project and all downstream users a perpetual, worldwide, royalty-free, irrevocable right to reproduce, modify, distribute and publicly display the contribution, under the Apache-2.0 terms.
2. **Patent license**: the contributor grants patent rights covering the contribution as set out in Section 3 of Apache-2.0.
3. **Retention of original rights**: the contributor retains original intellectual property in the contribution; the project neither appropriates nor erases any contributor's ownership.

## 三、权属与存证 · Ownership and Hash Receipts

1. 权属划分以本协议为准：**贡献方保留原始权利，项目获得 Apache-2.0 使用授权**；不存在默认转让。
2. 每一份被受理的提交（参数包、脚本、文档）自动生成 **SHA256 哈希**，记入 `devlog/DEVLOG.md` 台账，形成可信时间序列，支持后续数据知识产权登记。
3. 引用本项目成果必须标注来源：`SINOPORT Modular Interface Specification V1.0` 与本仓库地址。

1. Ownership is governed by this agreement: **the contributor retains original rights; the project receives an Apache-2.0 use license**. No default assignment exists.
2. Every accepted submission (parameter package, script, document) is automatically hashed with **SHA256** and recorded in `devlog/DEVLOG.md`, forming a trusted time series and supporting subsequent data-IP registration.
3. Citation must attribute: `SINOPORT Modular Interface Specification V1.0` and this repository.

## 四、行为红线 · Conduct Red Lines

1. 禁止剥离来源标识、私自改写后作为独立工程标准对外发布；
2. 禁止伪造仿真结果或篡改校验脚本退出码；**PASS 仅由脚本 `EXIT=0` 判定**，数据源缺失标记 `BLOCKED`，任何人不得手工标记 PASS；
3. 禁止提交侵犯第三方知识产权的内容；因贡献内容引发的权利纠纷由提交方承担；
4. 违反上述红线者，除名隔离、公示记录，已产生的哈希存证不删除（作为事实记录保留）。

1. Do not strip provenance or republish a rewritten version as an independent engineering standard.
2. Do not fabricate simulation results or alter verification exit codes; **PASS is only determined by script `EXIT=0`**; missing sources are marked `BLOCKED`; nobody may hand-mark a PASS.
3. Do not submit content infringing third-party rights; liability for such infringement rests with the submitter.
4. Violations lead to removal, isolation and a public record; existing hash receipts are retained as factual records and never deleted.

## 五、边界坦诚 · Honest Boundaries

沙盒内一切验证均为**理论工况仿真研究**，不替代船级社认证、海工国标、ASME 实体工程检验；项目不对任何提交成果作工程落地担保。

All verification inside the sandbox is **theoretical sea-state simulation research**; it replaces neither class-society certification, nor national marine standards, nor ASME physical inspection. The project gives no warranty of engineering deployment for any submission.

## 六、协议变更 · Amendments

本协议修订时更新版本号并记入 DevLog；重大变更提前 30 天在仓库公示，公示期内的既有提交按旧版协议处理。

Amendments bump the version and are logged in the DevLog; major changes are announced 30 days in advance, and in-flight submissions are governed by the prior version.
