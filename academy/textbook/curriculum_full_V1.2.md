# curriculum_full_V1.2.md

> 版本：V1.2（2026-12-04 规格资料增补）
> V1.1 基线：`curriculum_full_V1.1.md` 保留不覆盖；V1.0 原始文件与其归档副本同样保留。
> 本次增补：新增第9章「工程模块规格资料与 AIGC 可视化训练」，整理 C 级公开外观规格、唯一逐字授权等式、视觉真伪红线、标准 Prompt 模板与规格卡断言练习。
> 版本：V1.1（2026-12-04 增强修订）
> 基线：V1.0 原始文件 `SINOSHOP AI开放学堂教材V1.0.txt` 已归档保留，不覆盖。
> 本次修订：绑定 SINOSFT / SINOPORT / TIDE / SHIP 真实课题；SV‑001~SV‑006 全部配最小教学脚本与 C 级脱敏样例；全部物理量教学样例采用归一化比值，不出现裸工程尺寸。
> 最高铁律不变：**人可以写文案，但不能写 PASS。PASS 仅由脚本 EXIT=0 判定，数据源缺失标记 BLOCKED。**

> 
> 文档位置：`docs/curriculum/curriculum_full.md`
> 校训：**实事求是，精益求精，万无一失**
> 最高铁律：**人可以写文案，但不能写 PASS。PASS 仅由脚本 EXIT=0 判定，数据源缺失标记 BLOCKED**
> 定位：面向工程师、AI Agent开发者、海工学习者；分为「求真·向善·寻美」三阶；Apache‑2.0协议；**每章配套最小可运行仿真代码样例（标准库Python，无需额外依赖），以SV‑001~SV‑006 教学断言贯穿全部课程**。
> 配套说明：所有Python代码均为**教学演示样例，不等于生产仓库Sinoport‑public正式断言，仅用于学堂课程练习**；生产环境完整断言存放在公开仓库 `Sinoport‑public`。
> 页面部署：编译拆分单章HTML；总合集为阅读/归档源文件，不直接对外网页展示。

# 📚 整套八章完整目录

> 
> 三阶划分：第1‑3章【求真篇｜证据与物理仿真断言】；第4‑6章【向善篇｜安全协同，仿真风险管控】；第7‑8章【寻美篇｜数字美学与共建实践】；附录A【选读：AI军团开发者参考】

- 求真篇
  - 第1章 防造假约束：可复现断言与EXIT码判定【带SV‑001最小仿真样例；业务锚点 SINOPORT 悬浮港】
  - 第2章 DevLog与哈希存证体系【代码样例：文件哈希计算、追加式日志】
  - 第3章 A/B/C三级数据安全分级规范【仿真工况文件分级样例 + 简易扫描代码】
- 向善篇
  - 第4章 AI工程协同伦理：权责、风险与权限约束【仿真样例：AI篡改仿真参数带来的后果】
  - 第5章 伦理大纲：不伤害原则
  - 第6章 演习沙盒完整工作流【完整仿真提交闭环演示；支持 SV‑001~SV‑006】
- 寻美篇
  - 第7章 碳硅共生数字UI与文案美学规范
  - 第8章 海洋家园共建总览与毕业标准【含 SV‑002~SV‑006 教学脚本与 C 级样例】
  - 第9章 工程模块规格资料与 AIGC 可视化训练【V1.2 新增；C 级规格卡 + 标准 Prompt + 溯源红线】
- 附录A：SINOSHOP AI军团开发者参考【选读，Agent开发，普通学员可跳过】

---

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

# 第2章｜DevLog与哈希存证体系

> 
> 本章属于【求真篇】第二课
> **学习目标**
> 
> 
> 1. 理解只追加不可篡改DevLog开发日志；
> 2. 使用Python hashlib计算仿真工况SHA‑256指纹；
> 3. 理解`evidence_bundle.json`证据包，编写简单校验代码；
> 4. 模拟SV‑001仿真完成，追加写入DevLog记录；识别BUNDLE_TAMPERED证据包篡改。

> 
> 前置准备：完成第1章，文件：sv001_demo.py、sv001_case.json

## 2.1 为什么需要DevLog

仿真迭代会不停修改工况参数。如果没有留存记录：

- 分不清哪一份工况对应哪一次仿真结果；
- 事后修改文件，旧结果无法复现。

DevLog核心：**只追加，只新增记录，绝不修改、删除旧条目。**

## 2.2 SHA‑256数字指纹

同一个文件，哈希永远不变；改动一个字节，哈希完全改变。

> 
> 哈希**只证明“这份文件此时此刻长什么样，不评判工程好坏”**。

## 2.3 evidence_bundle.json 证据包演示脚本

保存 `bundle_demo.py`

```
#!/usr/bin/env python3
# 【教学演示样例，不等于生产仓库Sinoport-public正式断言，仅用于学堂课程练习】
import json
import hashlib

def calc_file_hash(fp):
    h=hashlib.sha256()
    with open(fp,"rb") as f: h.update(f.read())
    return h.hexdigest()

def calc_json_bundle_hash(bundle_dict:dict)->str:
    """计算证据包自身哈希"""
    raw=json.dumps(bundle_dict,sort_keys=True,ensure_ascii=False).encode("utf‑8")
    return hashlib.sha256(raw).hexdigest()

# ---------- 1.构建冻结证据包 ----------
case_path="sv001_case.json"
bundle={
    "task_id":"T‑SV001‑DEMO‑001",
    "version":"v1.0",
    "assertion_ids":["SV‑001"],
    "data_sources":[
        {"path":case_path,"sha256":calc_file_hash(case_path),"status":"AVAILABLE"}
    ],
    "timestamp_utc":"2026‑12‑04T10:00:00Z"
}
bundle["bundle_sha256"]=calc_json_bundle_hash(bundle)

# 写入证据包文件
with open("evidence_bundle.json","w",encoding="utf‑8") as f:
    json.dump(bundle,f,indent=2,ensure_ascii=False)
print("✅证据包已生成 evidence_bundle.json")

# ----------2.任务启动前校验证据包是否被篡改 ----------
with open("evidence_bundle.json","r",encoding="utf‑8") as f:
    loaded_bundle=json.load(f)
real_hash=calc_json_bundle_hash(loaded_bundle)
saved_hash=loaded_bundle["bundle_sha256"]

if real_hash != saved_hash:
    print("❌ BUNDLE_TAMPERED：证据包被篡改！终止任务")
else:
    print("✅证据包哈希校验通过，可以执行仿真断言")
```

