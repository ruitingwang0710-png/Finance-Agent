"""Generate 03_Commercial_Competitors/Individual_Product_Reports/<ID>_<name>.md from CSVs + analyst assessment below."""
import csv, os, re
from build_all import P, csvrows

ASSESS = {
 "CP041": ("Verity Prepare 由 Agent 完成对账准备工作（分析附件、匹配、识别调节项、撰写差异说明），然后交给人复核签批。这属于“Agent 实际执行月结任务”，而不只是任务管理。", "“完整审计轨迹”的具体内容没有公开，按 F12 阶梯只能认定到 V1–V2；成本和定价不透明。", "OP01 中最强的在位竞品之一；对 OP05 而言，它可能成为“需要被独立验证的执行者”。"),
 "CP042": ("它把三类产品（Close、Close AI Agent、Risk & Compliance/SOX）放在同一平台；公开宣称获得 ISO 42001；提供 Agent Builder，客户可以自建 Agent。", "“Auditable AI” 只有营销表述，新闻稿没有说明日志、签批或证据机制（E1）；没有公开价格，也没有试用。", "同时覆盖 OP01 和 OP03，并在营销上占据了“可审计 Agent”的叙事，与 OP05 的定位直接相邻。"),
 "CP043": ("现金匹配率高（厂商宣称 90–95%）；正在从月结管理扩展到收入、现金和 ERP 替代；提供 MCP。", "页面上没有审计轨迹或内控声明；价格需询价，不公开。", "OP01 的挑战者。从“月结工具”走向“财务数据平台”，说明市场在向平台化整合。"),
 "CP044": ("由 Beacon 助手提供分录准备、过账前风险评分和校验、匹配规则生成、对账说明。", "Agent 的审计轨迹和人工审批步骤没有明确说明。", "OP01 企业级在位者，偏向 AI 辅助（A3）。"),
 "CP013": ("Agentic Close 持续运行；用自然语言写的“Agent Instructions”会被编译成确定性检查，作用于每一笔交易；报表可以下钻到原始交易。", "面向会计师事务所和 SMB；违规按检测后复核的方式处理，没有说明事前拦截；价格不公开。", "“自然语言→确定性控制规则”已经在 SMB 市场出现，削弱了 OP03 在这一功能点上的新颖性，但它不覆盖企业级 SoD/SOX 场景（推断）。"),
 "CP017": ("不替换现有系统，直接运行在 ERP、银行和 payroll 之上，覆盖五个财务职能，是最接近“跨系统财务 Agent”主张的竞品。", "唯一来源是供稿文章，审计轨迹和控制机制都没有细节。", "OP01/OP02 的直接竞品，并且增长快（厂商宣称）。"),
 "CP020": ("Financial Data Graph 连接数据、文档、政策和控制；Agent 准备对账和底稿；审计发现会关联到源记录和测试规则；配置好的检查可以覆盖全量交易。", "没有说明连接哪些系统；价格不公开。", "同时与 OP02、OP04 重叠，且证据关联的思路接近 OP05。"),
 "CP026": ("控制员 Agent 能自动审批低风险费用并给出理由；宣称能“立即阻止违规”；免费版可以注册。", "“阻止”发生在交易前还是交易后没有说明；AI Agent 需要付费的 Ramp Plus。", "OP03 在支出场景的强竞品，但控制范围只限于 Ramp 自己的支出数据。"),
 "CP032": ("Autopilot 自主处理发票的范围在扩大；PO 维度自动带出；有 Pending Receipt 状态；付款状态从 ERP 回写，降低重复付款风险。", "没有公开 ERP 列表、置信度或供应商银行变更控制。", "F01/F03 的成熟基准，适合作为集成或参考对象，不建议正面竞争。"),
 "CP034": ("自主范围可以按活动配置；提供字段级推理说明；提供 MCP，并继承用户权限和角色护栏。", "AP Agent 处于 Announced 状态，GA 时间未知。", "说明 MCP 正在成为财务系统对外暴露给 Agent 的标准接口（OP02 的集成模式）。"),
 "CP063": ("提供 8 个 AP 邮件 Agent 模板，包括银行变更风险分级、重复发票和供应商对账；有草稿复核模式；每个决策都留有审计日志。", "违规是阻止付款还是只标记，没有说明。", "OP03/OP04 在 AP 场景的强竞品。"),
 "CP056": ("SOX 和内审领域的在位者（2026-03-09 更名为 Optro）；2026-10 发布 Autonomous Testing，宣称对所有控制类型做全量测试，并有客户案例。", "自动证据收集仍是“未来版本”；Agent 日志只有“fully logged”的营销表述，没有说明防篡改或独立验证。", "OP04 的在位者，已经进入 Agent 化控制测试，OP04 的未满足程度应下调；但它面向 GRC 工作流，不验证财务 Agent 的执行效果（推断）。"),
 "CP057": ("在报表和 SOX 领域有数据血缘基础；Agent Studio 把 Agent 绑定到具体的人并限定能力范围。", "没有说明 Agent 审计轨迹；Agent Studio 的发布时间未知。", "OP03/OP04 在位者，强调“受治理的 Agent”。"),
 "CP058": ("AuditAI 能生成证据请求，识别影响控制的监管变化，并保留审批和可追溯性。", "仍处于发布阶段，GA 时间未知。", "OP04 在位者。"),
 "CP061": ("对全量交易做风险评分；Close/Spend Oversight 模块处于预览；提供 MCP 服务器。", "没有声称监督第三方 AI Agent；控制测试也没有描述。", "OP04 核心竞品，也是“异常检测 ≠ 完整审计”的典型例子。"),
 "CP053": ("Maestro 编排可以运行数周的长流程；执行者按最小权限运行并保留审计日志；Decision Ledger 已在路线图上。", "Maestro 的 GA 状态在本来源中没有说明；财务领域的细节较少。", "OP02 平台级竞品；它的 Decision Ledger 值得作为 OP05 的相邻信号持续跟踪。"),
 "CP003": ("ERP 内置 SuiteAgents 和 Autonomous Close 工作区。", "独立分析师指出，Agent 管理和治理工具尚未发布，“让自主执行变得安全的控制，比自主执行本身来得更晚”。", "这条分析师意见是支持 OP03/OP05 存在缺口的第三方证据（E2）。"),
 "CP010": ("Agent 起草的内容按金额分级审批，未经审批不会过账；AI 与人使用同一套 RBAC；提供 PwC 出具的 SOC 1 Type II 报告。", "价格不公开；本条证据转引自竞争对手的文章。", "AI-native ERP 已经把“Agent 受控”做进了总账，这是 OP03 的重要对照。"),
 "CP066": ("提供 Agent 注册表、身份、委派或自有权限、策略控制；价格公开（USD 15/用户/月）。", "没有说明如何核实 Agent 的实际行为；最小权限依赖合作伙伴实现。", "OP05 相邻的平台在位者，解决的是“有哪些 Agent、能做什么”，不是“做了什么、是否合规”。"),
 "CP060": ("通过 MCP 代理做事前拦截；自然语言策略会被编译成规则；可以用一年的历史流量模拟策略；提供防篡改证据流。", "处于有限可用阶段，只支持 Anthropic；策略是通用 AI 治理策略，不是财务控制。", "OP03 + OP05 方向最接近的竞品之一（GRC 背景），但没有财务语义。"),
 "CP070": ("使用 ed25519 签名、哈希链、RFC 6962 Merkle、见证者联署、RFC 3161 时间戳；验证器开源，可离线验证；支持沙箱重放。", "公司信息、客户和价格都不明；网站自己承认“可信度取决于运营方的密钥”；没有财务语义（V5/V6）。", "OP05 的直接技术竞品，说明加密执行凭证已有可用实现；我们的差异化空间在财务授权语义和实际效果验证（V5/V6），而不是密码学本身。"),
 "CP071": ("签名密钥和凭证存储放在 Agent 进程之外；使用 W3C VC 格式；提供 MCP 代理；三种 SDK 能互相验证。", "作者和公司不明；没有 Merkle 或外部锚定（可选 TSA）；没有财务语义。", "OP05 的开源协议型竞品或可复用组件，1.6 检查其许可证。"),
}

