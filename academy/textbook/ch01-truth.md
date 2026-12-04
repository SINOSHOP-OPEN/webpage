> 单章拆分产物 ｜ 来源：curriculum_full_V1.1.md ｜ 版本 V1.1（2026-12-04）

# 第1章｜防造假约束：可复现断言与EXIT码判定

> 
> 本章属于【求真篇】第一课
> **学习目标**
> 
> 
> 1. 理解为什么AI文案不能直接当做工程结论；掌握EXIT码判定规则。
> 2. 运行最小版SV‑001浮体波浪载荷物理断言仿真代码。
> 3. 掌握证据三元组概念，看懂脚本输出。
> 4. 识别BLOCKED异常场景：数据源缺失、脚本崩溃。

> 
> 前置准备：本地Python3环境，无需第三方pip包，使用标准库。
> 教学样例说明：下面脚本为**教学最小演示版本**；生产环境完整断言在公开仓库`Sinoport‑public`，SV‑001。

## 1.1 为什么不能靠大模型口头下工程结论
业务场景锚点：本章 SV‑001 断言归属 SINOPORT 悬浮港项目。物理背景：浮式悬浮港模块在波浪环境下，校验响应指标是否在设计阈值以内，是海上浮式港口基础安全断言。现实工程提醒：教学样例为脱敏简化模型；完整基准仿真工况存放在 Sinoport‑public 仓库 B 级受控材料，签署 CLA 之后可获取。

大语言模型擅长**写文案、描述概念、组织叙事**，但是没有运行物理仿真，就可以自信输出工程结论，产生幻觉。

> 
> 示例幻觉场景：AI直接输出：“浮体在海况下波浪载荷满足设计，PASS”，**没有运行任何仿真计算**。
> 学堂铁律：**人可以写文案，但不能写 PASS。PASS只来自脚本运行退出码。**
> 重要边界：脚本断言通过，**仅代表给定公开样例工况仿真通过；不等于现实实体工程验收合格。**

## 1.2 状态码定义：EXIT‑0 / EXIT‑1 / BLOCKED

| 返回状态 | 含义 |
| --- | --- |
| `EXIT=0` | PASS（断言通过）：脚本完整运行，物理条件满足 |
| `EXIT=1` | FAIL（断言失败）：脚本完整运行，物理条件不满足 |
| `BLOCKED` | 不可判定：数据源缺失、脚本异常崩溃，无法得出PASS/FAIL |

## 1.3 最小可运行仿真样例 SV‑001（浮体波浪压力响应断言）

保存为 `sv001_demo.py`

```
#!/usr/bin/env python3
# 【教学演示样例，不等于生产仓库Sinoport-public正式断言，仅用于学堂课程练习】
"""
SV‑001 DEMO：浮体模块在公开海况下波浪压力响应
教学演示版本，仅用于课程学习
"""
import json
import sys
import hashlib

def get_file_sha256(filepath: str) -> str:
    """计算数据源文件SHA256哈希"""
    h = hashlib.sha256()
    with open(filepath, "rb") as f:
        h.update(f.read())
    return h.hexdigest()

def sv001_assert(case_file: str):
    try:
        # 读取仿真工况输入
        with open(case_file, "r", encoding="utf‑8") as fp:
            case = json.load(fp)
        source_sha = get_file_sha256(case_file)

        # ========== 物理断言逻辑（教学简化）==========
        wave_pressure_max = case["wave_pressure_max"]
        threshold = 12000  # 断言阈值：最大波浪压力不超过12000Pa
        assertion_ok = bool(wave_pressure_max <= threshold)
        # ============================================

        assertion_id = "SV‑001"
        if assertion_ok:
            exit_code = 0
        else:
            exit_code = 1

        # 输出证据三元组
        result = {
            "assertion_id": assertion_id,
            "exit_code": f"EXIT={exit_code}",
            "source_sha256": source_sha
        }
        print(json.dumps(result, indent=2, ensure_ascii=False))
        sys.exit(exit_code)

    except FileNotFoundError:
        print(json.dumps({"assertion_id":"SV‑001","status":"BLOCKED","msg":"数据源文件缺失"}))
        sys.exit(2)
    except Exception as e:
        print(json.dumps({"assertion_id":"SV‑001","status":"BLOCKED","msg":f"脚本异常崩溃:{str(e)}"}))
        sys.exit(2)

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("usage: python sv001_demo.py ./sv001_case.json")
        sys.exit(2)
    sv001_assert(sys.argv[1])
```

配套工况文件 `sv001_case.json`（C级公开样例）

```
{
  "case_name":"SV‑001 公开教学样例海况",
  "wave_pressure_max": 9500
}
```

### 运行命令

```
python sv001_demo.py sv001_case.json
```

✅样例输出（EXIT=0 PASS）

```
{
  "assertion_id": "SV‑001",
  "exit_code": "EXIT=0",
  "source_sha256": "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx"
}
```

修改json内`wave_pressure_max`改为`13000`，再次运行得到`"exit_code":"EXIT=1"`。
删除`sv001_case.json`，运行脚本输出`BLOCKED`。

## 1.4 证据三元组

> 
> 三元组 = `断言ID` + `脚本退出码` + `数据源SHA‑256哈希`
> 缺少任意一项，结论标记`INVALID`，不计入审计台账。

```
{
  "assertion_id": "SV‑001",
  "exit_code": "EXIT=0",
  "source_sha256": "75ac23456789abcdefxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx"
}
```

## 1.5 三种异常实操演示

1. **删除工况文件 → FileNotFoundError → BLOCKED**
2. **修改json语法错误，脚本崩溃 → BLOCKED**
3. **压力超过阈值 → EXIT=1 FAIL**

> 
> 原则：宁可输出BLOCKED，绝不编造PASS。

## 1.6 常见误区汇总

1. ❌误区：AI推演逻辑通顺就可以手写PASS

> 
> ✅纠正：必须运行仿真脚本拿到退出码。

2. ❌误区：历史跑通本次不用跑

> 
> ✅纠正：工况文件一变，必须重新运行。

3. ❌误区：BLOCKED等于测试失败

> 
> ✅纠正：BLOCKED是**无法判定**，不等同FAIL。

## 本章课后思考题

1. 简述为什么文案不能替代仿真脚本PASS结论？
2. EXIT‑0、EXIT‑1、BLOCKED各自含义？
3. 证据三元组由哪三部分组成？

## 本章实操作业

1. 复制上面两段代码保存本地，运行SV‑001教学demo；
2. 修改`wave_pressure_max`数值，分别模拟小海况、暴风海况，观察EXIT=0与EXIT=1两种输出；
3. 删除工况文件，观察BLOCKED输出；
4. 复制完整脚本输出，写下完整证据三元组记录。

> 
> 下一章：第2章 DevLog与哈希存证体系

---
