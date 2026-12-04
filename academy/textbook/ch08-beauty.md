> 单章拆分产物 ｜ 来源：curriculum_full_V1.1.md ｜ 版本 V1.1（2026-12-04）

# 第8章｜海洋家园共建总览与毕业标准

> 
> 本章属于【寻美篇】第二课
> **学习目标**
> 
> 
> 1. 理解海洋家园六步主链条：海生电‑电养船‑船搭桥‑桥造城‑城惠民‑众生安；
> 2. 掌握工程师三阶段成长路径：小小工程师｜青年工程师｜老工程师；
> 3. 明确三阶课程综合毕业标准（求真·向善·寻美全部达标，必须完成SV‑001本地仿真复现实操）；
> 4. 公开任务看板SV系列工况认领指南；
> 5. 共同体精神与工程实践边界。

> 
> 前置准备：1‑7章全部完成，本地完整跑通SV‑001全套demo代码。

## 8.1 海洋家园六步主链条

> 
> 海生电 · 电养船 · 船搭桥 · 桥造城 · 城惠民 · 众生安

1. **海生电**：潮汐波浪能浮式发电平台，从海洋获取清洁能源；
2. **电养船**：海洋能动力运输、施工船舶，作为海上移动作业载体；
3. **船搭桥**：以船舶为施工载体，搭建跨海悬浮隧道、浮桥；
4. **桥造城**：港‑桥‑隧‑岛形成海上城市骨架；
5. **城惠民**：人居、文旅、养殖、生态模块落地；
6. **众生安**：真善美伦理守护，碳硅共生，人与海洋长久和谐共存。

> 
> 全部链条现阶段均为**开源仿真原型体系，不等同实体工程落地产品**；每一环对应学堂SV系列仿真断言任务。

## 8.2 三阶段工程师成长路径（每阶段绑定仿真实操要求）

### 阶段一：小小工程师

- 目标：掌握可复现仿真基础，理解EXIT码、证据三元组；
- 实操硬性要求：本地完整跑通SV‑001，能够输出完整证据三元组；读懂BLOCKED异常；
- 能力：可以运行公开样例仿真，看懂仿真输出，完成课程全部课后作业。

### 阶段二：青年工程师

- 目标：可以修改公开仿真工况，迭代参数，提交演习沙盒；
- 实操硬性要求：可以独立生成标准化仿真提交包，按照Issue模板提交沙盒，读懂流水线✅/⚠️/❌输出；理解A/B/C分级，提交前材料自检；
- 能力：完成仿真迭代，识别AI输出风险，写出合规仿真报告。

### 阶段三：老工程师

- 目标：读懂整套断言体系，参与维护断言脚本、工况样例，做复核研判；
- 实操硬性要求：能够阅读断言源码，识别仿真逻辑缺陷；参与沙盒提交结果人工研判；理解DevLog全链路存证；
- 能力：评审仿真提交合理性，维护公开层C级仿真样例，守住“人可以写文案，但不能写PASS”的底线。

## 8.3 三阶课程综合毕业标准（求真·向善·寻美全部达标）

> 
> ⚠️**毕业不看考试分数，看可复现代码实操完成情况**，全部条件必须同时达成：
> V1.1 更新：至少跑通 SV‑001 + SV‑002 两套教学仿真；其余 SV 任务任选一套完成演习沙盒模拟提交。

### 📘求真篇毕业条件（1‑3章）

1. ✅本地完整运行SV‑001全套仿真demo，复现`EXIT=0 / EXIT=1 / BLOCKED`三种状态；
2. ✅可以计算SHA‑256哈希，理解证据三元组、evidence_bundle证据包篡改检测；
3. ✅掌握A/B/C三级分级规则，会做提交前材料自检。

### 📗向善篇毕业条件（4‑6章）

1. ✅理解AI工程协同风险，知道AI篡改工况带来结果污染；
2. ✅掌握机器不做审判伦理原则，仿真输出完整披露工况，会写标准免责口径；
3. ✅能够生成沙盒仿真提交包，理解演习沙盒流水线三种判定输出；

### 📕寻美篇毕业条件（7‑8章）

1. ✅能够生成合规仿真报告展示片段，识别绝对化夸大文案风险；
2. ✅理解海洋家园六步链条定位，明白全部内容属于开源仿真原型。

> 
> 毕业产出物清单：
> 
> 
> 1. SV‑001 与 SV‑002 全套运行日志，包含不同工况下证据三元组输出；
> 2. 一份自己修改参数后的仿真提交包（Task‑ID 可为 SV‑001~SV‑006 任一）；
> 3. 一份自动生成的HTML仿真报告片段。

## 8.4 公开任务看板SV系列工况认领实操说明

> 
> SV‑001、SV‑002…SV‑006公开任务看板。

### 简易任务认领演示代码模板 `claim_task_demo.py`