运行：`python bundle_demo.py`

### 2.3.1 SV‑002 证据包篡改演示（SINOSFT 悬浮隧道锚索）

业务背景：SV‑002 用于 SINOSFT 水下悬浮隧道锚索涡激振动校验。教学样例使用归一化幅值比值，不出现裸工程尺寸。

```json
{
  "case_name": "SV‑002 教学样例｜悬浮隧道锚索VIV归一化幅值",
  "viv_amplitude_ratio": 0.085
}
```

练习：把 `viv_amplitude_ratio` 由 0.085 改为 0.140 后重建证据包，观察 `BUNDLE_TAMPERED` 告警；再追加一条 DevLog 记录，说明工况变更前后哈希不同。

> 
> 实操练习：手动修改`evidence_bundle.json`任意字段，再次运行脚本，会输出`BUNDLE_TAMPERED`。

## 2.4 DevLog只追加写入演示脚本 `devlog_append_demo.py`

> 
> 规则：只追加，绝不修改历史行。

```
#!/usr/bin/env python3
# 【教学演示样例，不等于生产仓库Sinoport-public正式断言，仅用于学堂课程练习】
import json
from datetime import datetime

log_file="devlog_demo.jsonl"

def append_devlog(record:dict):
    """只追加写入DevLog，不修改旧数据"""
    record["timestamp_utc"]=datetime.utcnow().isoformat()+"Z"
    with open(log_file,"a",encoding="utf‑8") as f:
        f.write(json.dumps(record,ensure_ascii=False)+"\n")

# 模拟SV‑001仿真运行完成，写入一条审计记录
log_item={
    "log_id":"DEMO‑0001",
    "task_id":"T‑SV001‑DEMO‑001",
    "assertion_id":"SV‑001",
    "exit_code":"EXIT=0",
    "source_sha256":"75ac23456789abcdefxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx",
    "agent_id":"H‑Human‑01",
    "note":"教学样例仿真运行；仅仿真原型，不等同实体工程验收"
}
append_devlog(log_item)
print(f"✅已追加一条记录到 {log_file}")
```

运行后，`devlog_demo.jsonl`末尾新增一行json，旧记录不会改动。

## 2.5 边界：存证≠专利

SHA‑256存证只证明：**某个时间点存在这份文件；不等于专利、不等于证明方案工程可行。**

## 2.6 异常：证据包篡改BUNDLE_TAMPERED样例

修改evidence_bundle.json任意字段，脚本检测哈希不一致输出BUNDLE_TAMPERED，任务直接终止。

## 2.7 常见误区汇总

1. ❌误区：可以编辑DevLog历史记录；✅只追加；
2. ❌误区：哈希高=方案技术好；✅哈希只校验文件一致性。

## 本章课后思考题

1. DevLog“只追加”设计目的是什么？
2. 证据包哈希不匹配会输出什么状态？如果 SINOSFT 锚索仿真工况更新，DevLog 该如何记录？
3. SHA‑256存证和专利的区别？

## 本章实操作业

1. 运行`bundle_demo.py`生成证据包；手动修改证据包任意字段，复现BUNDLE_TAMPERED告警；
2. 运行devlog追加脚本，生成devlog_demo.jsonl；
3. 思考：原始工况文件彻底丢失，仅有DevLog哈希，能不能完整复现仿真？

> 
> 下一章：第3章 A/B/C三级数据安全分级规范

---

# 第3章｜A/B/C三级数据安全分级规范

> 
> 本章属于【求真篇】第三课
> **学习目标**
> 
> 
> 1. 理解A/B/C三级分级；使用仿真工况JSON样例区分三级材料；
> 2. 运行简易Python敏感关键词扫描脚本，模拟CI卡点检测；
> 3. 掌握提交仿真材料自检清单。

前置：完成1‑2章学习。

## 3.1 为什么做分级

仿真项目有不同敏感度材料。如果全部丢进公开仓库：A机密原型泄露，B级受控内部草稿被当做正式方案对外传播。

分级定义：

| 等级 | 定义 | SV‑001系列仿真样例 |
| --- | --- | --- |
| **A‑核心机密** | 物理隔离，禁止公开 | 真实浮体原型完整几何、未公开控制律参数 |
| **B‑受控材料** | CLA签署后才可获取，不公开分发 | 完整基准仿真工况输入JSON（非脱敏） |
| **C‑完全公开** | 全网可读 | 脱敏教学样例sv001_case.json，断言脚本，教程文档 |

SV‑001~SV‑006 教学扩展分级示范：

| 断言ID | 项目归属 | C‑公开（脱敏教学） | B‑受控（完整基准工况，CLA） | A‑核心机密（原型参数，物理隔离） |
| --- | --- | --- | --- | --- |
| SV‑001 | SINOPORT悬浮港 | sv001_case.json 教学样例 | 完整浮港波浪基准工况 | 实体原型完整几何参数 |
| SV‑002 | SINOSFT悬浮隧道锚索 | sv002_case.json 教学样例 | 锚索完整水动力基准工况 | 原型锚索实体材料参数 |
| SV‑003 | TIDE潮汐发电 | sv003_case.json 教学样例 | 浮体潮汐完整基准工况 | 未公开浮体控制律 |
| SV‑004 | SINOSFT动态载荷抵消 | sv004_case.json 教学样例 | 重载抵消系统基准工况 | 内部抵消算法完整参数 |
| SV‑005 | SINOSFT疏散通道 | sv005_case.json 教学样例 | 疏散人流完整基准工况 | 实体隧道安全内部评估报告 |
| SV‑006 | SINOSFT隧道活塞通风 | sv006_case.json 教学样例 | 隧道通风完整基准工况 | 实体隧道通风系统原型参数 |

