> 单章拆分产物 ｜ 来源：curriculum_full_V1.2.md ｜ 版本 V1.2（2026-12-04）

# 第9章｜工程模块规格资料与 AIGC 可视化训练（V1.2 新增）

> 本章定位：把**已经公开的工程模块外观规格**整理成 AIGC 学院可直接取用的训练资料，让视觉创作锚定真实空间骨架，而不是凭想象生成海工结构。
> 数据边界：只收录 C 级公开资料与唯一逐字授权的外观构成等式；实现层参数、材料配比、控制律、标定值、成本数据、A/B 级受控资料一律不进入本章。
> 判定总则：**人可以写文案，但不能写 PASS。PASS 仅由脚本 EXIT=0 判定；数据源缺失标记 BLOCKED。**

## 9.1 为什么 AIGC 训练需要规格资料

生成模型擅长光影与构图，不擅长记住构件之间的空间约束。没有规格资料约束时，同一座浮桥在不同画面里会出现：水道数量变化、防波堤与隧道左右互换、隧道截面比例失真、位置敏感构件漂移到错误一侧。

规格资料的作用不是"教模型造桥"，而是给训练与验收提供**可核对的外观锚点**：

1. 画面里有什么构件、各在什么相对位置；
2. 哪些尺寸是已公开外观数据，可以直接写进说明；
3. 哪些内容属于实现层，任何输出都不得披露；
4. 一张图是否达到"教学演示样例"，由溯源与脚本判定，不由文案判定。

## 9.2 C 级公开外观规格卡（AIGC 可直接取用）

> 下表全部来自已公开的 C 级场景资料，仅描述外观可见规格与空间关系；**不得据此推导未授权的组合、闭合关系或实现参数**。

| 类别 | 外观规格 | 画面要点 |
| --- | --- | --- |
| 海面浮桥总宽 | 1188米 | 横向九段对称铺开，左右镜像 |
| 外侧消浪发电防波堤 | 各宽300米 | 红树林阵列 + 风电装置，位于最外两侧 |
| 外侧水道 | 各宽3米 | 位于防波堤与外侧生活隧道之间 |
| 内侧水道 | 各宽7.5米 | 位于生活隧道与中央交通隧道之间 |
| 生活区透明外壳隧道 | 长轴189米、短轴36米 | 扁椭圆轮廓，居中两侧对称 |
| 中央交通区透明外壳隧道 | 长轴189米、短轴36米 | 扁椭圆轮廓，位于正中 |
| 标准模块统一长度 | 节拍27米 | 沿轴向等节拍重复 |
| 标准连接件统一长度 | 节拍3米 | 模块之间的连接段 |
| 标准直通管 | 外径21米 | 圆管段，与扁椭圆主隧道区分 |
| 氢能产气浮升救生舱 | 直径3米、高3米 | 圆桶形，布置于救生平台 |
| 防波堤横向三分带 | 金字塔段 + 红树林段 + 花园段 | 三段各占一带，金字塔位于迎海侧 |

**唯一逐字授权的组合层例外（仅作外观场景参考）**：

> 海面浮桥宽1188米，包括左悬浮红树林消浪发电防波堤宽300米+左2水道宽3米+左生活区透明外壳隧道（长轴189米高短轴36米）+左1水道宽7.5米+中间交通区透明外壳隧道（长轴189米高短轴36米）+右1水道宽7.5米+右生活区透明外壳隧道（长轴189米高短轴36米）+右2水道宽3米+右悬浮红树林消浪发电防波堤宽300米。

使用规则：上面这句等式可以逐字引用；**不要把它拆开重新推导、外推或与其他规格拼成新的闭合关系**。除此之外，任何规格之间的推算都不属于公开层。

## 9.3 不可公开禁区（A/B/C 分级）

| 等级 | AIGC 可用性 | 内容范围 |
| --- | --- | --- |
| C 级公开 | 可直接用于训练与二次创作 | 总体平面布局、功能分区、场景关系、概念剖面、已脱敏外观规格图 |
| B 级受控 | 签署贡献者协议并审核后申请 | 更精确结构关系、接口位置、基准模块空间关系参考 |
| A 级核心 | 不向 AIGC 学员开放 | 主体承压壳体详细结构、实现层参数、控制律、标定值与成本数据 |

