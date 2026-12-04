> 单章拆分产物 ｜ 来源：curriculum_full_V1.1.md ｜ 版本 V1.1（2026-12-04）

# 第7章｜碳硅共生数字UI与文案美学规范

> 
> 本章属于【寻美篇】第一课
> **学习目标**
> 
> 
> 1. 理解学堂设计理念：极简版面、克制留白、温润措辞；
> 2. 学会仿真结果页面的安全文案编写，规避夸大、绝对化表述；
> 3. 掌握canonical、hreflang元标签正确写法；
> 4. 学会仿真报告HTML片段生成代码样例，输出合规展示页面；
> 5. 识别页面文案的风险点：绝对化宣传、缺失免责、伪造PASS展示。

> 
> 前置准备：完成1‑6章，拥有SV‑001仿真输出JSON。

## 7.1 设计理念：极简版面、克制留白、温润措辞

面向海洋工程+碳硅共生的定位：

1. 版面：信息克制，不堆砌花哨特效；**证据优先，仿真原始输出优先展示**；
2. 措辞：温润客观，拒绝“100%完美、绝对安全”这类绝对化宣传；
3. 硬性底线：任何展示仿真结果的页面**必须附带免责声明**；不允许直接把BLOCKED手动改成PASS展示。

## 7.2 仿真报告HTML片段生成样例（python生成展示片段）

`gen_sim_report_html.py`

```
#!/usr/bin/env python3
# 【教学演示样例，不等于生产仓库Sinoport-public正式断言，仅用于学堂课程练习】
"""根据仿真脚本输出，自动生成合规仿真报告HTML片段
遵循美学规范，禁止手动改写判定结果，自动附带免责
"""
import json

# 来自SV‑001脚本真实输出（不允许人工改写exit_code）
sim_out = {
  "assertion_id": "SV‑001",
  "exit_code": "EXIT=0",
  "source_sha256": "75ac23456789abcdefxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx"
}

html_template = """
<div class="sim‑report‑card">
<h4>仿真断言 {aid} 运行报告</h4>
<ul>
<li>断言ID：{aid}</li>
<li>脚本退出码：{ec}</li>
<li>数据源SHA‑256：{sha}</li>
</ul>
<div class="disclaimer">
⚠️ 提示：本结果仅开源仿真原型；脚本通过仅代表样例工况仿真通过，不等同实体工程验收。
</div>
</div>
"""

render_html = html_template.format(
    aid=sim_out["assertion_id"],
    ec=sim_out["exit_code"],
    sha=sim_out["source_sha256"]
)

print("=====生成合规仿真展示HTML片段 =====")
print(render_html)

# ❌错误做法演示：人工强行改写exit_code为EXIT=0，伪造结果
fake_html_bad = html_template.format(aid="SV‑001",ec="EXIT=0",sha="fakehash")
print("\n=====❌禁止：人工伪造判定结果的错误样例（不能上线） =====")
print(fake_html_bad)
```

> 
> 核心约束：**展示层必须直接使用脚本原始输出JSON，不能人工改写exit_code。**

## 7.3 HTML元标签规范（canonical / hreflang）

### canonical（避免重复内容，指定页面权威地址）

```
<link rel="canonical" href="https://open.sinoshop.org/academy/ch07‑beauty.html" />
```

### hreflang（中英双语页面）

```
<link rel="alternate" hreflang="zh‑CN" href="https://open.sinoshop.org/academy/ch07‑beauty.html" />
<link rel="alternate" hreflang="en" href="https://open.sinoshop.org/academy/en/ch07‑beauty.html" />
```

## 7.4 文案风险识别清单（仿真页面自检）

页面/报告上线前逐项检查：

- 仿真结果展示直接来源于脚本输出，**没有人工修改EXIT状态**；
- 页面带有强制中英双语免责声明；
- 不存在“绝对安全、百分百可行、永不失效”等绝对化描述；
- 存在BLOCKED状态，页面就如实展示BLOCKED，不能美化伪装成PASS；
- canonical、hreflang元标签配置正确。

> 
> 呼应总原则：**宁可显示 BLOCKED，也不显示未经实跑的数据。**

## 7.5 中英文文案改写示例对比

| ❌错误（绝对化夸大） | ✅正确（客观克制） |
| --- | --- |
| 该浮体方案100%绝对安全，可以直接用于海上工程 | 在公开样例SV‑001仿真工况下断言通过；仅仿真原型，不等同实体工程验收 |

## 7.6 常见误区汇总

1. ❌误区：为页面好看，把BLOCKED手动改成PASS展示。

> 
> ✅纠正：页面必须原样展示脚本输出；BLOCKED如实展示。

2. ❌误区：仿真报告页面可以省略免责声明。

> 
> ✅纠正：所有展示仿真结果页面强制附带免责。

3. ❌误区：为宣传效果，使用“百分百、绝对安全”等绝对化措辞。

> 
> ✅纠正：使用客观、限定工况条件描述。

## 本章课后思考题

1. 学堂UI文案设计的三个核心理念是什么？
2. 仿真结果展示页面最重要一条硬性约束是什么？
3. canonical标签作用是什么？

海工业务文案正误对比：

| 错误（绝对化夸大，禁止使用） | 正确克制合规文案 |
| --- | --- |
| SINOSFT悬浮隧道方案100%绝对安全，可以直接海上建设 | 在 SV‑004 公开教学样例工况下动态载荷抵消断言通过；仅开源仿真原型，不等同实体工程验收。 |

## 本章实操作业

1. 运行`gen_sim_report_html.py`，对比合规报告与伪造结果的错误样例。
2. 修改sim_out，把exit_code改为`BLOCKED`，观察生成HTML如实展示BLOCKED。
3. 找出一段错误的夸大工程描述，改写成克制客观合规文案。

> 
> 下一章：第8章｜海洋家园共建总览与毕业标准

---
