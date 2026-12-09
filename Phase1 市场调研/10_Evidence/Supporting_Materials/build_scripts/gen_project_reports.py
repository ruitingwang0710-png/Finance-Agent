"""Writes 04_Open_Source_Projects/Individual_Project_Reports/OS###_Name.md for shortlisted/assessed OSS (Phase 1.6)."""
import csv, json, os, re
SD = os.path.join(os.path.dirname(__file__), "..", "source_data")
OUT = os.path.join(os.path.dirname(__file__), "..", "..", "..", "04_Open_Source_Projects", "Individual_Project_Reports")
os.makedirs(OUT, exist_ok=True)
rd = lambda n: list(csv.DictReader(open(os.path.join(SD, n), encoding="utf-8")))
osp = {r["Project_ID"]: r for r in rd("open_source_projects.csv")}
lic = {r["Project_ID"]: r for r in rd("license_assessment.csv")}
tr = rd("test_results.csv"); ev = rd("feature_evidence.csv")
insp = json.load(open(os.path.join(SD, "code_inspection_2026-12-09.json")))
# role / strengths / limits / implication (Chinese). Preliminary; final decision in Phase 1.10 BAI matrix.
A = {
"OS001": ("完整开源 ERP（总账、应付、应收、采购、库存）", "功能面广，GPL 生态成熟，Frappe 框架可扩展；可作为测试用的“被操作系统”", "GPL-3.0：交付本地部署的衍生作品须开源；AI/Agent 能力弱；内控仅为角色权限+审批流", "更适合作为集成对象和测试靶场，不适合作为产品内核"),
"OS002": ("开源 ERP（社区版）+ 企业版", "会计模块成熟，模块化；社区版 LGPL", "会计高级功能和 AI 多在企业版（专有许可）；社区版与企业版边界需逐模块核查", "作为集成对象；不建议在其代码上构建"),
"OS005": ("ERPNext 底层低代码框架", "MIT，元数据驱动的 DocType、权限、工作流", "是通用应用框架而非财务能力", "可参考其权限/审计日志设计，无直接复用价值"),
"OS023": ("文档解析（PDF→结构化）", "MIT 代码，支持版面、表格、多格式；活跃", "依赖 Hugging Face 下载的模型；本环境无法下载，TC001–TC004 记为 Blocked；模型许可证未核实", "发票/单据解析的候选组件，需在可访问 HF 的环境复测（MA014）"),
"OS024": ("OCR 与文档理解", "Apache-2.0，中文能力强，多种部署方式", "Paddle 生态依赖重；预训练模型许可需逐个核查；本轮未实测", "中文票据场景的候选 OCR 组件"),
"OS033": ("异常检测算法库", "BSD-2，算法多，接口统一；TC016 中 IForest/ECOD/COPOD 前 1% 召回 5/6", "纯统计：漏掉需要业务上下文的异常（近似重复供应商 JE-A06）；精度 0.25 意味着大量误报", "持续审计中“统计异常”一层可直接采用，但必须叠加规则与业务上下文"),
"OS040": ("工作流自动化平台", "集成节点多，AI 节点丰富，社区大", "Sustainable Use License（非 OSI）：不得作为对外商业服务的核心；ee 文件另有企业许可", "不宜嵌入产品；可作为用户侧已有的集成工具来对接"),
"OS042": ("持久化执行（Durable Execution）引擎", "MIT；TC015 中自动重试、事件历史（35 个事件）可作为执行记录；补偿与幂等可在其上实现", "补偿与幂等键需要自己写；需要运维 Temporal 服务端（或付费 Cloud）", "跨系统财务流程编排的强候选基础设施（OP02），执行历史可作为验证输入"),
"OS050": ("LLM Agent 编排框架", "MIT；interrupt() 人工审批门、检查点持久化可用", "TC018：在图外直接调用工具可绕过审批门 —— 它是流程原语，不是强制控制层", "可用于 Agent 编排，但控制必须放在工具/权限层（OPA/Cedar 等）而不是依赖图结构"),
"OS058": ("通用策略引擎（Rego）", "Apache-2.0，CNCF 毕业项目；TC010–TC012/TC018/TC023 共 7/7 符合预期；决策带 policy_version", "无财务规则库，全部规则需自写；决策日志无防篡改（仅 V1/V2）；SoD 需调用方提供历史", "OP03 可定制内控的首选策略执行组件；产品差异化在财务规则库与证据层，而不在引擎本身"),
"OS059": ("细粒度授权（ReBAC，Zanzibar 模型）", "Apache-2.0，CNCF 项目，适合“谁对哪个实体有何关系”", "不擅长金额阈值、时间生效等属性规则；本轮未实测", "可与 OPA/Cedar 互补，用于组织/实体级授权"),
"OS060": ("授权策略语言（Cedar）", "Apache-2.0，可形式化分析，性能好", "生态比 OPA 小；本轮未实测", "OPA 的替代候选，适合需要策略可分析性的场景"),
"OS065": ("遥测采集管道", "Apache-2.0，事实标准；GenAI 语义约定在演进", "只负责采集与转发，不提供完整性或验证", "Agent 执行记录的采集层候选"),
"OS066": ("LLM 可观测性平台", "核心 MIT；Trace、评估、提示管理；已被 ClickHouse 收购", "ee/ 目录为商业许可；侧重调试和质量，不提供防篡改或财务效果验证", "可作为 Agent 调试/观测组件；不能替代独立验证（OP05）"),
"OS073": ("透明日志（Sigstore Rekor）", "Apache-2.0，Merkle 树透明日志，可外部锚定", "面向软件供应链；本轮未实测", "OP05 中“外部锚定/防截断”的候选组件（弥补 obsigna 尾部截断问题）"),
"OS075": ("供应链步骤验证框架", "Apache-2.0，CNCF；TC019–TC022 全部检出（缺步骤、篡改、无实际效果、Agent 自批）", "布局、密钥和检查脚本需自行设计；密钥管理重；没有财务/Agent 语义", "证明 V4–V6 级验证在技术上可行；产品价值在于把它变成财务语义的验证层"),
"OS082": ("开源 GRC 平台", "框架库丰富，控制与证据管理较完整", "AGPL-3.0 + enterprise/ 商业许可；偏 IT/安全合规，不连接财务交易", "作为 GRC 侧对接或参考，不宜嵌入"),
"OS085": ("可编程复式记账账本", "MIT；Numscript 交易语言，不可变日志", "是账本基础设施，不是会计/ERP；本轮未实测", "可作为内部影子账本或测试环境候选"),
"OS086": ("账本 + 对账引擎", "Apache-2.0；对账匹配规则、余额监控", "需 Postgres/Redis/Typesense 等多服务；本轮未部署，TC007/TC008 Not Tested", "银行对账组件候选，需在下一轮实测"),
"OS088": ("AI Agent 签名回执（Agent Receipts）", "Apache-2.0；轻量、多语言 SDK；TC020 篡改可检出、中间缺失可检出", "TC021/TC022 未检出（声明成功但无效果、Agent 自批）；尾部截断未检出；pre-1.0，单一维护者", "说明“日志可信”已有开源方案，但“效果与授权验证”（V5/V6）仍是空白"),
"OS089": ("Traceseal 开源验证器", "Apache-2.0，独立离线验证；厂商测试 39/39 通过", "仅验证器开源，封存服务为商业；格式绑定 Traceseal；约 1 kLOC", "OP05 已有商业玩家的证据；独立验证器模式值得参考"),
}
P = {r["Project_ID"] for r in osp.values() if r["Research_Status"] in ("Desk Research Done", "Hands-on Done")}
n = 0
for pid in sorted(P):
    r = osp[pid]; L = lic.get(pid, {}); key = r["Repo_URL"].rstrip("/").split("github.com/")[-1].replace("/", "_"); i = insp.get(key, {})
    role, st, wk, imp = A.get(pid, ("未评估", "未评估", "未评估", "未评估"))
    t = [x for x in tr if x["Product_ID"] == pid]; e = [x for x in ev if x["Product_ID"] == pid]
    name = re.sub(r"[^A-Za-z0-9]+", "_", r["Project_Name"]).strip("_")
    md = [f"# {pid} {r['Project_Name']}", "",
          f"**仓库：** {r['Repo_URL']} · **分类：** {r['Classification']} · **研究状态：** {r['Research_Status']} · **核实日期：** 2026-12-09", "",
          "> 结论为 Phase 1 初步判断；最终 Build/Adopt/Integrate 决定见 Phase 1.10。代码只做了阅读与本地运行，未复制进任何产品代码。", "",
          "## 基本信息", "", "| 项 | 值 |", "|---|---|",
          f"| 定位 | {role} |", f"| 语言 | {r['Language']} |", f"| HEAD commit | `{r['Head_Commit'][:12]}` ({r['Last_Commit_Date']}) |",
          f"| 近 12 个月提交 / 作者邮箱数 | {r['Commits_12m']} / {r['Commit_Authors_12m']} |",
          f"| 代码规模（检查） | {('~%s kLOC，%s 个测试文件，%s 个许可证文件' % (i['kloc'], i['test_files'], i['licence_files'])) if i else '未检查'} |",
          f"| Stars | {r['Stars']} |", "",
          "## 许可证", "", f"- 核心许可证：{L.get('Core_License','Unknown')}（{L.get('License_Family','Unknown')}），SaaS 嵌入风险：**{L.get('Risk_For_SaaS_Embedding','Unknown')}**",
          f"- 企业版/商业目录：{L.get('Enterprise_Edition_Exists','Unknown')} · 许可说明：{r['License_Notes']}",
          f"- 组件检查：{L.get('Components_Checked','')}", f"- 主要义务：{L.get('Key_Obligations','')}", "",
          "## 研究判断", "", f"**优势：** {st}", "", f"**不足/风险：** {wk}", "", f"**对本项目的意义：** {imp}", ""]
    md += ["## 实测结果（合成数据）", ""]
    if t:
        md += ["| Run | Test | 状态 | 实际结果 | 证据 |", "|---|---|---|---|---|"]
        md += [f"| {x['Run_ID']} | {x['Test_ID']} | {x['Status']} | {x['Actual_Result']} | `{x['Evidence_Path']}` |" for x in t]
    else:
        md += ["本轮未实测（代码阅读与文档研究）。"]
    md += ["", f"## 功能证据（{len(e)} 条）", ""]
    if e:
        md += ["| Evidence | Feature | Availability | Evidence lvl | 观察 |", "|---|---|---|---|---|"]
        md += [f"| {x['Evidence_ID']} | {x['Feature_ID']} {x['Feature_L3']} | {x['Availability']} | {x['Evidence_Level']} | {x['Observed_Result']} |" for x in e]
    else:
        md += ["暂无功能级证据行（Phase 1.7 补充）。"]
    md += ["", f"_研究备注：{r['Research_Notes']}_", ""]
    open(os.path.join(OUT, f"{pid}_{name}.md"), "w", encoding="utf-8").write("\n".join(md)); n += 1
print(n, "reports")