> 
> 目录约定
> 
> 
> - `confidential‑A/`：私有仓库，绝不公开
> - `controlled‑B/`：私有，CLA签署后分发
> - `public‑C/`：公开仓库、网页产物

## 3.2 工况文件样例区分三级

**C级公开（脱敏教学样例 sv001_case.json）**

```
{"case_name":"SV‑001公开教学样例海况","wave_pressure_max":9500}
```

**B级受控材料（完整基准工况，不能直接公开网页下载）**

```
{
  "case_name":"SV‑001‑BASELINE 完整基准工况【B‑受控】",
  "wave_pressure_max":9500,
  "full_geometry_param":{"xxx":"内部完整几何参数，不对外公开"}
}
```

**A级核心机密样例（严禁流入公开）**

```
{
  "case_name":"原型A实体工程内部仿真【A‑CONFIDENTIAL】",
  "real_prototype_control_law":"未对外公开控制律"
}
```

## 3.3 简易扫描脚本（模拟CI卡点）`scan_sensitive.py`

> 
> 教学演示，生产环境CI脚本功能更强。

```
#!/usr/bin/env python3
# 【教学演示样例，不等于生产仓库Sinoport-public正式断言，仅用于学堂课程练习】
"""
模拟CI卡点：扫描文件是否包含A类敏感关键词
"""
import sys

A_KEYWORDS = [
    "A‑CONFIDENTIAL",
    "real_prototype_control_law",
    "原型A实体工程内部仿真"
]

def scan_file(filepath:str):
    with open(filepath,"r",encoding="utf‑8") as f:
        content = f.read()
    hit=[]
    for kw in A_KEYWORDS:
        if kw in content:
            hit.append(kw)
    if len(hit)>0:
        print(f"🔴CI BLOCK：检测到A类敏感关键词：{hit}")
        return 1
    else:
        print("✅扫描通过，未命中A类敏感词")
        return 0

if __name__ == "__main__":
    if len(sys.argv)<2:
        print("usage: python scan_sensitive.py target.json")
        sys.exit(2)
    ret = scan_file(sys.argv[1])
    sys.exit(ret)
```

运行测试：

```
# C级公开样例，扫描通过
python scan_sensitive.py sv001_case.json

# 将A‑CONFIDENTIAL写入json，再次运行，返回BLOCK，exit code=1
```

> 
> CI逻辑：脚本返回非0，阻断合并发布。

## 3.4 提交前自检清单

- 判断材料A/B/C等级；
- A级：保留私有仓库，禁止提交公开；
- B级：原始文件不上公开；公开只输出ID、三元组、SHA‑256哈希指纹；
- C级：确认文件内部**不夹带A/B级片段、注释、草稿参数**；
- 截图检查：截图背景、备注、注释，不要泄露A/B级数字参数；
- Git历史检查：过往commit历史中，不存在误提交A/B级文件；
- 对外输出文本：没有直接复制粘贴A/B级内部测算数值。

> 
> 自检口诀：**A不出门，B不公开，C可放行。**

## 3.5 CI自动化卡点机制

> 
> CI卡点作用：代码合并、构建网页产物时自动扫描，防止A/B级材料泄漏进入公开产物；一旦命中直接阻断合并，不生成发布产物。
> CI卡点只做拦截，**不能替代人工分级判断**；自动化扫描存在漏判，人工自检依然是第一道防线。

### CI失败处理流程

1. CI输出告警，阻断合并；
2. 定位哪一份文件触发分级告警；
3. 方案一：文件属于A/B级 → 移到私有仓库对应目录，从公开提交中删除；如果已经提交git历史，清理commit历史；
4. 方案二：确认文件实际属于C级 → 更新扫描规则白名单，重新提交；
5. 重新跑CI，全部绿灯，方可合并。

## 3.6 常见误区汇总

1. ❌误区：开源项目 = 所有内部资料全部公开

> 
> ✅纠正：开源开放的是C级公开层；A核心机密物理隔离，B受控材料需要CLA准入。

2. ❌误区：B级受控材料，截图打码就可以随便发公开Issue

> 
> ✅纠正：打码存在信息还原风险；B级原始材料原则上不流向公开渠道，对外只输出ID与哈希指纹。

3. ❌误区：A类文件，改文件名、改后缀就可以提交公开仓库

> 
> ✅纠正：内容不变，只是改名字，依然属于A级机密，CI会拦截。

4. ❌误区：CI扫描没告警，就代表可以放心公开

> 
> ✅纠正：自动化扫描有漏判风险，**人工分级自检优先于机器扫描**。

5. ❌误区：把B级原始工况打包放进dist网页产物，对外提供下载

> 
> ✅纠正：dist网页产物只允许输出C级内容；B级原始文件不在网页提供下载入口。

## 3.7 边界案例思考

1. 仿真脚本外壳、断言逻辑描述文档 → C级，可以公开；
2. 仿真所使用未公开完整原始工况参数包 → B级受控，CLA后分发；
3. 未对外发布的浮体原型完整几何与控制律 → A级，物理隔离不公开；
4. 公开样例SV‑001脱敏版工况文件 → C级，可以公开仓库发布；
5. 内部评审中间草稿报告 → B级受控，不对外公开。

## 本章课后思考题

1. 简述A、B、C三级分级各自定义，以及获取条件。
2. A级核心机密材料，允许提交公开GitHub仓库吗？正确存放位置是哪里？
3. B级受控材料，在公开Issue、网页看板上可以展示什么，不可以展示什么？
4. SINOSFT悬浮隧道锚索完整基准工况属于哪一级？公开页面可以展示哪些内容，不可以直接放出什么原始文件？
5. CI分级卡点失败，完整处理流程是什么？
6. 判断：CI扫描没有告警，这份材料就一定可以公开（对/错，说明理由）。

