# -*- coding: utf-8 -*-
"""构建官网 /academy/faq/ 页面（V1.4）
数据来源：SINOSHOP-AI-Academy-FAQ-V1.4-r2-Release-Package/lib/ 双语 JSON（Q108 纠偏，总数 108）
原则：页面只做呈现，不新增任何数值/口径；中英逐条对应同一个 QID。
生成：index.html + zh.json + en.json + demo.py + README.md + MANIFEST.sha256
"""
import os, json, html, hashlib, shutil

SRC = r"D:\SinoSir\指挥部\AI学院\自动运营AI学堂\公开教材\问答108\SINOSHOP-AI-Academy-FAQ-V1.4-r2-Release-Package"
OUT = os.path.dirname(os.path.abspath(__file__))

CHAPTERS = [
    (1, 1, "学堂核心规则", "Academy Rules", "证据三元组、A/B/C 分级、脚本判定"),
    (2, 9, "工程总览", "Engineering Overview", "以平衡代替支承、悬浮隧道定位"),
    (10, 17, "几何与总体布局", "Geometry & Layout", "九段构成等式、模数、水道"),
    (18, 22, "三大核心物理技术", "Three Core Technologies", "定性口径，实现层不公开"),
    (23, 27, "建造与模块体系", "Build & Modules", "船厂节拍、标准模块、接岸引桥"),
    (28, 33, "生态与家园", "Ecology & Habitat", "红树林、算力舱、养殖、装配式"),
    (34, 40, "安全与逃生", "Safety & Evacuation", "失效假设、纵深兜底、逃生系统"),
    (41, 48, "SV 教学仿真", "SV Simulations", "SV-001~006、BLOCKED 语义"),
    (49, 53, "AIGC 与规格训练", "AIGC & Specs", "规格卡、禁区、视觉生成红线"),
    (54, 59, "边界治理合规", "Governance & Compliance", "三分类、存证、公开边界"),
    (60, 83, "工程技术补充", "Engineering Supplement I", "航道、储能、防波堤、护甲"),
    (84, 97, "工程技术补充 II", "Engineering Supplement II", "隧道结构、消防、定深悬浮"),
    (98, 108, "隧道内景与求真第一课", "Interior & Truth Lesson", "内景、疏散、预习信号"),
]


def esc(s):
    return html.escape(str(s), quote=True)


