> 单章拆分产物 ｜ 来源：curriculum_full_V1.1.md ｜ 版本 V1.1（2026-12-04）

# 第6章｜演习沙盒完整工作流

> 
> 本章属于【向善篇】第三课
> **学习目标**
> 
> 
> 1. 完整掌握闭环：`意识 → 想法 → 合作 → 修正 → 结果`，以SV‑001提交作为完整案例；
> 2. 掌握CLA贡献者协议的意义、签署前提；
> 3. 学会仿真任务Issue提交规范格式，会组装提交包；
> 4. 理解自动化核验流水线：提交包→脚本运行→三元组输出→DevLog归档；
> 5. 读懂三种结果标记：✅匹配 / ⚠️偏差待研判 / ❌BLOCKED；
> 6. 识别提交包常见错误。

> 
> 前置准备：1‑5章全部完成，拥有SV‑001全套demo脚本。

## 6.1 工程实践闭环：意识 → 想法 → 合作 → 修正 → 结果（SV‑001案例）

1. **意识**：了解浮体波浪载荷存在工程风险，想要做仿真验证；
2. **想法**：使用SV‑001断言，调整一组工况参数观察浮体响应；
3. **合作**：阅读沙盒规范，签署CLA，准备仿真提交包；
4. **修正**：初次运行得到EXIT=1，调整工况参数迭代；修复脚本报错，处理BLOCKED；
5. **结果**：仿真运行完成，输出证据三元组，提交到演习沙盒，写入DevLog存证。

### 提交包最小结构演示（代码生成样例）

`gen_submit_package.py`

```
#!/usr/bin/env python3
# 【教学演示样例，不等于生产仓库Sinoport-public正式断言，仅用于学堂课程练习】
"""生成演习沙盒仿真提交包最小样例"""
import json
import os
from datetime import datetime

submit_dir = "./submit_SV001_DEMO"
os.makedirs(submit_dir,exist_ok=True)

# 1.工况输入
case_data = {"case_name":"SV‑001‑SUBMIT‑DEMO","wave_pressure_max":9200}
with open(f"{submit_dir}/case.json","w",encoding="utf‑8") as f:
    json.dump(case_data,f,indent=2)

# 2.提交元信息 manifest.json（沙盒识别入口）
manifest = {
    "task_id":"SV‑001‑SUBMIT‑DEMO‑001",
    "assertion_id":"SV‑001",
    "submitter":"human‑demo",
    "submit_time_utc":datetime.utcnow().isoformat()+"Z",
    "description":"教学演示提交，仅仿真原型，不等同实体工程验收"
}
with open(f"{submit_dir}/manifest.json","w",encoding="utf‑8") as f:
    json.dump(manifest,f,indent=2)

print(f"✅已生成仿真提交包目录 {submit_dir}")
print("包含：case.json(工况), manifest.json(提交清单元数据)")
print("下一步：打包，按照Issue模板提交到演习沙盒")
```

运行后产出标准化提交包目录，这是沙盒自动化流水线识别输入。

## 6.2 CLA贡献者协议作用

- 约定贡献内容开源授权（Apache‑2.0）；
- 明确提交者对提交材料承担责任；
- 签署CLA之后，才有资格获取B级受控基准工况包；
- C级公开仿真提交不需要CLA也可以浏览查看，但提交仿真包、获取B级材料必须签署。

## 6.3 Issue提交模板规范（可直接复制）

> 
> Issue标题模板：`SANDBOX / SV‑001 / DEMO‑001`

```
## 演习沙盒仿真提交
- Task‑ID: SV‑XXX‑SUBMIT‑DEMO‑001
- Assertion‑ID: SV‑XXX
- 简要描述：【填写：SINOSFT / SINOPORT / TIDE 课题说明】
- 提交包：【上传压缩包 xxx.zip】

> 声明：本提交仅开源仿真原型，不等于实体工程验收。
```

## 6.4 沙盒自动化核验流水线（代码模拟流水线逻辑）

`sandbox_pipeline_demo.py`