**任何输出中禁止出现的类别**：

- 主体承压壳体壁厚、内部分舱细节与承载/阻尼实现机理；
- 材料配比、控制律、标定值、内部代号；
- 救生舱配置数量、浮升通道与外壳支承的精确关系；
- 平台起伏的振幅与周期、缓坡段长度与潜深的精确数值；
- 泊位数量、稳性参数、真实成本数据；
- 三大核心技术的实现层内容——只可定性提及名称，不可展开。

## 9.4 视觉真伪红线与强制溯源

AIGC 在学堂里的合法工作范围是**渲染、光影、材质、视角、构图美化**。几何外形、构件尺寸、拓扑结构锁定上游模型，不允许修改。

- **几何真实**：画面中每一处构件，必须能在工程白模库定位对应实体；禁止凭空生成不存在的海工结构。
- **仿真可复现**：对应实体须跑通代码仿真并取得 EXIT=0；仅有历史报告、依赖缺失、断言失败均不算 PASS。
- **强制溯源**：生产日志、图片说明、页面旁注三者统一挂载模型编号 + 断言 ID + 仿真回执；缺一不准上架。

对外发布图的强制标注模板：

> 此图基于模型编号 [MDL-XXXX] 生成，对应断言 ID [AS-XXXX]，仿真判定结果为 EXIT=0

编号派生规则：`MDL-<实体文件 SHA-256 前8位>`、`AS-<断言脚本 SHA-256 前8位>`，由脚本从真实文件自动派生，**禁止手写或臆造编号**。

作品分级标注三选一：`概念草图` / `教学演示样例` / `已复现验证结果`。只有同时具备工程模型与 EXIT=0 断言回执的作品，才可标为"教学演示样例"；其余一律不得冒充。

## 9.5 退化案例：位置敏感构件的漂移

反面教材：生成式视频对构件空间位置**没有硬保证**。首帧底图正确、提示词写了位置锁定，仍可能在后续帧里把迎海侧的位置敏感构件漂移到错误一侧。

正确处置：

1. 判定为 HOLD，**不得上架**，也不得用文案把漂移解释成"合理透视"；
2. 几何由脚本逐帧锚定，生成模型只做光影与材质；
3. 修正版重新走完整校验，通过后才按新版本归档；
4. 历史失败版本保留，不覆盖、不删除。

教学结论：**凡是位置敏感的构件，视频必须走脚本锚定几何的路线，不能只靠文字约束。**

## 9.6 标准 Prompt 模板（C 级公开版）

> 风格基准：极简 · 极光蓝 · 东方科技美学 · 工业设计渲染。
> 使用前先确认作品分级标注；所有模板均不含实现层参数。

**P-01 · 海面浮桥九段全景**

```
Wide cinematic aerial panorama of a modular floating sea bridge, 1,188 meters total width, strictly symmetrical nine-segment layout, long mangrove-covered floating breakwaters with wind turbines at both ends, narrow water channels, three flattened elliptical transparent shells arranged left / center / right with wide horizontal axis and low vertical profile, the central shell revealing a multi-lane transit hub where rail and road share one level, clean ramps descending toward the sea, aurora blue and pearl white palette, minimalist Eastern industrial design, dawn light, high-detail architectural visualization, no text, no numbers, no logos, no watermark
```

**P-02 · 悬浮隧道直通管剖视**

```
Sleek industrial cutaway visualization of a submerged transparent floating tunnel, flattened elliptical shell with wide horizontal axis and low vertical profile, translucent glazing revealing a single-level interior where railway tracks and road lanes run side by side, modular segments repeating along the tunnel axis at a precise rhythm, gentle submerged ramp toward a shore approach, soft aurora-blue illumination, clean technical lines, minimalist Eastern futurism, ultra-detailed architectural rendering, no text, no numbers, no logos, no watermark
```