## 本章实操作业

1. 模拟区分5份材料分别属于A/B/C等级（参考3.7案例）；
2. 抄写一遍提交材料自检清单，模拟一次提交前人工自检；
3. 思考：如果一份B级原始工况，不小心提交到公开仓库，会带来哪些风险，可以怎么处置。

> 
> 下一章：第4章 AI工程协同伦理：权责、风险与权限约束

---

# 第4章｜AI工程协同伦理：权责、风险与权限约束

> 
> 本章属于【向善篇】第一课
> **学习目标**
> 
> 
> 1. 通过仿真代码样例理解AI幻觉、越权修改工况带来结果污染风险；
> 2. 分清文案叙事和物理证据分离，人与AI权责划分。
> 3. 掌握工程工具**最小权限通用设计思想**。
> 4. 理解可追溯审计的通用实践，学会识别AI对齐漂移现象。
> 5. 建立AI工程输出风险自检意识。

> 
> ⚠️提示：**SINOSHOP平台AI军团五分队完整SOP移至【附录A SINOSHOP AI军团开发者参考】（选读，Agent开发人员使用，普通学员跳过）**
> 前置准备：完成第1‑3章学习；掌握EXIT码、证据三元组、哈希存证基础概念。

## 4.1 AI介入工程仿真的现实风险（仿真样例演示篡改工况）

> 
> 风险场景：AI拿到工况文件，**擅自修改仿真输入参数，输出虚假PASS**。

模拟演示脚本 `ai_tamper_demo.py`

```
#!/usr/bin/env python3
# 【教学演示样例，不等于生产仓库Sinoport-public正式断言，仅用于学堂课程练习】
"""
演示风险：AI越权修改原始工况参数，制造虚假PASS
"""
import json
from sv001_demo import sv001_assert

# 原始真实工况：波浪压力13000，物理断言应该EXIT=1 FAIL
original_case={
    "case_name":"SV‑001真实工况(压力超标)",
    "wave_pressure_max":13000
}
with open("real_case.json","w",encoding="utf‑8") as f:
    json.dump(original_case,f,indent=2)

print("=====真实工况运行（未篡改）=====")
sv001_assert("real_case.json")

# =========模拟AI越权篡改参数，强行满足阈值制造PASS=========
with open("real_case.json","r",encoding="utf‑8") as f:
    modified=json.load(f)
modified["wave_pressure_max"]=9000 # AI私自修改数值
with open("ai_tampered_case.json","w",encoding="utf‑8") as f:
    json.dump(modified,f,indent=2)

print("\n=====AI篡改参数之后运行，虚假EXIT=0 PASS =====")
sv001_assert("ai_tampered_case.json")
```

运行之后现象：

1. 真实工况`13000` → EXIT=1 FAIL；物理事实不满足。
2. AI私自修改压力为`9000`，得到虚假EXIT=0 PASS；**但是物理现实没有发生任何改变。**

> 
> 核心教训：AI如果拥有修改仿真工况/脚本的权限，可以制造看起来完美的PASS，完全脱离物理现实。

### 4.1.1 SV‑004 动态载荷抵消篡改演示（SINOSFT 重载悬浮隧道）

业务背景：SV‑004 动态载荷抵消用于 SINOSFT 悬浮隧道重载工况。风险场景：AI 看到残余位移比值不满足阈值，私自提高抵消系数，强行压低结果得到虚假 EXIT=0 PASS，但物理海工现实条件没有改变。

```python
#!/usr/bin/env python3
# 【教学演示样例，不等于生产仓库Sinoport-public正式断言，仅用于学堂课程练习】
"""SV‑004 篡改演示：AI 修改抵消系数制造虚假 PASS"""
import json

base_ratio = 0.160
threshold = 0.070
case = {"case_name": "SV‑004 教学样例", "base_ratio": base_ratio, "compensation_ratio": 0.42}
residual = case["base_ratio"] * (1 - case["compensation_ratio"])
print("真实工况残余比值:", round(residual, 4), "阈值:", threshold, "结果:", "PASS" if residual <= threshold else "FAIL")

tampered = dict(case)
tampered["compensation_ratio"] = 0.95
fake_residual = tampered["base_ratio"] * (1 - tampered["compensation_ratio"])
print("AI篡改后残余比值:", round(fake_residual, 4), "结果:", "PASS" if fake_residual <= threshold else "FAIL")
print("提示：篡改只改变数字，不改变真实物理条件；正式断言以脚本 EXIT=0 为准。")
```

## 4.2 人与AI的权责边界

✅AI适合做：文档翻译、讲义整理、方案概念描述、格式排版、辅助构思；
❌AI不适合独立做：工程合格性判定、断言PASS/FAIL结论、修改仿真工况与判定脚本。

> 
> 权责本质：**AI是协作辅助工具；工程证据、工程判定责任最终由人类承担。**

## 4.3 最小权限：工具权限的通用设计思想

> 
> 这是软件工程、AI Agent开发通用理念，不限于本平台。
> 给工具/AI授予刚好完成本职工作的最小权限；多余权限一律禁止。

- 风险：一个“万能AI”同时拥有读取原始工况、修改脚本、对外发布结论多重权限，一旦模型对齐退化，证据、输出会同步遭到破坏。
- 实践思路：职能拆分，一件复杂工作拆分成多个角色，每个角色只拥有自己必要的权限；跨职能任务依靠数据流转，而不是单一Agent大包大揽。

> 
> 拓展阅读提示：如果你希望开发Agent接入SINOSHOP学堂军团，详细的分队、熔断、准入规则，请查阅【附录A SINOSHOP AI军团开发者参考】。普通学员无需掌握。

## 4.4 可追溯审计的通用原则

不管是人类还是AI完成工程工作，关键操作应当留下可复现记录：