```
#!/usr/bin/env python3
# 【教学演示样例，不等于生产仓库Sinoport-public正式断言，仅用于学堂课程练习】
"""模拟演习沙盒自动化流水线逻辑"""
import json
import os
import subprocess

submit_dir = "./submit_SV001_DEMO"
manifest_path = os.path.join(submit_dir,"manifest.json")
case_path = os.path.join(submit_dir,"case.json")

# 1读取提交元数据
with open(manifest_path,"r",encoding="utf‑8") as f:
    manifest = json.load(f)

print(f"=====沙盒流水线启动 task_id:{manifest['task_id']} =====")

# 2调用断言脚本，捕获退出码
result = subprocess.run(
    ["python3","sv001_demo.py",case_path],
    capture_output=True,text=True
)
exitcode = result.returncode
stdout = result.stdout

# 3解析脚本输出
try:
    out_json = json.loads(stdout)
except json.JSONDecodeError:
    out_json = {"status":"BLOCKED","msg":"脚本输出解析失败"}

# 4流水线判定映射
if exitcode ==0:
    verdict = "✅匹配"
elif exitcode ==1:
    verdict = "⚠️偏差待研判"
else:
    verdict = "❌BLOCKED"

pipeline_record = {
    "task_id":manifest["task_id"],
    "assertion_id":manifest["assertion_id"],
    "verdict":verdict,
    "script_output":out_json
}
print(json.dumps(pipeline_record,indent=2,ensure_ascii=False))

# 5输出记录写入DevLog
print("\n✅流水线完成，记录追加写入DevLog台账")
```

### 三种结果释义

多断言循环演示（支持 SV‑001~SV‑006）：

```python
#!/usr/bin/env python3
# 【教学演示样例，不等于生产仓库Sinoport-public正式断言，仅用于学堂课程练习】
"""多断言循环：按任务清单逐个读取 C 级样例并打印结果"""
import json
TASKS = [
    ("SV‑001", "sv001_case.json", "wave_pressure_max", 12000),
    ("SV‑002", "sv002_case.json", "viv_amplitude_ratio", 0.12),
    ("SV‑003", "sv003_case.json", "draft_offset_ratio", 0.40),
    ("SV‑004", "sv004_case.json", "residual_displacement_ratio", 0.07),
    ("SV‑005", "sv005_case.json", "total_evacuation_s", 480),
    ("SV‑006", "sv006_case.json", "tunnel_wind_ratio", 1.25),
]
for aid, path, key, threshold in TASKS:
    try:
        with open(path, "r", encoding="utf‑8") as f:
            case = json.load(f)
        value = case[key]
        verdict = "EXIT=0" if value <= threshold else "EXIT=1"
        print(aid, verdict, "value=", value, "threshold=", threshold)
    except FileNotFoundError:
        print(aid, "BLOCKED 数据源文件缺失")
```

| 标记 | 释义 |
| --- | --- |
| ✅匹配 | 脚本完整运行，`EXIT=0`，工况条件满足断言 |
| ⚠️偏差待研判 | 脚本完整运行，`EXIT=1`；物理条件不满足，需要人工研判工况合理性 |
| ❌BLOCKED | 脚本崩溃、文件缺失；无法给出PASS/FAIL判定 |

> 
> 重点：⚠️偏差待研判**不等于错误**，代表仿真条件下不满足断言，交由人分析是工况参数问题还是设计本身问题。

## 6.5 提交常见错误清单

1. manifest.json缺失、字段写错 →流水线识别失败，输出BLOCKED；
2. 提交包里面混入A级机密工况；CI扫描拦截；
3. 直接粘贴文本，没有标准化提交包；流水线无法自动运行脚本；
4. 不写task_id、assertion_id，无法关联对应断言。

## 6.6 完整闭环复盘示例

> 
> 学员生成提交包 → 签署CLA → Issue上传提交包 → 沙盒流水线运行仿真脚本 → 输出✅/⚠️/❌结果 → 记录写入DevLog → 人工研判反馈，学员拿到反馈修改工况，再次提交，完成迭代修正。

## 本章课后思考题

1. 演习沙盒完整五步闭环是什么？
2. manifest.json在提交包里起到什么作用？
3. ✅匹配 / ⚠️偏差待研判 / ❌BLOCKED三者含义分别是什么？⚠️偏差待研判是否等于“提交错误”？

## 本章实操作业

1. 运行`gen_submit_package.py`生成仿真提交包，看懂manifest.json；
2. 运行`sandbox_pipeline_demo.py`模拟沙盒流水线；修改case.json压力值分别制造✅匹配、⚠️偏差待研判；删除case.json制造❌BLOCKED；观察输出变化。
3. 抄写Issue仿真提交Issue模板。

> 
> 下一章：第7章｜碳硅共生数字UI与文案美学规范

---