```
#!/usr/bin/env python3
# 【教学演示样例，不等于生产仓库Sinoport-public正式断言，仅用于学堂课程练习】
"""任务认领演示：复制公开SV‑001样例，修改工况，准备仿真迭代"""
import json
# 读取公开C级样例
with open("sv001_case.json","r",encoding="utf‑8") as f:
    base_case = json.load(f)

# 学员自主迭代工况参数
student_case = base_case.copy()
student_case["wave_pressure_max"] = 10500 # 修改迭代参数

with open("./student_case.json","w",encoding="utf‑8") as f:
    json.dump(student_case,f,indent=2)

print("✅已生成学员迭代工况 student_case.json")
print("下一步：组装沙盒提交包manifest.json，提交演习沙盒")
```

运行后，基于公开样例修改参数，组装提交包，通过Issue提交演习沙盒。

## 8.5 共同体精神与边界重申

> 
> 观天之道，执天之行。贞忠昭日月，惠民播春秋。

重要边界再次强调：

> 
> 学堂全部内容均为**开源仿真原型集合；脚本仿真通过 ≠ 实体工程验收**。工程实体落地还需要实体模型试验、船级社、国标等完整现实工程流程。

## 本章课后思考题

1. 简述海洋家园六步主链条。
2. 小小/青年/老工程师三阶段分别对应的实操硬性要求是什么？
3. 课程毕业的核心产出物有哪三项？

## 本章实操作业（毕业综合作业）

1. 完成1‑7章全部实操作业；
2. 使用`claim_task_demo.py`，迭代一组SV‑001工况参数；
3. 组装完整沙盒仿真提交包；
4. 运行报告生成脚本输出一份合规仿真HTML报告；
5. 整理全部运行日志、证据三元组作为毕业实操产出。

## 8.6 SV‑002~SV‑006 教学脚本与 C 级脱敏样例（V1.1 新增）

> 全部脚本仅使用 Python 标准库。为遵守公开层脱敏要求，物理量教学样例统一采用**归一化比值/相对指标**，不出现裸工程尺寸；真实工程阈值与实现参数只在 Sinoport‑public 生产断言或受控材料中维护。

### SV‑002 涡激振动 VIV 归一化幅值校验（SINOSFT 悬浮隧道锚索）
```python
#!/usr/bin/env python3
# 【教学演示样例，不等于生产仓库Sinoport-public正式断言，仅用于学堂课程练习】
"""SV‑002 DEMO：锚索涡激振动归一化幅值校验"""
import json, sys, hashlib

def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        h.update(f.read())
    return h.hexdigest()

def main(case_file):
    try:
        with open(case_file, "r", encoding="utf‑8") as f:
            case = json.load(f)
        ratio = case["viv_amplitude_ratio"]
        threshold = 0.12
        ok = ratio <= threshold
        print(json.dumps({"assertion_id":"SV‑002","exit_code":f"EXIT={0 if ok else 1}","source_sha256":sha256_file(case_file)}, ensure_ascii=False, indent=2))
        sys.exit(0 if ok else 1)
    except FileNotFoundError:
        print(json.dumps({"assertion_id":"SV‑002","status":"BLOCKED","msg":"数据源文件缺失"}, ensure_ascii=False))
        sys.exit(2)
    except Exception as e:
        print(json.dumps({"assertion_id":"SV‑002","status":"BLOCKED","msg":f"脚本异常:{e}"}, ensure_ascii=False))
        sys.exit(2)

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("usage: python sv002_demo.py sv002_case.json")
        sys.exit(2)
    main(sys.argv[1])
```
```json
{"case_name":"SV‑002 教学样例｜悬浮隧道锚索VIV归一化幅值","viv_amplitude_ratio":0.085}
```

### SV‑003 浮体工作高度保持校验（TIDE 潮汐发电）
```python
#!/usr/bin/env python3
# 【教学演示样例，不等于生产仓库Sinoport-public正式断言，仅用于学堂课程练习】
"""SV‑003 DEMO：潮汐发电浮体工作高度偏移比值校验"""
import json, sys, hashlib

def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        h.update(f.read())
    return h.hexdigest()

def main(case_file):
    try:
        with open(case_file, "r", encoding="utf‑8") as f:
            case = json.load(f)
        offset = abs(case["draft_offset_ratio"])
        threshold = 0.40
        ok = offset <= threshold
        print(json.dumps({"assertion_id":"SV‑003","exit_code":f"EXIT={0 if ok else 1}","source_sha256":sha256_file(case_file)}, ensure_ascii=False, indent=2))
        sys.exit(0 if ok else 1)
    except FileNotFoundError:
        print(json.dumps({"assertion_id":"SV‑003","status":"BLOCKED","msg":"数据源文件缺失"}, ensure_ascii=False))
        sys.exit(2)
    except Exception as e:
        print(json.dumps({"assertion_id":"SV‑003","status":"BLOCKED","msg":f"脚本异常:{e}"}, ensure_ascii=False))
        sys.exit(2)

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("usage: python sv003_demo.py sv003_case.json")
        sys.exit(2)
    main(sys.argv[1])
```
```json
{"case_name":"SV‑003 教学样例｜潮汐发电浮体吃水偏移比值","draft_offset_ratio":0.22}
```