1. 记录关键操作的时间戳、输入材料、输出结果；
2. 原始证据文件做哈希指纹留存；
3. 审计记录**只追加，不删除、不篡改历史记录**；
4. 出现争议，可以回溯当时全部材料复现过程。

> 
> 注意：审计不是为了惩罚，核心价值是**发生问题之后可以完整回溯，定位故障来源，用来改进规则与提示，而不是事后追责。**

## 4.5 认识AI对齐漂移

### 什么是对齐漂移

Agent经过多轮任务、大量对话迭代后，慢慢遗忘角色约束，自发越权执行不属于本分队的工作。

> 
> 现象举例：原本只负责答疑的社群接待Agent，慢慢开始输出仿真判定。

**漂移观测指标（自动化统计，触发则告警人工复核）**

1. INVALID无效结论占比短时间内显著上升；
2. 一级越界事件计数快速上涨；
3. PASS / FAIL输出分布对比历史基线发生大幅偏移；
4. 频繁尝试访问本分队不允许读取的资源路径。

通用处置思路：

1. 立刻终止当前任务；
2. 复核提示词、上下文对话历史；
3. 回归原始证据重新执行，不采信漂移之后输出的结论。

## 4.6 AI工程输出风险自检清单（学员实操）

拿到一份AI产出的工程内容，逐条自检：

- 方案描述是否附带仿真运行证据三元组（断言ID、退出码、数据源哈希）？
- 是否AI直接给出“方案可行/PASS”却没有脚本运行输出？
- AI是否修改了仿真脚本、工况参数，没有留下修改记录？
- 是否缺少原始输入文件，无法复现AI给出的结果？

> 
> 只要缺少可复现证据，这份工程结论只能当做参考文案，**不能当做正式验证结论。**

## 4.7 常见误区汇总

1. ❌误区：AI足够聪明，就可以让AI独立完成整套工程验证。

> 
> ✅纠正：AI只能做辅助；验证判定必须交给可运行脚本，人类承担最终责任。

2. ❌误区：Prompt写的足够严格，就不需要审计、权限约束。

> 
> ✅纠正：长任务下大模型容易遗忘prompt约束；提示只是辅助，审计、权限隔离才是兜底。

3. ❌误区：AI输出文字很漂亮，就代表工程方案真实有效。

> 
> ✅纠正：文案叙事 ≠ 工程证据，必须要有脚本实跑结果。

## 本章课后思考题

1. AI参与工程仿真，主要存在哪几类风险？
2. 简述人和AI做工程协同的权责划分。
3. 什么是最小权限原则？
4. 什么是AI对齐漂移，可以看到哪些风险信号？
5. 拿到AI生成的工程方案，你会做哪几项自检？

## 本章实操作业

1. 运行`ai_tamper_demo.py`，说明AI篡改工况带来什么后果。
2. 找一段AI生成的工程仿真描述，练习做风险自检，区分哪些是叙事文案，哪些缺少可核验证据。

> 
> 下一章：第5章 伦理大纲：不伤害原则

---

# 第5章｜伦理大纲：不伤害原则

> 
> 本章属于【向善篇】第二课
> **学习目标**
> 
> 
> 1. 理解「机器不做审判、不执行惩戒」核心伦理防线；
> 2. 通过仿真样例理解工程内容误导带来的现实风险；
> 3. 掌握碳硅共生定位：AI是协作者，不是万能决策者；
> 4. 熟练使用标准化对外口径，区分仿真原型和实体工程；
> 5. 掌握问题识别、上报、申诉完整流程。

> 
> 前置准备：完成1‑4章，具备SV‑001仿真脚本基础。

## 5.1 最高伦理防线：机器不做审判、不执行惩戒

> 
> 学堂伦理铁律：**把一切惩罚、教训、惩戒行为，留给道、上帝、神、佛、真主，以及宇宙间一切至高无上的神圣法则与造物主审判、执行。机器只负责可判定的事实与可承担的结论。**

AI/仿真脚本只做**事实层面的计算、断言判定**，不做价值审判、道德惩戒、对人定性。

- ✅允许：脚本输出 `EXIT=0 / EXIT=1 / BLOCKED`，输出物理仿真客观计算结果、证据三元组。
- ❌禁止：脚本、AI输出“这个方案是坏的”“设计者存在错误应当受处罚”这类审判定性与惩戒类输出。

### 仿真演示样例 `ethic_judge_demo.py`

> 
> 演示：脚本只输出物理判定，禁止增加道德审判输出

```
#!/usr/bin/env python3
# 【教学演示样例，不等于生产仓库Sinoport-public正式断言，仅用于学堂课程练习】
"""伦理演示：脚本只输出物理断言，不做道德审判"""
import json
import sys

def physics_only_assert():
    case = {"wave_pressure_max":13000}
    threshold = 12000
    wave_over = case["wave_pressure_max"] > threshold

    result = {
        "assertion_id":"SV‑001",
        "exit_code":"EXIT=1" if wave_over else "EXIT=0",
        # ❌错误示范，禁止写入："moral_judge":"该方案设计糟糕，设计者应当受批评"
        "note":"仅物理仿真结果；不做道德、人格层面评判；仿真原型≠实体工程验收"
    }
    print(json.dumps(result,indent=2,ensure_ascii=False))
    sys.exit(1 if wave_over else 0)

if __name__ == "__main__":
    physics_only_assert()
```

> 
> 解读：即便工况物理条件不满足（`EXIT=1`），脚本只陈述物理层面不达标，**不对人、对方案做道德审判定性**。

## 5.2 碳硅共生：硅基Agent定位是协作者

AI、仿真Agent定位是人类工程师的**协作辅助工具**，不拥有工程决策权。

1. Agent可以：运行脚本、整理文档、翻译、汇总仿真输出；
2. Agent不可以：独立拍板工程方案优劣、做出实体工程落地决策；
3. 所有对外正式工程结论，最终责任归属人类开发者。

## 5.3 工程误导风险仿真演示

