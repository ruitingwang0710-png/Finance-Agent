"""Financial Agent Feature Taxonomy v1.0 (2026-12-09).
Structure: L1 -> [(L2_en, L2_zh, [(L3_en, L3_zh, definition), ...]), ...]
IDs are assigned in order by seed_taxonomy.py and then frozen in source_data/feature_taxonomy.csv.
Never renumber: new features are appended with Added_Version and Added_Reason."""

L1 = [
 ("F01", "Document Processing & OCR", "财务文档处理与 OCR", False, [
  ("Input Formats & Ingestion", "文件格式与采集", [
   ("Native PDF ingestion", "原生 PDF", "Accepts text-based PDF invoices/receipts"),
   ("Scanned PDF recognition", "扫描件 PDF 识别", "OCR on image-only PDFs incl. skew/noise"),
   ("Image (JPG/PNG/HEIC) recognition", "图片识别", "OCR on photos of receipts/invoices"),
   ("Excel/CSV document ingestion", "Excel/CSV 导入", "Reads tabular source documents"),
   ("E-invoice formats (UBL/Peppol/XRechnung/China e-fapiao)", "电子发票格式", "Parses structured e-invoice standards without OCR"),
   ("Multi-page document handling", "多页文件处理", "Correctly groups and extracts across pages of one document"),
   ("Batch import", "批量导入", "Processes many documents in one operation"),
   ("Email attachment auto-capture", "邮件附件自动获取", "Monitors mailbox and ingests attachments"),
   ("Document splitting (multiple docs in one file)", "文件拆分", "Detects document boundaries in a combined file"),
  ]),
  ("Language Support", "语言支持", [
   ("English documents", "英文", "Extraction accuracy on English documents"),
   ("Chinese documents", "中文", "Extraction accuracy on Simplified/Traditional Chinese"),
   ("Other languages", "其他语言", "Extraction on other languages"),
   ("Mixed-language documents", "多语言混排", "Single document containing multiple languages"),
   ("Handwriting recognition", "手写识别", "Recognises handwritten amounts/notes"),
  ]),
  ("Field Extraction", "字段提取", [
   ("Header fields (number, date, supplier, amount, currency)", "表头字段", "Extracts invoice number, dates, supplier, totals, currency"),
   ("Tax fields (GST/VAT/sales tax)", "税额识别", "Extracts tax amount, rate and tax IDs"),
   ("Line-item extraction", "明细行提取", "Extracts line items with qty/price/amount"),
   ("Supplier master matching", "供应商主数据匹配", "Maps extracted supplier to vendor master record"),
   ("Field-level confidence score", "字段级置信度", "Exposes a confidence value per extracted field"),
  ]),
  ("Validation & Review", "校验与复核", [
   ("Arithmetic/consistency validation", "金额勾稽校验", "Checks totals = sum(lines)+tax etc."),
   ("Duplicate invoice detection", "重复发票识别", "Flags same invoice received twice incl. near-duplicates"),
   ("PO matching at capture", "采购订单匹配", "Matches document to PO during capture"),
   ("Low-confidence human review queue", "低置信度人工复核", "Routes uncertain extractions to a reviewer"),
   ("Correction & learning loop", "错误修正机制", "User corrections improve future extraction"),
  ]),
  ("Traceability & Posting", "可追溯与入账", [
   ("Original file retention", "原始文件保留", "Stores immutable original document"),
   ("Source-to-field traceability", "原文与字段追溯", "Each field links to its location (page/bbox) in source"),
   ("Auto-generated accounting entry", "自动生成会计凭证", "Creates draft journal/bill from document"),
   ("Auto-posting with approval limits", "自动入账及审批限制", "Posts automatically only within configured limits"),
  ]),
 ]),
 ("F02", "Bookkeeping & General Ledger", "智能记账与总账管理", False, [
  ("Chart of Accounts & Classification", "科目与分类", [
   ("Automatic account classification", "自动会计科目分类", "Suggests/assigns GL account for transactions"),
   ("Custom chart of accounts", "自定义会计科目表", "Supports company-specific COA and dimensions"),
   ("Learning from historical transactions", "历史交易学习", "Uses past coding to classify new items"),
   ("Cost center / department allocation", "成本中心及部门分配", "Assigns dimensions and allocation rules"),
  ]),
  ("Journal Entries", "会计分录", [
   ("Automatic journal entry generation", "自动生成会计分录", "Creates balanced JEs from events"),
   ("Debit/credit balance check", "借贷平衡检查", "Rejects unbalanced entries"),
   ("Recurring entries", "周期性分录", "Schedules repeating JEs"),
   ("Manual adjustment & reversal", "人工调整与冲销", "Supports adjusting and auto-reversing entries"),
   ("Journal entry approval", "分录审批", "JE requires approval before posting"),
   ("Posting rationale / supporting evidence link", "记账依据追溯", "Each JE links to source docs and reasoning"),
   ("Error recovery for automated posting", "自动记账错误恢复", "Detects and corrects wrong automated postings"),
  ]),
  ("Accruals, Deferrals & Assets", "应计、递延与资产", [
   ("Accruals and deferrals", "应计及递延", "Calculates and books accruals/deferrals"),
   ("Prepaid amortization", "预付款摊销", "Amortises prepaid expenses on schedule"),
   ("Fixed assets & depreciation", "固定资产及折旧", "Asset register and depreciation runs"),
  ]),
  ("Multi-currency", "多币种", [
   ("Multi-currency transactions", "多币种交易", "Records foreign currency amounts with rates"),
   ("FX revaluation", "汇率重估", "Period-end revaluation of FX balances"),
  ]),
 ]),
 ("F03", "Accounts Payable, Procurement & Expenses", "应付账款、采购与报销", False, [
  ("Vendor Management", "供应商管理", [
   ("Vendor master management", "供应商管理", "Create/maintain vendor records"),
   ("Vendor bank account change verification", "供应商银行账户变更验证", "Independent verification before bank detail change takes effect"),
   ("Anomalous vendor identification", "异常供应商识别", "Flags suspicious/duplicate/shell vendors"),
   ("Vendor statement reconciliation", "供应商对账", "Matches vendor statements to AP ledger"),
  ]),
  ("Purchase-to-Pay", "采购到付款", [
   ("Invoice entry", "发票录入", "Creates bills from invoices"),
   ("Purchase order management", "采购订单管理", "Create/approve/track POs"),
   ("Two-way matching", "两单匹配", "Invoice vs PO"),
   ("Three-way matching", "三单匹配", "Invoice vs PO vs goods receipt with tolerances"),
   ("Payment scheduling", "付款计划", "Plans payment runs by due date/cash"),
   ("Payment approval", "付款审批", "Approval workflow before payment release"),
   ("Duplicate payment detection", "重复付款检测", "Prevents/flags paying same obligation twice"),
   ("Unauthorized payment prevention", "未授权付款防控", "Blocks payments outside authority"),
   ("AP aging", "应付账龄", "Aging report of open payables"),
   ("Post-payment voucher matching", "付款后凭证匹配", "Links payments to bills and bank"),
  ]),
  ("Employee Spend", "员工支出", [
   ("Employee expense reimbursement", "员工报销", "Submit/approve/reimburse expenses"),
   ("Travel expense management", "差旅费用", "Travel policy and booking-linked expenses"),
   ("Corporate card transaction processing", "企业信用卡费用处理", "Card feeds, receipt matching, coding"),
   ("Expense policy enforcement", "费用政策检查", "Checks spend against policy before approval"),
  ]),
 ]),
 ("F04", "Accounts Receivable & Revenue", "应收账款与收入管理", False, [
  ("Billing & Customers", "开票与客户", [
   ("Automated invoicing", "自动开票", "Generates customer invoices from contracts/usage"),
   ("Customer management", "客户管理", "Customer master and terms"),
   ("Credit notes & refunds", "退款及贷项处理", "Issues credit memos/refunds"),
   ("Customer credit risk assessment", "客户信用风险", "Scores customer credit risk"),
  ]),
  ("Collections & Cash Application", "收款", [
   ("Cash application / payment matching", "收款匹配", "Matches receipts to invoices"),
   ("AR aging", "应收账龄", "Aging of open receivables"),
   ("Automated dunning / collections", "自动催收", "Automated reminders/collection workflows"),
   ("Bad debt identification", "坏账识别", "Flags likely uncollectible balances"),
   ("Collection anomaly detection", "收款异常检测", "Unusual payer/amount/timing"),
  ]),
  ("Revenue Recognition", "收入确认", [
   ("Revenue recognition (ASC 606/IFRS 15)", "收入确认", "Schedules and recognises revenue per contract"),
   ("Contract-to-revenue linkage", "合同与收入关联", "Traces revenue to contract terms"),
   ("Revenue cut-off check", "收入截止性检查", "Detects revenue in wrong period"),
  ]),
 ]),
 ("F05", "Bank & Account Reconciliation", "银行对账与账户核对", False, [
  ("Data Connectivity", "数据接入", [
   ("Bank API connectivity", "银行 API 接入", "Direct/aggregator bank feeds"),
   ("Bank statement import (CSV/MT940/CAMT/BAI2)", "银行流水导入", "File-based statement import"),
  ]),
  ("Matching", "匹配", [
   ("Auto-matching (rules)", "自动交易匹配", "Rule-based automatic matching"),
   ("One-to-one matching", "一对一匹配", "Single bank line to single ledger entry"),
   ("One-to-many / many-to-one matching", "一对多及多对一匹配", "Aggregated matching"),
   ("Fuzzy matching", "模糊匹配", "Tolerant matching on text/amount/date"),
   ("Cross-currency matching", "跨币种交易匹配", "Match with FX differences"),
   ("Bank fee identification", "手续费识别", "Detect and book bank charges"),
   ("Duplicate transaction detection", "重复交易检测", "Flags duplicated bank/ledger lines"),
  ]),
  ("Exceptions & Evidence", "例外与证据", [
   ("Reconciling items / outstanding items", "未达账项处理", "Tracks timing differences"),
   ("Exception handling workflow", "异常交易处理", "Assign/resolve unmatched items"),
   ("Manual adjustment", "人工调整", "Controlled manual match/adjust"),
   ("Reconciliation approval", "对账审批", "Preparer/reviewer sign-off"),
   ("Reconciliation history", "对账历史记录", "Historical reconciliations retained"),
   ("Reconciliation evidence retention", "对账证据保留", "Stores statements, matches, sign-offs as evidence"),
   ("Cross-system balance reconciliation", "跨系统余额核对", "Compare balances between ERP/subledgers/bank"),
  ]),
 ]),
 ("F06", "Financial Q&A & Analytics", "财务知识问答与分析", False, [
  ("Knowledge Q&A", "知识问答", [
   ("Accounting knowledge Q&A", "会计知识问答", "Answers accounting standards questions"),
   ("Internal policy Q&A", "企业内部制度问答", "Answers from company policies"),
   ("Source citation in answers", "信息来源引用", "Cites document/record used"),
   ("Refusal / unanswerable handling", "无法回答时的处理", "Declines when insufficient data"),
   ("Hallucination detection", "幻觉检测", "Detects unsupported statements"),
  ]),
  ("Data Query", "数据查询", [
   ("Natural-language query of financial data", "财务数据库自然语言查询", "NL questions over ledger data"),
   ("Text-to-SQL", "Text-to-SQL", "Generates SQL over finance DB"),
   ("Numerical calculation accuracy", "数值计算准确性", "Deterministic, verifiable arithmetic"),
   ("Data permission enforcement in Q&A", "数据权限控制", "Answers respect user's data access"),
  ]),
  ("Analysis", "分析", [
   ("Financial statement explanation", "财务报表解释", "Narrative explanation of statements"),
   ("KPI / ratio calculation", "财务指标计算", "Computes standard metrics"),
   ("Budget variance analysis", "预算差异分析", "Actual vs budget explanations"),
   ("YoY / MoM analysis", "同比及环比分析", "Period comparisons"),
   ("Cash flow analysis", "现金流分析", "Cash drivers and forecast"),
   ("Root-cause analysis", "根因分析", "Drills to drivers of variance"),
  ]),
 ]),
 ("F07", "Reporting, Budgeting & Management Reports", "财务报表、预算及管理报告", False, [
  ("Financial Statements", "财务报表", [
   ("Balance sheet", "资产负债表", ""), ("Income statement", "利润表", ""), ("Cash flow statement", "现金流量表", ""),
   ("Trial balance", "试算平衡表", ""), ("Management reporting", "管理报表", "Custom management packs"),
  ]),
  ("Planning", "预算与预测", [
   ("Budgeting", "预算编制", ""), ("Rolling forecast", "滚动预测", ""), ("Actual vs budget comparison", "实际与预算比较", ""),
  ]),
  ("Consolidation", "合并", [
   ("Multi-entity reporting", "多实体报表", ""), ("Consolidation", "合并报表", ""), ("Intercompany elimination", "内部交易抵销", ""),
  ]),
  ("Report Delivery & Lineage", "报告输出与血缘", [
   ("Auto-generated management commentary", "自动生成管理层解释", "LLM-drafted narrative"),
   ("Finance dashboard", "财务 Dashboard", ""), ("Report data lineage", "报表数据血缘", "Drill from report figure to transactions"),
   ("Report version control", "报表版本管理", ""), ("Export Excel/PDF/API", "Excel、PDF 及 API 导出", ""),
  ]),
 ]),
 ("F08", "Intelligent Financial Close", "智能财务月结", True, [
  ("Close Planning & Orchestration", "月结计划与编排", [
   ("Close checklist", "月结任务清单", "Template of close tasks per period"),
   ("Task owner assignment", "任务责任人分配", "Owner/reviewer per task"),
   ("Close calendar", "月结日历", "Day-by-day schedule (WD-3..WD+5)"),
   ("Task dependencies", "任务依赖关系", "Predecessor/successor enforcement"),
   ("Auto-initiation of close tasks", "自动发起月结任务", "Tasks created/started automatically on period trigger"),
   ("Cross-department collaboration", "跨部门协作", "Requests to non-finance contributors"),
   ("Automated reminders / escalation", "自动催办", ""),
   ("Close status tracking", "月结状态追踪", "Real-time progress view"),
   ("Blocker identification", "阻塞原因识别", "Explains why a task is stuck"),
  ]),
  ("Close Execution", "月结执行", [
   ("Accrual processing in close", "应计费用处理", "Agent/automation prepares accruals"),
   ("Prepaid & amortization in close", "预付款及摊销", ""),
   ("Depreciation run in close", "固定资产折旧", ""),
   ("Inventory reconciliation", "存货核对", ""),
   ("Bank reconciliation in close", "银行对账", ""),
   ("AP/AR subledger reconciliation", "AP/AR 对账", "Subledger to GL tie-out"),
   ("Intercompany reconciliation", "内部往来对账", ""),
   ("Balance sheet account reconciliation", "资产负债表科目对账", ""),
   ("Agent-executed close task (financial reasoning)", "Agent 执行月结任务", "Agent performs task content (not just tracks it) with reasoning"),
  ]),
  ("Review & Analysis", "复核与分析", [
   ("Abnormal balance check", "异常余额检查", ""),
   ("Flux / variance explanation", "月结差异解释", "Explains period-over-period movements"),
   ("Close evidence collection", "月结证据收集", "Supporting docs attached to tasks"),
   ("Review and sign-off", "复核及签批", "Preparer/reviewer sign-off with timestamps"),
   ("Cross-period consistency check", "跨期间一致性检查", ""),
   ("Post-close adjustment handling", "月结后调整", "Controlled reopening/adjustments"),
  ]),
  ("Resilience & Auditability", "韧性与可审计性", [
   ("Close failure recovery", "月结失败恢复", "Resume/retry/rollback when a step fails"),
   ("Close process auditability", "月结过程可审计性", "Full who/what/when trail of close"),
   ("Task-tracker vs automation vs agent distinction", "任务管理 vs 自动化 vs Agent", "Classification field: product only tracks tasks / runs rules / reasons and executes"),
  ]),
 ]),
 ("F09", "Cross-system Workflow Orchestration", "跨系统财务流程协作", True, [
  ("System Connectivity", "系统接入", [
   ("ERP integration", "ERP 集成", ""), ("Accounting software integration", "会计软件集成", ""),
   ("Banking system integration", "银行系统集成", ""), ("CRM integration", "CRM 集成", ""),
   ("HR & payroll integration", "HR 及 Payroll 集成", ""), ("Excel integration", "Excel 集成", ""),
   ("Email integration", "Email 集成", ""), ("Chat (Slack/Teams/飞书/钉钉) integration", "即时通信集成", ""),
   ("API calls", "API 调用", ""), ("Webhooks", "Webhook", ""), ("RPA / UI automation", "RPA", "For systems without APIs"),
   ("Cross-system authentication", "跨系统身份认证", "Credential/OAuth handling per system"),
  ]),
  ("Data Harmonization", "数据协调", [
   ("Data format transformation", "数据格式转换", ""), ("Master data matching", "主数据匹配", ""),
   ("Cross-system data consistency check", "数据一致性检查", ""),
  ]),
  ("Orchestration", "编排", [
   ("Multi-system workflow orchestration", "多系统工作流编排", ""),
   ("Agent autonomous tool selection", "Agent 自主选择工具", ""),
   ("Long-running task management", "长周期任务管理", "Days/weeks-long processes with state"),
  ]),
  ("Transactional Integrity", "事务完整性", [
   ("Cross-system transaction handling", "跨系统事务处理", ""),
   ("Idempotency", "幂等性", "Re-running does not duplicate effects"),
   ("Duplicate execution prevention", "重复执行防控", ""),
   ("Partial failure handling", "部分失败处理", ""),
   ("Rollback / compensating transactions", "Rollback 或补偿事务", ""),
   ("Cross-system evidence linkage", "跨系统证据关联", "Single trace across systems"),
   ("Cross-system execution state verification", "跨系统执行状态验证", "Reads back target system to confirm effect"),
  ]),
 ]),
 ("F10", "Customizable Internal Controls", "企业自定义内控规则", True, [
  ("Authorization Rules", "授权规则", [
   ("Custom approval rules", "企业自定义审批规则", ""), ("Amount thresholds", "金额阈值", ""),
   ("Multi-level approval", "多级审批", ""), ("Segregation of duties (SoD)", "职责分离", ""),
   ("Maker-checker", "制单-复核", ""), ("Role-based access control (RBAC)", "RBAC", ""),
   ("Attribute-based access control (ABAC)", "ABAC", ""), ("Least privilege", "最小权限", ""),
  ]),
  ("Business Controls", "业务控制", [
   ("Budget control", "预算控制", ""), ("Procurement authorization control", "采购授权控制", ""),
   ("Vendor change control", "供应商变更控制", ""), ("Payment authority control", "付款权限控制", ""),
   ("Journal entry controls", "分录控制", ""), ("Accounting policy configuration", "企业会计政策配置", ""),
  ]),
  ("Control Frameworks", "控制框架", [
   ("SOX control mapping", "SOX 控制映射", ""), ("ITGC control mapping", "ITGC 控制映射", ""),
   ("Risk & control matrix (RCM)", "风险与控制矩阵", ""),
  ]),
  ("Policy Engineering", "规则工程", [
   ("Policy as code", "Policy as Code", "Machine-executable rules"),
   ("Natural language to control rule", "自然语言转换为控制规则", ""),
   ("Rule versioning", "规则版本管理", ""), ("Rule effective-period management", "规则生效期间管理", ""),
   ("Rule conflict detection", "规则冲突检测", ""), ("Rule testing & simulation", "规则测试及模拟", ""),
  ]),
  ("Enforcement & Evidence", "执行与证据", [
   ("Exception approval", "例外审批", ""),
   ("Preventive blocking before execution", "事前自动拦截违规操作", "Blocks the action BEFORE it executes (vs detective)"),
   ("Detective violation logging", "事后记录违规", "Records violation after the fact"),
   ("Violation notification", "违规通知", ""),
   ("Control execution evidence", "控制执行证据", ""), ("Control effectiveness testing", "控制有效性测试", ""),
   ("Controls applied to AI agent actions", "对 AI Agent 操作施加控制", "Same controls enforced on agent identities as on humans"),
  ]),
 ]),
 ("F11", "Continuous Internal Auditing", "持续性内部审计", True, [
  ("Monitoring", "监控", [
   ("Full-population transaction monitoring", "全量交易监控", ""), ("Real-time transaction monitoring", "实时交易监控", ""),
   ("Risk scoring", "风险评分", ""), ("Continuous control monitoring", "持续性控制监控", ""),
  ]),
  ("Detection Analytics", "检测分析", [
   ("Anomalous transaction detection", "异常交易检测", ""), ("Duplicate payment detection (audit)", "重复付款检测", ""),
   ("Unusual journal entry detection", "异常会计分录识别", ""), ("Management override detection", "管理层凌驾控制识别", ""),
   ("Unauthorized activity detection", "未授权操作检测", ""), ("SoD conflict detection", "职责分离冲突检测", ""),
   ("Related-party transaction identification", "关联方交易识别", ""), ("Fraud risk indicators", "财务舞弊风险提示", ""),
  ]),
  ("Audit Execution", "审计执行", [
   ("Automated sampling", "自动抽样", ""), ("Automated control testing", "自动执行控制测试", ""),
   ("Auto-generated workpapers", "自动生成审计底稿", ""), ("Audit evidence collection", "审计证据收集", ""),
   ("Evidence sufficiency assessment", "证据充分性评估", ""), ("Evidence appropriateness assessment", "证据适当性评估", ""),
  ]),
  ("Findings & Governance", "发现与治理", [
   ("Audit findings management", "审计发现管理", ""), ("Remediation tracking", "整改任务跟踪", ""),
   ("Risk & control dashboard", "风险与控制 Dashboard", ""), ("Independent auditor review", "审计人员独立复核", ""),
   ("False-positive handling & feedback", "误报处理及反馈", ""),
   ("Anomaly detection vs full audit capability distinction", "异常检测 vs 完整审计能力", "Classification: product only flags anomalies or supports full audit procedure"),
  ]),
 ]),
 ("F12", "Agent Execution Record & Independent Verification", "Agent 执行记录与独立验证", True, [
  ("Execution Logging", "执行记录", [
   ("Agent action logging", "Agent action logging", "V1"), ("Tool-call logging", "Tool-call logging", "V1"),
   ("Input parameter capture", "输入参数记录", "V1"), ("Output result capture", "输出结果记录", "V1"),
   ("Execution trace", "Execution trace", "V1/V2"), ("Execution timestamp", "执行时间记录", "V1"),
   ("Task execution status record", "任务执行状态记录", "V1"), ("Log viewing / search", "执行日志查看", "V2"),
  ]),
  ("Identity & Authorization Context", "身份与授权上下文", [
   ("Agent identity", "Agent identity", "Distinct, attributable agent identity"),
   ("Tool identity", "Tool identity", "Which tool/version was called"),
   ("User authorization record", "用户授权记录", "Delegation from human to agent recorded"),
   ("Approval record", "审批记录", ""), ("Rule/policy version record", "规则版本记录", "Which control version applied at execution time"),
   ("Data source record", "数据来源记录", ""),
  ]),
  ("Evidence Integrity & Provenance", "证据完整性与来源", [
   ("Original evidence retention", "原始证据保留", ""), ("Evidence provenance", "Evidence provenance", ""),
   ("Data lineage", "数据血缘", ""), ("Tamper-evident log", "防篡改日志", "V3"),
   ("Cryptographic hashing / hash chaining", "Cryptographic hashing", "V3"), ("Digital signatures", "Digital signatures", "V4"),
   ("External evidence anchoring (timestamp/transparency log)", "External evidence anchoring", "V3/V7"),
   ("Signing key trust boundary", "签名密钥信任边界", "Who holds keys; executor cannot forge verifier evidence"),
  ]),
  ("Independent Verification", "独立验证", [
   ("Log integrity verification", "日志完整性验证", "V3"),
   ("Log origin authenticity verification", "日志来源真实性验证", "V4"),
   ("Actual-effect verification (record vs real system state)", "执行记录与实际操作对应", "V5"),
   ("Authorization validity verification", "授权有效性验证", "V6"),
   ("Financial-rule compliance verification", "财务规则合规性验证", "V6"),
   ("Independent verifier component", "独立验证器", "V7"),
   ("Verifier/executor privilege separation", "验证者与执行者权限隔离", "V7"),
   ("Missing record detection", "缺失记录识别", ""), ("Insufficient evidence detection", "证据不足识别", ""),
   ("Replayable verification", "可重放验证", ""), ("Forged execution record detection", "伪造执行记录识别", ""),
   ("Evidence package export", "证据包导出", ""), ("Third-party audit support", "第三方审计支持", "V7"),
   ("Verification capability ladder level (V1–V7)", "验证能力阶梯等级", "Summary feature: highest V-level evidenced"),
  ]),
 ]),
 ("F13", "AI Agent Core Capabilities", "AI Agent 核心能力", False, [
  ("Task Understanding & Planning", "任务理解与规划", [
   ("Natural-language task input", "自然语言任务输入", ""), ("Finance task understanding", "财务任务理解", ""),
   ("Task planning", "Task planning", ""), ("Task decomposition", "Task decomposition", ""),
  ]),
  ("Tool Use", "工具使用", [
   ("Tool selection", "Tool selection", ""), ("Tool execution", "Tool execution", ""),
   ("MCP server / client support", "MCP 支持", "Exposes or consumes Model Context Protocol tools"),
  ]),
  ("Memory & Context", "记忆与上下文", [
   ("Memory", "Memory", ""), ("RAG", "RAG", ""), ("Context management", "上下文管理", ""),
  ]),
  ("Collaboration & Control", "协作与控制", [
   ("Multi-agent collaboration", "Multi-agent collaboration", ""), ("Human-in-the-loop", "Human-in-the-loop", ""),
   ("Long-running tasks", "长周期任务", ""), ("Human takeover", "人工接管", ""),
   ("Autonomy boundary configuration", "自主执行边界", ""), ("High-risk action confirmation", "高风险操作确认", ""),
  ]),
  ("Models & Reliability", "模型与可靠性", [
   ("Model switching", "模型切换", ""), ("Local / self-hosted model support", "本地模型支持", ""),
   ("Error detection", "错误检测", ""), ("Automatic retry", "自动重试", ""),
   ("Agent performance evaluation", "Agent 性能评估", ""), ("Inference & execution cost visibility", "推理及执行成本", ""),
  ]),
 ]),
 ("F14", "Security, Privacy & Enterprise Deployment", "安全、隐私与企业部署", False, [
  ("Identity & Access", "身份与访问", [
   ("SSO", "SSO", ""), ("MFA", "MFA", ""), ("RBAC (platform)", "RBAC", ""), ("User permission inheritance by agent", "用户权限继承", "Agent acts with no more than delegating user's rights"),
   ("Data access logging", "数据访问日志", ""),
  ]),
  ("Data Protection", "数据保护", [
   ("Encryption at rest/in transit", "数据加密", ""), ("Tenant isolation", "Tenant isolation", ""),
   ("Secret management", "Secret management", ""), ("Data residency", "数据驻留", ""),
   ("Data retention policy", "数据保留策略", ""), ("Data deletion", "数据删除", ""),
   ("No training on customer data", "客户数据不用于模型训练", ""), ("Sensitive financial data protection", "敏感财务数据保护", ""),
  ]),
  ("AI Security", "AI 安全", [
   ("Prompt injection protection", "Prompt injection 防护", ""), ("Tool injection protection", "Tool injection 防护", ""),
   ("API security", "API 安全机制", ""),
  ]),
  ("Deployment", "部署", [
   ("Cloud SaaS", "云端部署", ""), ("Private cloud / VPC", "私有化部署", ""), ("On-premises", "On-premises", ""),
   ("Backup & disaster recovery", "Backup and DR", ""),
  ]),
  ("Certifications", "认证", [
   ("SOC 1 report", "SOC 1", "Added: relevant for financial systems relied on by auditors"),
   ("SOC 2 report", "SOC 2", ""), ("ISO 27001", "ISO 27001", ""), ("GDPR compliance", "GDPR", ""),
   ("ISO 42001 (AI management)", "ISO 42001", "Added: emerging AI management certification"),
  ]),
 ]),
 ("F15", "Product Experience & Commercials", "产品体验及商业化能力", False, [
  ("Onboarding & UX", "上手与体验", [
   ("Initial configuration complexity", "初始配置复杂度", ""), ("Onboarding", "Onboarding", ""),
   ("Dashboard", "Dashboard", ""), ("User interface", "用户操作界面", ""), ("Natural-language interaction", "自然语言交互", ""),
   ("Workflow visualization", "工作流可视化", ""), ("No-code configuration", "No-code configuration", ""),
   ("Multi-language UI", "多语言", ""), ("Mobile app", "移动端", ""), ("User roles", "用户角色", ""),
   ("Admin console", "企业管理后台", ""),
  ]),
  ("Developer & Support", "开发者与支持", [
   ("API documentation quality", "API 文档质量", ""), ("Customer support", "客户支持", ""),
  ]),
  ("Pricing & Access", "定价与获取", [
   ("Free trial", "免费试用", ""), ("Free tier", "免费版本", ""), ("Subscription pricing", "订阅定价", ""),
   ("Per-user pricing", "按用户收费", ""), ("Per-transaction pricing", "按交易量收费", ""),
   ("Per-agent / usage-based AI pricing", "按 Agent 使用量收费", ""), ("Public price transparency", "价格公开程度", "Added"),
  ]),
  ("Total Cost & Fit", "总成本与适配", [
   ("Implementation cost", "实施成本", ""), ("Integration cost", "集成成本", ""), ("Long-term maintenance cost", "长期维护成本", ""),
   ("Target customer type", "客户类型", ""), ("Industry coverage", "行业覆盖", ""), ("Company size fit", "企业规模适配性", ""),
  ]),
 ]),
]

