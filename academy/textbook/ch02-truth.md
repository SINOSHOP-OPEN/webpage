> 单章拆分产物 ｜ 来源：curriculum_full_V1.1.md ｜ 版本 V1.1（2026-12-04）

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