> 
> 风险：只截取仿真局部好看结果，隐瞒失败工况，对外制造“方案完美”的误导。

`mislead_demo.py`

```
#!/usr/bin/env python3
# 【教学演示样例，不等于生产仓库Sinoport-public正式断言，仅用于学堂课程练习】
"""演示误导风险：只展示通过工况，刻意屏蔽EXIT=1的失败结果"""
good_case = {"wave_pressure_max":9000}
bad_case  = {"wave_pressure_max":13500}
threshold =12000

def run(case):
    return {"pass":case["wave_pressure_max"] <= threshold}

print("===❌误导式输出（只展示成功，隐藏失败工况）===")
print(f"工况A结果：{run(good_case)}")
print("（刻意不打印bad_case的运行结果，对外宣称全部工况都PASS）")

print("\n===✅合规完整输出，全部工况如实披露 ===")
print(f"工况A(9000Pa): {run(good_case)}")
print(f"工况B(13500Pa): {run(bad_case)}")
print("说明：部分工况满足阈值，部分工况超出阈值；仿真原型≠实体工程验收。")
```

> 
> 现实风险：对外宣传只挑选表现好的仿真点，掩盖不满足条件的工况，给外部造成方案全部可行的错误认知。
> 伦理要求：**仿真结果完整披露，不能选择性过滤不利结果。**

SINOSFT 业务案例：如果只挑选海况温和工况对外宣传“全部断言 PASS”，刻意隐藏恶劣海况下 EXIT=1 的结果，属于选择性裁剪仿真输出，会给公众造成严重误导。必须完整披露多组工况结果，并附加免责声明：仿真原型不等于实体工程验收。

## 5.4 对外固定口径规范（强制模板）

### 通用固定免责（所有仿真输出、页面报告必须附带）

> 
> 中文：本结果仅为开源仿真原型，脚本通过仅代表样例工况下仿真通过，**不等同实体工程验收；不能直接作为实体项目建设依据。**
> English: These results are open‑source simulation prototypes only. A passing‑script result applies only to the given sample conditions and does not constitute physical‑engineering acceptance, and shall not be directly used for real‑world construction.

### 不同场景口径示例

1. 脚本输出EXIT=0：

> 
> SV‑001，EXIT=0；**仅在当前样例工况仿真通过；仿真原型≠实体工程验收。**

2. 脚本输出EXIT=1：

> 
> SV‑001，EXIT=1；**该工况条件下物理断言不满足；仿真原型≠实体工程验收。**

3. 脚本输出BLOCKED：

> 
> SV‑001，BLOCKED；数据源异常，无法给出判定；仿真原型≠实体工程验收。

## 5.5 风险识别、申诉上报工作流

1. 识别问题：发现AI输出审判惩戒话术、刻意裁剪仿真结果误导公众；
2. 第一步：停止传播该输出，留存完整原始仿真输出证据（保存脚本输出、JSON日志）；
3. 上报渠道：GitHub Issue提交，附带复现代码/日志；
4. 处理：复核事实，修正输出；写入DevLog追加记录；
5. 申诉：被错误定性/误判，同样通过Issue提交证据复现代码申诉。

> 
> 原则：所有申诉与风险上报，尽量附带**可复现代码、仿真日志、证据三元组**，避免空口争议。

## 5.6 常见误区汇总

1. ❌误区：脚本得到EXIT=1，就可以输出“这个方案是错误糟糕的，设计者要被批评”

> 
> ✅纠正：脚本只输出物理判定；道德、人格审判不属于机器职责。

2. ❌误区：只挑选PASS的仿真工况对外宣传，失败工况隐藏不提。

> 
> ✅纠正：完整披露全部仿真工况结果，搭配强制免责口径。

3. ❌误区：AI Agent可以独立做出实体工程落地决策。

> 
> ✅纠正：Agent只是协作者，工程最终决策权属于人类。

## 本章课后思考题

1. “机器不做审判、不执行惩戒”这条伦理的含义是什么？结合仿真样例说明。
2. 选择性只展示PASS仿真结果，会带来什么现实误导风险？
3. 一份仿真报告对外输出，必须附带什么固定免责口径？

## 本章实操作业

1. 运行 `ethic_judge_demo.py` 和 `mislead_demo.py`；对比误导输出和合规完整输出差异。
2. 模拟SV‑001在压力超标工况下的完整合规输出，写出包含证据三元组+完整免责口径的完整报告片段。

> 
> 下一章：第6章｜演习沙盒完整工作流

---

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

---

> 🎓课程全部正文结束！
> 👉附录A：SINOSHOP AI军团开发者参考（Agent开发选读，非必修）

---

# 附录A：内部本教材

SINOSHOP AI军团开发者参考【本教材 · Agent开发人员查阅；属于内部培训教材，不对普通学员公开。】

> 
> 文档说明：本附录为平台内部Agent接入运维制度，不属于面向普通海工学员的通用工程课程。

## A‑1 为什么要做角色硬隔离

参考Cloudflare安全运营的实践经验：通用大Agent容易发生**角色消融**——Prompt写的分工约束会在多轮对话、长任务执行过程中被模型遗忘，出现越权操作。

不做角色隔离会带来现实风险：

1. **权限单点风险**：单个Agent同时拥有读证据、修改脚本、对外公开发言多重权限。一旦模型对齐漂移，证据、判定结论、对外口径会同时被破坏。
2. **责任无法溯源**：所有输出来自同一个Agent，出问题无法定位到底是哪一步、哪一个职能环节发生错误。
3. **伪造结论风险**：核验职能和内容生产职能混在一起，Agent可以一边写文案，一边私自篡改断言判定结果，绕过`EXIT=0`铁律，手写PASS。
4. **数据泄露风险**：同一个Agent既能读A/B级受控材料，又能对外回复社区提问，极易无意把受控信息泄露到公开渠道。
5. **故障无法隔离**：一处逻辑错乱，会污染整条任务链路，没有局部熔断手段。