cp = {r["Product_ID"]: r for r in csvrows("commercial_products.csv")}
ev = csvrows("feature_evidence.csv")
src = {r["Source_ID"]: r for r in csvrows("sources.csv")}
outdir = P("03_Commercial_Competitors", "Individual_Product_Reports")
os.makedirs(outdir, exist_ok=True)
n = 0
for pid, r in cp.items():
    if r["Research_Status"] not in ("Desk Research Done", "Hands-on Done"):
        continue
    rows = [x for x in ev if x["Product_ID"] == pid]
    s, w, pos = ASSESS.get(pid, ("待补充", "待补充", "待补充"))
    L = [f"# {pid} {r['Product_Name']}", "",
         f"**公司：** {r['Company']} · **类别：** {r['Category']} / {r['Sub_Category']} · **运营状态：** {r['Operational_Status']}（{r['Status_Note']}）",
         f"**目标客户：** {r['Target_Segment']} · **研究方式：** Desk Research（未实际体验） · **最近核实：** {r['Last_Verified']}", "",
         "> 以下全部为文档与公开资料研究（E1/E2），未经实际测试。厂商声明与独立来源分开标注。", "",
         "## 产品概述", "", r["Core_Offering"], "", f"**AI/Agent 定位：** {r['AI_Agent_Positioning']}", "",
         "## 定价与获取", "", f"- 定价：{r['Pricing_Model']}", f"- 试用/Sandbox：{r['Free_Trial_Or_Sandbox']}", f"- 定价页：{r['Pricing_URL']}", "",
         "## 研究判断", "", f"**优势：** {s}", "", f"**不足/限制：** {w}", "", f"**对本项目的意义：** {pos}", "",
         f"## 功能证据（{len(rows)} 条，来自 Feature_Evidence_Database）", "",
         "| Evidence | Feature | Availability | Auto | Evidence lvl | 声明摘要 | 备注 | Source |", "|---|---|---|---|---|---|---|---|"]
    for x in sorted(rows, key=lambda x: x["Feature_ID"]):
        clean = lambda t: re.sub(r"\s+", " ", t.replace("|", "/"))[:220]
        L.append(f"| {x['Evidence_ID']} | {x['Feature_ID']} {x['Feature_L3']} | {x['Availability']} | {x['Automation_Level']} | {x['Evidence_Level']} | {clean(x['Official_Claim'])} | {clean(x['Research_Notes'])} | {x['Source_ID']} |")
    sids = sorted({x["Source_ID"] for x in rows} | set(filter(None, r["Key_Source_IDs"].split(";"))))
    L += ["", "## 来源", ""] + [f"- {sid}: [{src[sid]['Title']}]({src[sid]['URL']}) — {src[sid]['Publisher']}, {src[sid]['Published_Date']}" for sid in sids if sid in src]
    L += ["", "## 待人工协助", "", "见 `11_Project_Management/Manual_Action_Required.xlsx` 中 Product_ID = " + pid + " 的行。"]
    fn = re.sub(r"[^A-Za-z0-9]+", "_", r["Product_Name"].split("(")[0]).strip("_")
    open(os.path.join(outdir, f"{pid}_{fn}.md"), "w", encoding="utf-8").write("\n".join(L) + "\n"); n += 1
print(n, "reports")