### SV‑004 动态载荷抵消残余比值校验（SINOSFT 重载工况）
```python
#!/usr/bin/env python3
# 【教学演示样例，不等于生产仓库Sinoport-public正式断言，仅用于学堂课程练习】
"""SV‑004 DEMO：动态载荷抵消残余位移比值校验"""
import json, sys, hashlib

def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        h.update(f.read())
    return h.hexdigest()

def main(case_file):
    try:
        with open(case_file, "r", encoding="utf‑8") as f:
            case = json.load(f)
        resid = case["residual_displacement_ratio"]
        threshold = 0.07
        ok = resid <= threshold
        print(json.dumps({"assertion_id":"SV‑004","exit_code":f"EXIT={0 if ok else 1}","source_sha256":sha256_file(case_file)}, ensure_ascii=False, indent=2))
        sys.exit(0 if ok else 1)
    except FileNotFoundError:
        print(json.dumps({"assertion_id":"SV‑004","status":"BLOCKED","msg":"数据源文件缺失"}, ensure_ascii=False))
        sys.exit(2)
    except Exception as e:
        print(json.dumps({"assertion_id":"SV‑004","status":"BLOCKED","msg":f"脚本异常:{e}"}, ensure_ascii=False))
        sys.exit(2)

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("usage: python sv004_demo.py sv004_case.json")
        sys.exit(2)
    main(sys.argv[1])
```
```json
{"case_name":"SV‑004 教学样例｜动态载荷抵消残余位移比值","residual_displacement_ratio":0.041}
```

### SV‑005 隧道应急疏散时序校验（SINOSFT）
```python
#!/usr/bin/env python3
# 【教学演示样例，不等于生产仓库Sinoport-public正式断言，仅用于学堂课程练习】
"""SV‑005 DEMO：悬浮隧道应急疏散总耗时校验"""
import json, sys, hashlib

def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        h.update(f.read())
    return h.hexdigest()

def main(case_file):
    try:
        with open(case_file, "r", encoding="utf‑8") as f:
            case = json.load(f)
        total = case["total_evacuation_s"]
        threshold = 480
        ok = total <= threshold
        print(json.dumps({"assertion_id":"SV‑005","exit_code":f"EXIT={0 if ok else 1}","source_sha256":sha256_file(case_file)}, ensure_ascii=False, indent=2))
        sys.exit(0 if ok else 1)
    except FileNotFoundError:
        print(json.dumps({"assertion_id":"SV‑005","status":"BLOCKED","msg":"数据源文件缺失"}, ensure_ascii=False))
        sys.exit(2)
    except Exception as e:
        print(json.dumps({"assertion_id":"SV‑005","status":"BLOCKED","msg":f"脚本异常:{e}"}, ensure_ascii=False))
        sys.exit(2)

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("usage: python sv005_demo.py sv005_case.json")
        sys.exit(2)
    main(sys.argv[1])
```
```json
{"case_name":"SV‑005 教学样例｜悬浮隧道应急疏散总耗时","total_evacuation_s":360}
```

### SV‑006 隧道活塞效应通风校验（SINOSFT）
```python
#!/usr/bin/env python3
# 【教学演示样例，不等于生产仓库Sinoport-public正式断言，仅用于学堂课程练习】
"""SV‑006 DEMO：隧道活塞效应最大风速比值校验"""
import json, sys, hashlib

def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        h.update(f.read())
    return h.hexdigest()

def main(case_file):
    try:
        with open(case_file, "r", encoding="utf‑8") as f:
            case = json.load(f)
        ratio = case["tunnel_wind_ratio"]
        threshold = 1.25
        ok = ratio <= threshold
        print(json.dumps({"assertion_id":"SV‑006","exit_code":f"EXIT={0 if ok else 1}","source_sha256":sha256_file(case_file)}, ensure_ascii=False, indent=2))
        sys.exit(0 if ok else 1)
    except FileNotFoundError:
        print(json.dumps({"assertion_id":"SV‑006","status":"BLOCKED","msg":"数据源文件缺失"}, ensure_ascii=False))
        sys.exit(2)
    except Exception as e:
        print(json.dumps({"assertion_id":"SV‑006","status":"BLOCKED","msg":f"脚本异常:{e}"}, ensure_ascii=False))
        sys.exit(2)

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("usage: python sv006_demo.py sv006_case.json")
        sys.exit(2)
    main(sys.argv[1])
```
```json
{"case_name":"SV‑006 教学样例｜隧道活塞效应最大风速比值","tunnel_wind_ratio":0.92}
```

> 🎓课程全部正文结束！
> 👉附录A：SINOSHOP AI军团开发者参考（Agent开发选读，非必修）

---