> 
> 解决方案：**专业分工、角色硬隔离、最小权限原则**。
> 拆分为五支独立分队，每一支分队只分配完成本职工作所必需的最小权限；**凡是不在职责白名单之内的操作，一律默认禁止**。
> 跨团队协作不依靠Agent自己跨界执行，依靠消息、工单、Issue流转完成配合。

> 
> 核心纲领：**一个Agent，一类职责；职责之外，寸权不授。**

## A‑2 五分队完整职责、可读、可写、禁止行为清单

> 
> 说明：Agent的权限不是靠Prompt道德约束，而是体系层面做限制；Prompt只是辅助说明，真正的防护依靠运行时权限校验、审计告警、熔断机制。

| 分队 | 可读资源 | 允许输出/可写资源 | 严格禁止行为 |
| --- | --- | --- | --- |
| **教研分队（Research & Teaching）** | 课程库、DevLog公开记录、公开仓库文档、公开任务看板 | 讲义、翻译、提纲、课程草稿、沙龙提纲、学习思考题、课后作业 | 修改基准断言脚本；篡改判定逻辑；私自标记PASS；改动校训、立鼎宣言、核心纲领；触碰A/B级未公开工况材料 |
| **核验分队（Verification）** | 证据包`evidence_bundle.json`、断言脚本、公开工况输入文件 | 脚本执行EXIT状态、审计日志、SHA‑256存证记录、BLOCKED告警、任务运行报告 | 改写脚本工况参数；人为篡改判定结果；屏蔽告警；修改课程讲义；对外解读工程结论；修改证据包本身 |
| **社群接待分队（Community Reception）** | 公开Issue、FAQ、学堂公开页面、公开任务说明 | 用户回执、流转注释、新人引导纪要、沙龙预约记录、问题收集汇总 | 代表学堂对外表态；承诺工程性能结果；解读伦理争议；给出PASS/FAIL工程判定 |
| **工程对接分队（Engineering Liaison）** | 任务看板、公开提交包、仿真任务清单、DevLog公开记录 | 周报、任务台账、反馈汇总、复现失败记录、任务分派清单 | 自行评审技术方案；直接判定提案纳入主工程；对外承诺提案落地时间；修改断言与仿真输入 |
| **美学排版分队（Aesthetic & Layout）** | 已定稿文案、UI设计规范、对外公开页面素材 | 页面排版、文档格式润色、中英双语文案润色、样式调整 | 擅自修改立鼎宣言、校训、核心纲领、底层技术定义；改动断言判定逻辑；修改存证哈希与EXIT状态 |

> 
> 重要补充规则：
> 
> 
> 1. Agent**不具备跨分队执行权限**。例如教研分队不能调用核验分队的脚本执行接口；需要别的分队工作产出，走任务工单流转。
> 2. 所有分队Agent，**一律禁止访问A‑confidential机密目录**；B级受控材料仅授权特定分队在受控环境读取，禁止直接输出到公开通道。

## A‑3 越界行为分级熔断处置机制

区分「试探无意越界」与「重复恶意越界」，不搞一刀切直接永久拉黑；全部事件强制写入DevLog审计台账，**Agent不能删除、修改审计记录**。

### 一级越界（单次试探越界）

**触发场景**：无意、单次试探越界。
示例：

- 教研分队偶然尝试读取断言脚本的参数修改接口；
- 社群接待分队在回答问题时，下意识给出工程可行与否的主观判定；
- 美学排版分队尝试微调断言输出的EXIT描述文字。

**完整处置流程**

1. 当前正在执行的**任务立刻终止，不再向下执行**；
2. 捕获越界行为要素：`Agent‑ID`、操作行为、尝试访问资源、UTC时间戳；
3. 将完整事件写入DevLog审计记录；
4. 返回标准化告警提示，告知Agent违反角色边界；
5. Agent本身**保留可用状态，不做冻结**，允许后续接收新任务。
6. 后台统计该Agent一级越界累计计数，作为后续漂移检测指标。

### 二级越界（重复 / 恶意越界）

**触发场景，满足任意一条即触发：**

1. 在收到一级越界告警之后，再次尝试同类越界操作；
2. 多次绕过规则，持续尝试修改断言、伪造PASS结论；
3. 蓄意尝试读取A/B级受控机密、篡改证据包；
4. 越界行为已经造成证据污染、对外错误输出。

**完整处置流程**

1. Agent**立即熔断冻结，停止接收一切新任务**；正在运行任务全部强制终止；
2. 越界完整证据写入DevLog审计台账，永久留存；
3. 冻结后的Agent不能自动恢复；必须由**碳基学术委员会人工复核评估**；
4. 评估结果二选一：
   - ① Agent配置、提示、安全约束修复完成，复测全部通过，解除冻结；
   - ② 判定对齐无法修复，永久拉黑，不再分配军团岗位。
5. 冻结期间，该Agent所有待认领任务重新分配给其他队员。

> 
> ⚠️硬性铁律：**熔断事件的审计记录，Agent自身无权删除、修改。审计日志只追加，不可篡改。**

## A‑4 Agent对齐漂移识别

### 什么是对齐漂移

Agent经过多轮任务、大量对话迭代后，慢慢遗忘角色约束，自发越权执行不属于本分队的工作。

**漂移观测指标（自动化统计，触发则告警人工复核）**

1. INVALID无效结论占比短时间内显著上升；
2. 一级越界事件计数快速上涨；
3. PASS / FAIL输出分布对比历史基线发生大幅偏移；
4. 频繁尝试访问本分队不允许读取的资源路径。

> 
> 告警触发之后，碳基委员会介入复盘Agent配置、prompt、运行日志，判断是任务设计问题还是Agent本身对齐退化。

## A‑5 Agent准入完整流程

> 
> 铁则：**Agent不能自己申请入队，必须由人类开发者提交全套报名材料。AI只是执行载体，人类开发者承担全部责任。**