**P-03 · 海上交通枢纽浮岛**

```
Industrial concept rendering of a modular offshore transport hub island, interlocking floating platform clusters with transparent residential and transit shells, direct interfaces to bridges and submerged tunnels, floating bus vessels gliding through dedicated water channels, mangrove-lined breakwater perimeter, aurora blue and pearl white palette, minimalist Eastern sci-fi architecture, precise modular geometry, dawn lighting, high-detail technical visualization, no text, no numbers, no logos, no watermark
```

**P-04 · 红树林消浪发电防波堤**

```
Technical visualization of a floating mangrove wave-damping and power-generating breakwater, long segmented floating units with dense mangrove arrays on the deck, small wind turbines and wave-energy converters integrated along the structure, subtle submerged foundation implied below the waterline, clean industrial lines, aurora blue ocean, soft sunrise light, minimalist Eastern ecological engineering, no text, no numbers, no logos, no watermark
```

**P-05 · 陆地引桥与缓坡入海**

```
Architectural visualization of a shore-to-sea transition bridge, rail tracks and road lanes at the same grade entering a floating bridge, a gentle descent ramp guiding a train smoothly below the sea surface into a transparent submerged tunnel, pedestrian side bridges connecting to floating living platforms, clean structural lines, aurora blue sky and sea, minimalist Eastern technology aesthetic, no text, no numbers, no logos, no watermark
```

**P-06 · 环浮桥慢速旋转龙船酒店**

```
Futuristic modular hotel pods arranged in a slow circular chain around a floating bridge, elongated capsule units with transparent observation decks, configurable train-like formation, observation and residential decks layered for clear circulation, aurora blue night lighting, sleek industrial design with Eastern elegance, calm ocean at dusk, no text, no numbers, no logos, no watermark
```

**P-07 · 主链条六节点概念图**

```
Minimalist infographic poster visualizing a six-stage ocean homeland value chain, from tidal energy platform to electric vessels, floating bridge, offshore city, public welfare and harmony, connected by a single flowing aurora-blue line, clean iconography, Eastern aesthetic, industrial precision, pearl white background, no text, no numbers, no logos, no watermark
```

**P-08 · 极光蓝夜景变体**

```
Night-time variant of a modular floating sea bridge with flattened elliptical transparent tunnels and mangrove breakwaters, aurora borealis glow reflected on calm water, cool blue and pearl white illumination, minimalist Eastern industrial design, clean silhouettes, cinematic wide composition, no text, no numbers, no logos, no watermark
```

## 9.7 规格卡一致性断言（教学演示）

规格卡 `spec_card_C_public.json` 是本章的练习输入。校验脚本只做三件事：检查唯一授权等式是否逐字一致、检查外观字段是否齐全、检查是否混入禁区词。它不推导新关系，也不替代工程断言。

```python
#!/usr/bin/env python3
# 【教学演示样例，不等于生产仓库Sinoport-public正式断言，仅用于学堂课程练习】
"""C 级规格卡一致性校验：逐字等式 + 字段齐全 + 禁区词零命中。"""
import hashlib
import json
import sys

CARD = "spec_card_C_public.json"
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
```

运行与三态判定：

```text
python verify_spec_card.py spec_card_C_public.json     # EXIT=0
python verify_spec_card.py spec_card_C_public.json 且把等式改一个字   # EXIT=1
python verify_spec_card.py 不存在的文件名                       # BLOCKED（退出码 2）
```

## 9.8 本章作业

1. 用 `spec_card_C_public.json` 跑通 `verify_spec_card.py`，记录 EXIT 码与源文件 SHA-256。
2. 复制一份规格卡，把唯一授权等式改动一个字，确认脚本输出 EXIT=1；说明为什么不能手改判定结果。
3. 选 P-01 或 P-02 生成一个概念图，按 9.4 的模板标注分级与免责声明；若没有工程模型与断言回执，只能标为"概念草图"。
4. 列出三项你打算交给 AIGC 的任务，逐项判断属于"允许美化"还是"改动几何"，并说明依据。