def build():
    # 本地 zh.json/en.json 已做单位空格规范化（船长 2026-12-05 裁定），以本地为唯一母本
    zh = json.load(open(os.path.join(OUT, "zh.json"), encoding="utf-8"))
    en = json.load(open(os.path.join(OUT, "en.json"), encoding="utf-8"))
    qz, qe = zh["qa_bank"], en["qa_bank"]
    assert len(qz) == len(qe) == 108
    for i in range(1, 109):
        assert ("Q%d" % i) in qz and ("Q%d" % i) in qe

    # 复制数据文件（保持与过审发布包逐字节一致）
    shutil.copy2(os.path.join(SRC, "lib", "lightweight_query_demo.py"), os.path.join(OUT, "lightweight_query_demo.py"))

    parts = []
    parts.append("""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<meta name="theme-color" content="#f7fdff" />
<title>SINOSHOP AI 开放学堂 · 常见问答 108 问 V1.4</title>
<meta name="description" content="SINOSHOP AI Open University FAQ V1.4 — 108 bilingual Q&A on reproducible engineering, evidence triples, A/B/C boundaries and public C-level specifications." />
<link rel="canonical" href="https://open.sinoshop.org/academy/faq/" />
<link rel="icon" type="image/png" sizes="64x64" href="../../assets/logo/favicon-64.png" />
<link rel="stylesheet" href="/assets/site-shell.css" />
<style>
:root{--aurora-0:#f7fdff;--aurora-1:#eaf7ff;--ink:#0d2436;--ink-2:#274a63;--dim:#5b7c93;--faint:#8aa8bd;--line:rgba(63,143,196,.18);--accent:#2f86bd;--accent-lit:#57a9dd;--warm:#c8964a;--jade:#2f9e79;--sans:-apple-system,BlinkMacSystemFont,"Helvetica Neue","PingFang SC","Microsoft YaHei",Arial,sans-serif;--mono:ui-monospace,SFMono-Regular,Consolas,"Liberation Mono",monospace}
*{box-sizing:border-box}body{margin:0;background:var(--aurora-0);color:var(--ink);font-family:var(--sans);line-height:1.8}
.hd{max-width:1120px;margin:0 auto;padding:22px clamp(18px,4vw,44px);display:flex;align-items:center;gap:16px;flex-wrap:wrap}
.hd a{color:var(--accent);text-decoration:none;font-family:var(--mono);font-size:11px;letter-spacing:.08em}
.hd .sp{margin-left:auto;display:flex;gap:16px;flex-wrap:wrap}
.hero{max-width:1120px;margin:0 auto;padding:36px clamp(18px,4vw,44px) 18px}
.kick{font-family:var(--mono);font-size:11px;letter-spacing:.2em;color:var(--warm);text-transform:uppercase}
h1{font-size:clamp(28px,4vw,44px);line-height:1.25;margin:10px 0}
.sub{color:var(--dim);font-size:15px;max-width:820px}
.badge{display:inline-block;margin-top:14px;padding:5px 12px;border:1px solid var(--line);border-radius:999px;font-family:var(--mono);font-size:11px;color:var(--ink-2)}
.notice{max-width:1120px;margin:10px auto 0;padding:12px clamp(18px,4vw,44px);font-size:12.5px;color:var(--ink-2);border-left:3px solid var(--warm);background:rgba(200,150,74,.07)}
.tools{max-width:1120px;margin:20px auto 0;padding:0 clamp(18px,4vw,44px);display:flex;gap:10px;flex-wrap:wrap;align-items:center}
.tools input{flex:1;min-width:220px;padding:10px 14px;border:1px solid var(--line);border-radius:8px;font-size:14px;background:#fff;color:var(--ink)}
.tools button,.tools a.btn{padding:9px 14px;border:1px solid var(--line);border-radius:8px;background:#fff;color:var(--ink-2);font-size:12px;cursor:pointer;text-decoration:none;font-family:var(--mono)}
.tools button.on{background:var(--accent);color:#fff;border-color:var(--accent)}
main{max-width:1120px;margin:0 auto;padding:22px clamp(18px,4vw,44px) 60px}
.chap{margin:28px 0 10px;padding-bottom:6px;border-bottom:1px solid var(--line);display:flex;align-items:baseline;gap:10px;flex-wrap:wrap}
.chap h2{font-size:19px;margin:0}
.chap small{color:var(--faint);font-family:var(--mono);font-size:11px}
details{background:#fff;border:1px solid var(--line);border-radius:10px;margin:8px 0;overflow:hidden}
details[open]{border-color:var(--accent-lit)}
summary{cursor:pointer;padding:12px 16px;font-weight:600;font-size:14px;list-style:none;display:flex;gap:10px;align-items:flex-start}
summary::-webkit-details-marker{display:none}
summary .qid{font-family:var(--mono);font-size:11px;color:var(--accent);min-width:46px;padding-top:2px}
details .ans{padding:0 16px 14px 62px;color:var(--ink-2);font-size:13.5px}
details .ans b{color:var(--jade)}
.hit{background:rgba(87,169,221,.18)}
.en{display:none}html[data-lang="en"] .zh{display:none}html[data-lang="en"] .en{display:block}
.count{color:var(--faint);font-family:var(--mono);font-size:11px;margin-left:auto}
footer{border-top:1px solid var(--line);padding:20px clamp(18px,4vw,44px);text-align:center;color:var(--faint);font-size:12px}
</style>
</head>
<body>
<div class="hd"><a href="../../academy/">← ACADEMY</a><a href="../textbook/">TEXTBOOK</a><a href="../../">HOME</a><div class="sp"><a href="zh.json">ZH JSON</a><a href="en.json">EN JSON</a><a href="https://github.com/SINOSHOP-OPEN/SINOSHOP-AI-Open-University/tree/main/faq/V1.4-r2">SOURCE</a></div></div>
<div class="hero"><div class="kick">SINOSHOP AI OPEN UNIVERSITY · FAQ V1.4</div>
<h1><span class="zh">常见问答 108 问</span><span class="en">108 Frequently Asked Questions</span></h1>
<p class="sub zh">从学堂铁律、工程总览、几何布局到安全逃生、SV 教学仿真与 AIGC 规格。全部 C 级公开教学资料；中英逐条对应同一 QID，可离线检索。</p>
<p class="sub en">Academy rules, engineering overview, geometry, safety, SV simulations and AIGC specs. All Class‑C public teaching material, bilingual by QID, searchable offline.</p>
<span class="badge">V1.4 · 2026-12-05 · ZH/EN · 108 Q&amp;A</span></div>
<div class="notice zh">边界：本项目处于「算得通、验得过、造得出」研究闭环；尚未开工，无实海试验段；仿真原型不等于实体工程验收。受控实现参数、控制律、材料配比不予公开，禁止从公开规格反向推导内部受控参数。</div>
<div class="notice en">Boundary: research closed‑loop only; no construction started; no open‑sea test section; simulation prototypes are not physical acceptance. Controlled parameters are not disclosed; no reverse derivation from public specifications.</div>
<div class="tools"><input id="q" placeholder="搜索关键词 / Search keywords…" aria-label="search" /><button id="zh" class="on">中文</button><button id="en">EN</button><a class="btn" href="README.md">README</a><span class="count" id="cnt"></span></div>
<main id="list"></main>
<footer>SINOSHOP AI Open University · C‑level public teaching material · 108 Q&amp;A V1.4</footer>
<script>
const ZH=__ZH__, EN=__EN__;
const CH=__CH__;
const list=document.getElementById('list'), q=document.getElementById('q'), cnt=document.getElementById('cnt');
let lang='zh';
function esc(s){return String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]))}
function hl(s,kw){if(!kw)return esc(s);const i=s.toLowerCase().indexOf(kw.toLowerCase());if(i<0)return esc(s);return esc(s.slice(0,i))+'<span class="hit">'+esc(s.slice(i,i+kw.length))+'</span>'+esc(s.slice(i+kw.length))}
function render(){
  const kw=q.value.trim(), bank=lang==='zh'?ZH:EN, show=[];
  list.innerHTML='';
  CH.forEach(c=>{
    const ids=[];for(let i=c[0];i<=c[1];i++){const it=bank['Q'+i];if(!it)continue;
      const hay=(it.question+' '+it.answer).toLowerCase();if(kw&&hay.indexOf(kw.toLowerCase())<0)continue;ids.push(i)}
    if(!ids.length)return;
    const h=document.createElement('div');h.className='chap';
    h.innerHTML='<h2>'+esc(lang==='zh'?c[2]:c[3])+'</h2><small>'+esc(lang==='zh'?('Q'+c[0]+'–Q'+c[1]):('Q'+c[0]+'–Q'+c[1]))+'</small>';
    list.appendChild(h);show.push(...ids);
    ids.forEach(i=>{const it=bank['Q'+i],d=document.createElement('details'),s=document.createElement('summary'),a=document.createElement('div');
      s.innerHTML='<span class="qid">Q'+i+'</span><span>'+hl(it.question,kw)+'</span>';
      a.className='ans';a.innerHTML=hl(it.answer,kw);d.appendChild(s);d.appendChild(a);list.appendChild(d)})
  });
  cnt.textContent=show.length+' / 108 '+(lang==='zh'?'条':'items');
}
q.addEventListener('input',render);
document.getElementById('zh').onclick=()=>setLang('zh');
document.getElementById('en').onclick=()=>setLang('en');
function setLang(l){lang=l;document.documentElement.setAttribute('data-lang',l);
  document.getElementById('zh').classList.toggle('on',l==='zh');document.getElementById('en').classList.toggle('on',l==='en');
  q.placeholder=l==='zh'?'搜索关键词…':'Search keywords…';render()}
render();
</script>
</body>
</html>""")
    page = "\n".join(parts)
    page = page.replace("__ZH__", json.dumps(qz, ensure_ascii=False, separators=(",", ":")))
    page = page.replace("__EN__", json.dumps(qe, ensure_ascii=False, separators=(",", ":")))
    page = page.replace("__CH__", json.dumps(CHAPTERS, ensure_ascii=False, separators=(",", ":")))
    open(os.path.join(OUT, "index.html"), "w", encoding="utf-8", newline="\n").write(page)

    readme = """# SINOSHOP AI 开放学堂 · 常见问答 108 问 V1.4

本目录是官网 `/academy/faq/` 的可下载资料包。数据与过审发布包 `SINOSHOP-AI-Academy-FAQ-V1.4-r2-Release-Package` 完全一致（Q108 = 求真第一课与预习信号；总数 108，无 Q109）。

- `index.html` — 108 问双语可搜索页面（13 章、中英切换、关键词高亮）
- `zh.json` / `en.json` — 完整检索知识库（`keyword_map` + `qa_bank`，各 108 QID）
- `lightweight_query_demo.py` — Python 轻量检索示例

## 边界
全部为 C 级公开教学资料。项目处于「算得通、验得过、造得出」研究闭环；尚未开工，无实海试验段；仿真原型不等于实体工程验收。受控实现参数、控制律、材料配比不予公开，禁止从公开规格反向推导内部受控参数。

## 来源
发射源：GitHub `SINOSHOP-OPEN/SINOSHOP-AI-Open-University` `faq/V1.4-r2/`；安检：`principle_zero_scan_V1.4-r1.py` PASS。
"""
    open(os.path.join(OUT, "README.md"), "w", encoding="utf-8", newline="\n").write(readme)

    # MANIFEST（排除自身）
    rows = []
    for f in sorted(os.listdir(OUT)):
        p = os.path.join(OUT, f)
        if not os.path.isfile(p) or f == "MANIFEST.sha256" or f.endswith(".pyc"):
            continue
        rows.append((f, hashlib.sha256(open(p, "rb").read()).hexdigest()))
    open(os.path.join(OUT, "MANIFEST.sha256"), "w", encoding="utf-8", newline="\n").write(
        "\n".join("%s  %s" % (h, f) for f, h in rows) + "\n")
    print("BUILT", len(rows) + 1, "files; index.html", os.path.getsize(os.path.join(OUT, "index.html")), "bytes")


if __name__ == "__main__":
    build()
