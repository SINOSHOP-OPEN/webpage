# SINOSHOP AI 开放学堂教材 V1.2 · 公开包

> 版本：V1.2（2026-12-04）｜在线地址：https://open.sinoshop.org/academy/textbook/
> 历史版本 V1.0 / V1.1 均保留，不覆盖。

## 文件说明

- `curriculum_full_V1.2.md`：总合集，阅读与归档源文件。
- `ch01-truth.md` ～ `ch09-aigc-specs.md`：九个单章；第9章为 V1.2 新增。
- `appendix-ai-legion.md`：附录 A，AI 军团开发者参考（选读）。
- `spec_card_C_public.json`：C 级公开外观规格卡。
- `verify_spec_card.py`：规格卡一致性校验样例，输出 EXIT=0 / EXIT=1 / BLOCKED。
- `web/`：与线上 `/academy/textbook/` 一致的静态页面，可直接本地预览。
- `MANIFEST.sha256`：交付文件指纹。

## 判定总则

人可以写文案，但不能写 PASS。PASS 仅由脚本 EXIT=0 判定；数据源缺失标记 BLOCKED。

## 边界

仅公开 C 级资料。实现层参数、材料配比、控制律、标定值、成本数据与 A/B 级受控资料不在本包内。所有代码样例均为教学演示，不等同于生产仓库正式断言；仿真通过不等于实体工程验收。