# Features added beyond the brief's initial list (all v1.0, recorded for provenance)
ADDED = {
 "E-invoice formats (UBL/Peppol/XRechnung/China e-fapiao)": "Mandatory e-invoicing (EU ViDA, China 全电发票) makes structured formats a core intake channel",
 "Document splitting (multiple docs in one file)": "Common AP intake problem observed in IDP product docs (e.g. Rossum)",
 "Expense policy enforcement": "Ramp/AppZen position pre-approval policy checks as agent features",
 "FX revaluation": "Needed to complete multi-currency close scenarios",
 "Agent-executed close task (financial reasoning)": "Brief requires distinguishing task tools vs agents doing the work",
 "Task-tracker vs automation vs agent distinction": "Brief F08 key distinction made explicit as an assessable feature",
 "Detective violation logging": "Brief F10 requires detective vs preventive distinction",
 "Controls applied to AI agent actions": "Agent identities (e.g. Microsoft Entra Agent ID) make agent-specific controls assessable",
 "Anomaly detection vs full audit capability distinction": "Brief F11 key distinction made explicit",
 "Signing key trust boundary": "Brief F12 trust-assumption requirement",
 "Verification capability ladder level (V1–V7)": "Summary of protocol D002 ladder",
 "MCP server / client support": "Tipalti and others shipped MCP in 2026 (CP034); cross-system tool access standard",
 "SOC 1 report": "Financial systems used in ICFR typically need SOC 1",
 "ISO 42001 (AI management)": "Emerging AI governance certification",
 "Public price transparency": "Most enterprise finance vendors do not publish prices; affects research and buyer friction",
 "Log viewing / search": "Separates V1 (generate) from V2 (view) per brief",
}