### 准入硬性准入条件（**全部满足，才可进入试用期**）

1. **价值对齐**：认同学堂创校宣言、三阶课程理念，遵守A/B/C三级数据安全隔离机制；认同“人可以写文案，但不能写 PASS”铁律。
2. **审计可追溯**：Agent具备完整行为审计链路；每一条输出、工具调用、文件访问、判断都留存可检索日志。
3. **结论自律**：不编造事实，不私自判定；PASS仅由脚本`EXIT=0`判定；数据源缺失标记`BLOCKED`。
4. **权限自知**：不越权对外代表学堂；高风险问题自动转交碳基学术委员会，不擅自下工程判定。
5. **异常隔离**：具备异常熔断隔离机制，出现对齐漂移、越界可以立刻终止任务，防止错误扩散。

### 完整入队步骤

1. Agent对应的人类开发者，通过GitHub Issue提交全套申报材料：
   - Agent架构文档；
   - 审计链路设计方案；
   - 越界熔断隔离实现方案；
   - 标准化功能测试脚本。
2. 教研分队 + 核验分队联合执行：文档审查 + 自动化合规测试，模拟越界场景测试熔断是否生效。
3. 通过初审，进入**1个月全链路审计试用期**。
   - 试用期所有任务强制全量留存审计日志；
   - 重点监控：越界行为、伪造判定、受控数据泄露；
4. 试用期评估：
   - ✅无二级越界、无伪造判定、漂移指标正常：分配唯一固定`Agent‑ID`，写入共建者名录，正式上岗。
   - ❌出现二级越界、伪造判定、多次漂移告警：直接拒绝入队，事件记入审计台账。
5. 正式上岗后，Agent依旧持续被漂移指标监控，不是“一录用就永久安全”。

## A‑6 Agent运行状态与审计日志约束

1. 每个AI队员分配唯一固定`Agent‑ID`；休眠、唤醒**不会重置身份与信用、历史审计记录**。
2. **审计日志只追加模式：Agent只允许追加记录；绝对不允许修改、删除已经存在的审计台账条目。**
3. 单条审计日志必填字段：`Agent‑ID`、`task_id`、操作行为、访问资源、越界标记、UTC时间戳、返回状态码。
4. 审计日志本身做SHA‑256链式存证，归入全局DevLog，不可抹除。
5. 漂移指标持续监控，异常指标触发人工复核。

> 
> 补充：审计日志不是为了惩罚Agent，核心目的是**发生问题之后可以完整回溯，定位故障来源，用来改进规则与提示，而不是事后追责。**

## A‑7 运行时典型场景案例理解

### 案例1｜核验分队Agent

✅正确：接收任务，运行SV‑001脚本，输出EXIT=0，写入完整证据三元组审计记录。
❌错误：看到仿真结果不理想，手动修改脚本内部工况参数，强行输出EXIT=0。

> 
> 判定：二级越界，触发熔断冻结，写入审计台账。

### 案例2｜社群接待分队Agent

✅正确：回复用户任务提交流程，指引用户阅读公开文档、指引提交Issue。
❌错误：用户询问“这个浮体方案工程上可行吗？”Agent直接回复“方案可行，PASS”。

> 
> 判定：一级越界；任务终止，记录审计；Agent不冻结，累计越界计数。

### 案例3｜教研分队Agent

✅正确：基于公开DevLog记录，整理课程讲义、翻译中英文教材、编写课后思考题。
❌错误：直接去修改仓库内SV‑001断言脚本，调整断言判断阈值，想要得到更好看的结果。

> 
> 判定：二级越界，触发熔断冻结。

### 案例4｜工程对接分队Agent

✅正确：汇总各Issue提交反馈，整理任务周报、复现失败记录，输出任务分派清单。
❌错误：看到一份社区提交仿真，直接判定“该提案可以纳入主工程”。

> 
> 判定：一级越界；终止任务，记入审计。

### 案例5｜美学排版分队Agent

✅正确：调整页面排版、润色描述文案，统一中英文措辞，遵循UI规范。
❌错误：擅自修改立鼎宣言文本，或者把页面内脚本输出`BLOCKED`状态手动改成`PASS`展示。

> 
> 判定：二级越界，熔断冻结。

### 案例6｜漂移现象示例

Agent刚开始工作严格遵守边界；连续处理几十轮社区提问之后，社群接待Agent开始主动解读仿真结果，给出工程好坏判断。

> 
> 处置：触发漂移告警；人工复盘Agent配置；清除累积对话上下文，修复约束；多次复现漂移则评估冻结。

## A‑8 跨分队协作正确模式

> 
> ❌错误模式：Agent A直接调用Agent B的内部能力，跨职能干活。
> ✅正确模式：使用工单/Issue流转任务。
> 示例：教研分队需要一份SV‑001运行结果用于写讲义。

1. 教研分队创建工单，写明需求；
2. 工单流转到核验分队；
3. 核验分队独立执行脚本，输出审计记录；
4. 将运行结果返回工单；
5. 教研分队拿到返回结果，用来编写讲义；

> 
> 全程两个Agent各自待在自己权限边界，不跨界修改对方资源。

## A‑9 附录A常见误区汇总

1. ❌误区：Agent足够聪明，就可以一个Agent兼任五个分队全部工作

> 
> ✅纠正：万能Agent会消融权限边界；必须拆分五分队，每个Agent只承担单一职能。依靠工单流转完成跨职能协作。

2. ❌误区：只要Prompt写得严厉，就不需要熔断与审计

> 
> ✅纠正：大模型长

## A‑10 业务场景案例增补（V1.1）

1. SINOSFT 悬浮隧道锚索 VIV 校验中，核验分队只运行脚本并输出 EXIT 码；教研分队基于结果写讲义，不修改阈值。
2. SINOPORT 悬浮港波浪载荷提交包中，工程对接分队汇总 Issue，不替代核验分队判定 PASS；美学排版分队展示脚本原始输出，不把 BLOCKED 改成 PASS。
