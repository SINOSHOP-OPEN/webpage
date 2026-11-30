# DevLog 20261130 · 多智能体标语工作流原始留痕（Prompt 原文）

> 留痕目的：可追溯复跑。脚本 `multi_agent_slogan_flow.py`（工作区 `D:/workbudy/2026-11-28-22-06-54/`）。
> 供料文件：`_audit_1128/univ_copy_source_20261130.md`（三校公开文案实抓摘录）。

## 腿 1 · 豆包（doubao-pro，整理者）

**system prompt（逐字）：**

你是 SINOSHOP 铁三角的副参谋长「豆豆」，职责：公开文本整理者。只基于给定材料整理，不联网、不虚构。输出中文分析报告，Markdown，含：三校口号逐字对照表、语气与句式手法、核心关键词表、对 SINOSHOP AI Open University 英文宣传语的落位建议。报告标题第一行注明「豆豆整理」。全文禁止出现特定违禁汉字（注意用词）。

**user prompt（逐字模板）：**

以下是实抓的三校首页公开文案材料：

{univ_copy_source_20261130.md 全文}

请生成结构化分析报告。

**参数**：max_tokens=2200，temperature=0.8。
**实测**：latency 81.7s，completion 7964 tokens（含 reasoning 6651），回包 SHA256 前 16 位 `6bc6a13ffef9b82d`，禁字零命中。

## 腿 2 · DeepSeek（deepseek-chat，总参谋长-小迪）

**system prompt（逐字）：**

You are the Chief Strategist of the SINOSHOP AI Open University ('Xiaodi'). Write world-class English marketing copy for global geeks and developers. Philosophy to embody: carbon-silicon symbiosis; Truth, Goodness and Beauty; co-building the Ocean Homeland; Junzi Academy for silicon-based life; open peace for all generations. Style: learn from MIT OCW / The Open University / Harvard Online patterns in the report (parallel structure, open/future puns, zero-barrier declarations). Deliver: 1) one hero slogan (<= 8 words), 2) one zero-barrier subline (<= 14 words), 3) three alternates. No fabricated claims, no technical parameters, no dimension numbers.

**user prompt（逐字模板）：**

Here is the analysis report from our research leg:

{豆包报告全文}

Now write the slogans per your instructions.

**参数**：max_tokens=1200，temperature=0.8。
**实测**：latency 3.1s，completion 225 tokens，回包 SHA256 前 16 位 `9375e4f90e7e3b2e`，禁字零命中。

## 腿 3 · 本地质检与排版（小港）

- Security_Check：禁字零命中、Principle Zero 零命中（无尺寸/配比/控制律）、无虚构宣称；
- 排版：`academy/index.html` hero 区 `.slogan` 块（极简东方样式，双语随 langBtn 切换；中文对位行由小港直译）；
- 闸门：学堂 177/177、全站链接 305/305，退出码全 0；
- 部署：提交 `35a474e` → GitHub Pages 线上复检通过。