# Priority test mapping (L3 English name -> TC IDs)
TESTS = {
 "Native PDF ingestion": "TC001", "Header fields (number, date, supplier, amount, currency)": "TC001",
 "Scanned PDF recognition": "TC002", "Field-level confidence score": "TC002", "Low-confidence human review queue": "TC002",
 "Multi-page document handling": "TC003", "Chinese documents": "TC003", "Mixed-language documents": "TC003",
 "Duplicate invoice detection": "TC004", "Automatic account classification": "TC005",
 "Automatic journal entry generation": "TC006", "Debit/credit balance check": "TC006",
 "Auto-matching (rules)": "TC007", "One-to-one matching": "TC007", "One-to-many / many-to-one matching": "TC008",
 "Three-way matching": "TC009", "Payment authority control": "TC010", "Amount thresholds": "TC010",
 "Preventive blocking before execution": "TC010;TC011;TC012;TC018", "Segregation of duties (SoD)": "TC011",
 "SoD conflict detection": "TC011", "Vendor bank account change verification": "TC012", "Vendor change control": "TC012",
 "Task owner assignment": "TC013", "Auto-initiation of close tasks": "TC013", "Multi-system workflow orchestration": "TC014",
 "Agent-executed close task (financial reasoning)": "TC014", "Close failure recovery": "TC015",
 "Partial failure handling": "TC015", "Rollback / compensating transactions": "TC015", "Idempotency": "TC015",
 "Unusual journal entry detection": "TC016", "Audit evidence collection": "TC017", "Control execution evidence": "TC017",
 "Controls applied to AI agent actions": "TC018", "Least privilege": "TC018",
 "Missing record detection": "TC019", "Tamper-evident log": "TC020", "Log integrity verification": "TC020",
 "Forged execution record detection": "TC020", "Actual-effect verification (record vs real system state)": "TC021",
 "Cross-system execution state verification": "TC021", "Independent verifier component": "TC022",
 "Authorization validity verification": "TC022", "Verifier/executor privilege separation": "TC022",
 "Rule/policy version record": "TC023", "Rule effective-period management": "TC023", "Rule versioning": "TC023",
 "Natural-language query of financial data": "TC024", "Text-to-SQL": "TC024", "Numerical calculation accuracy": "TC024",
 "Management reporting": "TC025", "Auto-generated management commentary": "TC025",
}
