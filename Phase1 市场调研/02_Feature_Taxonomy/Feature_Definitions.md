# Feature Definitions — Financial Agent Feature Taxonomy v1.0

生成自 `source_data/feature_taxonomy.csv`（见 `Feature_Taxonomy.xlsx`）。15 个 L1、60 个 L2、336 个 L3。

## 通用规则

- **ID 冻结：** Feature ID 一经分配不再修改。新增功能追加到所属 L2 的末尾，并记录 Added_Version、Added_Reason 和 Added_Source。
- **L3 必须可以独立验证：** 每个 L3 都应能通过文档、API、源码或测试得到明确结论。
- **Availability / Automation / Evidence** 的取值见 `00_Research_Protocol/Research_Protocol.md` §4。
- 带 “Added during taxonomy v1.0” 的条目是研究过程中补充的，补充原因记在 Added_Reason 中。


## F01 Document Processing & OCR（财务文档处理与 OCR）

### F01.01 Input Formats & Ingestion（文件格式与采集）

| ID | Feature | 中文 | Definition | Tests |
|---|---|---|---|---|
| F01.01.001 | Native PDF ingestion | 原生 PDF | Accepts text-based PDF invoices/receipts | TC001 |
| F01.01.002 | Scanned PDF recognition | 扫描件 PDF 识别 | OCR on image-only PDFs incl. skew/noise | TC002 |
| F01.01.003 | Image (JPG/PNG/HEIC) recognition | 图片识别 | OCR on photos of receipts/invoices | None |
| F01.01.004 | Excel/CSV document ingestion | Excel/CSV 导入 | Reads tabular source documents | None |
| F01.01.005 | E-invoice formats (UBL/Peppol/XRechnung/China e-fapiao) ⊕ | 电子发票格式 | Parses structured e-invoice standards without OCR | None |
| F01.01.006 | Multi-page document handling | 多页文件处理 | Correctly groups and extracts across pages of one document | TC003 |
| F01.01.007 | Batch import | 批量导入 | Processes many documents in one operation | None |
| F01.01.008 | Email attachment auto-capture | 邮件附件自动获取 | Monitors mailbox and ingests attachments | None |
| F01.01.009 | Document splitting (multiple docs in one file) ⊕ | 文件拆分 | Detects document boundaries in a combined file | None |
### F01.02 Language Support（语言支持）

| ID | Feature | 中文 | Definition | Tests |
|---|---|---|---|---|
| F01.02.001 | English documents | 英文 | Extraction accuracy on English documents | None |
| F01.02.002 | Chinese documents | 中文 | Extraction accuracy on Simplified/Traditional Chinese | TC003 |
| F01.02.003 | Other languages | 其他语言 | Extraction on other languages | None |
| F01.02.004 | Mixed-language documents | 多语言混排 | Single document containing multiple languages | TC003 |
| F01.02.005 | Handwriting recognition | 手写识别 | Recognises handwritten amounts/notes | None |
### F01.03 Field Extraction（字段提取）

| ID | Feature | 中文 | Definition | Tests |
|---|---|---|---|---|
| F01.03.001 | Header fields (number, date, supplier, amount, currency) | 表头字段 | Extracts invoice number, dates, supplier, totals, currency | TC001 |
| F01.03.002 | Tax fields (GST/VAT/sales tax) | 税额识别 | Extracts tax amount, rate and tax IDs | None |
| F01.03.003 | Line-item extraction | 明细行提取 | Extracts line items with qty/price/amount | None |
| F01.03.004 | Supplier master matching | 供应商主数据匹配 | Maps extracted supplier to vendor master record | None |
| F01.03.005 | Field-level confidence score | 字段级置信度 | Exposes a confidence value per extracted field | TC002 |
### F01.04 Validation & Review（校验与复核）

| ID | Feature | 中文 | Definition | Tests |
|---|---|---|---|---|
| F01.04.001 | Arithmetic/consistency validation | 金额勾稽校验 | Checks totals = sum(lines)+tax etc. | None |
| F01.04.002 | Duplicate invoice detection | 重复发票识别 | Flags same invoice received twice incl. near-duplicates | TC004 |
| F01.04.003 | PO matching at capture | 采购订单匹配 | Matches document to PO during capture | None |
| F01.04.004 | Low-confidence human review queue | 低置信度人工复核 | Routes uncertain extractions to a reviewer | TC002 |
| F01.04.005 | Correction & learning loop | 错误修正机制 | User corrections improve future extraction | None |
### F01.05 Traceability & Posting（可追溯与入账）

| ID | Feature | 中文 | Definition | Tests |
|---|---|---|---|---|
| F01.05.001 | Original file retention | 原始文件保留 | Stores immutable original document | None |
| F01.05.002 | Source-to-field traceability | 原文与字段追溯 | Each field links to its location (page/bbox) in source | None |
| F01.05.003 | Auto-generated accounting entry | 自动生成会计凭证 | Creates draft journal/bill from document | None |
| F01.05.004 | Auto-posting with approval limits | 自动入账及审批限制 | Posts automatically only within configured limits | None |

## F02 Bookkeeping & General Ledger（智能记账与总账管理）

### F02.01 Chart of Accounts & Classification（科目与分类）

| ID | Feature | 中文 | Definition | Tests |
|---|---|---|---|---|
| F02.01.001 | Automatic account classification | 自动会计科目分类 | Suggests/assigns GL account for transactions | TC005 |
| F02.01.002 | Custom chart of accounts | 自定义会计科目表 | Supports company-specific COA and dimensions | None |
| F02.01.003 | Learning from historical transactions | 历史交易学习 | Uses past coding to classify new items | None |
| F02.01.004 | Cost center / department allocation | 成本中心及部门分配 | Assigns dimensions and allocation rules | None |
### F02.02 Journal Entries（会计分录）

| ID | Feature | 中文 | Definition | Tests |
|---|---|---|---|---|
| F02.02.001 | Automatic journal entry generation | 自动生成会计分录 | Creates balanced JEs from events | TC006 |
| F02.02.002 | Debit/credit balance check | 借贷平衡检查 | Rejects unbalanced entries | TC006 |
| F02.02.003 | Recurring entries | 周期性分录 | Schedules repeating JEs | None |
| F02.02.004 | Manual adjustment & reversal | 人工调整与冲销 | Supports adjusting and auto-reversing entries | None |
| F02.02.005 | Journal entry approval | 分录审批 | JE requires approval before posting | None |
| F02.02.006 | Posting rationale / supporting evidence link | 记账依据追溯 | Each JE links to source docs and reasoning | None |
| F02.02.007 | Error recovery for automated posting | 自动记账错误恢复 | Detects and corrects wrong automated postings | None |
### F02.03 Accruals, Deferrals & Assets（应计、递延与资产）

| ID | Feature | 中文 | Definition | Tests |
|---|---|---|---|---|
| F02.03.001 | Accruals and deferrals | 应计及递延 | Calculates and books accruals/deferrals | None |
| F02.03.002 | Prepaid amortization | 预付款摊销 | Amortises prepaid expenses on schedule | None |
| F02.03.003 | Fixed assets & depreciation | 固定资产及折旧 | Asset register and depreciation runs | None |
### F02.04 Multi-currency（多币种）

| ID | Feature | 中文 | Definition | Tests |
|---|---|---|---|---|
| F02.04.001 | Multi-currency transactions | 多币种交易 | Records foreign currency amounts with rates | None |
| F02.04.002 | FX revaluation ⊕ | 汇率重估 | Period-end revaluation of FX balances | None |

## F03 Accounts Payable, Procurement & Expenses（应付账款、采购与报销）

### F03.01 Vendor Management（供应商管理）

| ID | Feature | 中文 | Definition | Tests |
|---|---|---|---|---|
| F03.01.001 | Vendor master management | 供应商管理 | Create/maintain vendor records | None |
| F03.01.002 | Vendor bank account change verification | 供应商银行账户变更验证 | Independent verification before bank detail change takes effect | TC012 |
| F03.01.003 | Anomalous vendor identification | 异常供应商识别 | Flags suspicious/duplicate/shell vendors | None |
| F03.01.004 | Vendor statement reconciliation | 供应商对账 | Matches vendor statements to AP ledger | None |
### F03.02 Purchase-to-Pay（采购到付款）

| ID | Feature | 中文 | Definition | Tests |
|---|---|---|---|---|
| F03.02.001 | Invoice entry | 发票录入 | Creates bills from invoices | None |
| F03.02.002 | Purchase order management | 采购订单管理 | Create/approve/track POs | None |
| F03.02.003 | Two-way matching | 两单匹配 | Invoice vs PO | None |
| F03.02.004 | Three-way matching | 三单匹配 | Invoice vs PO vs goods receipt with tolerances | TC009 |
| F03.02.005 | Payment scheduling | 付款计划 | Plans payment runs by due date/cash | None |
| F03.02.006 | Payment approval | 付款审批 | Approval workflow before payment release | None |
| F03.02.007 | Duplicate payment detection | 重复付款检测 | Prevents/flags paying same obligation twice | None |
| F03.02.008 | Unauthorized payment prevention | 未授权付款防控 | Blocks payments outside authority | None |
| F03.02.009 | AP aging | 应付账龄 | Aging report of open payables | None |
| F03.02.010 | Post-payment voucher matching | 付款后凭证匹配 | Links payments to bills and bank | None |
### F03.03 Employee Spend（员工支出）

| ID | Feature | 中文 | Definition | Tests |
|---|---|---|---|---|
| F03.03.001 | Employee expense reimbursement | 员工报销 | Submit/approve/reimburse expenses | None |
| F03.03.002 | Travel expense management | 差旅费用 | Travel policy and booking-linked expenses | None |
| F03.03.003 | Corporate card transaction processing | 企业信用卡费用处理 | Card feeds, receipt matching, coding | None |
| F03.03.004 | Expense policy enforcement ⊕ | 费用政策检查 | Checks spend against policy before approval | None |

## F04 Accounts Receivable & Revenue（应收账款与收入管理）

### F04.01 Billing & Customers（开票与客户）

| ID | Feature | 中文 | Definition | Tests |
|---|---|---|---|---|
| F04.01.001 | Automated invoicing | 自动开票 | Generates customer invoices from contracts/usage | None |
| F04.01.002 | Customer management | 客户管理 | Customer master and terms | None |
| F04.01.003 | Credit notes & refunds | 退款及贷项处理 | Issues credit memos/refunds | None |
| F04.01.004 | Customer credit risk assessment | 客户信用风险 | Scores customer credit risk | None |
### F04.02 Collections & Cash Application（收款）

| ID | Feature | 中文 | Definition | Tests |
|---|---|---|---|---|
| F04.02.001 | Cash application / payment matching | 收款匹配 | Matches receipts to invoices | None |
| F04.02.002 | AR aging | 应收账龄 | Aging of open receivables | None |
| F04.02.003 | Automated dunning / collections | 自动催收 | Automated reminders/collection workflows | None |
| F04.02.004 | Bad debt identification | 坏账识别 | Flags likely uncollectible balances | None |
| F04.02.005 | Collection anomaly detection | 收款异常检测 | Unusual payer/amount/timing | None |
### F04.03 Revenue Recognition（收入确认）

| ID | Feature | 中文 | Definition | Tests |
|---|---|---|---|---|
| F04.03.001 | Revenue recognition (ASC 606/IFRS 15) | 收入确认 | Schedules and recognises revenue per contract | None |
| F04.03.002 | Contract-to-revenue linkage | 合同与收入关联 | Traces revenue to contract terms | None |
| F04.03.003 | Revenue cut-off check | 收入截止性检查 | Detects revenue in wrong period | None |

## F05 Bank & Account Reconciliation（银行对账与账户核对）

### F05.01 Data Connectivity（数据接入）

| ID | Feature | 中文 | Definition | Tests |
|---|---|---|---|---|
| F05.01.001 | Bank API connectivity | 银行 API 接入 | Direct/aggregator bank feeds | None |
| F05.01.002 | Bank statement import (CSV/MT940/CAMT/BAI2) | 银行流水导入 | File-based statement import | None |
### F05.02 Matching（匹配）

| ID | Feature | 中文 | Definition | Tests |
|---|---|---|---|---|
| F05.02.001 | Auto-matching (rules) | 自动交易匹配 | Rule-based automatic matching | TC007 |
| F05.02.002 | One-to-one matching | 一对一匹配 | Single bank line to single ledger entry | TC007 |
| F05.02.003 | One-to-many / many-to-one matching | 一对多及多对一匹配 | Aggregated matching | TC008 |
| F05.02.004 | Fuzzy matching | 模糊匹配 | Tolerant matching on text/amount/date | None |
| F05.02.005 | Cross-currency matching | 跨币种交易匹配 | Match with FX differences | None |
| F05.02.006 | Bank fee identification | 手续费识别 | Detect and book bank charges | None |
| F05.02.007 | Duplicate transaction detection | 重复交易检测 | Flags duplicated bank/ledger lines | None |
### F05.03 Exceptions & Evidence（例外与证据）

| ID | Feature | 中文 | Definition | Tests |
|---|---|---|---|---|
| F05.03.001 | Reconciling items / outstanding items | 未达账项处理 | Tracks timing differences | None |
| F05.03.002 | Exception handling workflow | 异常交易处理 | Assign/resolve unmatched items | None |
| F05.03.003 | Manual adjustment | 人工调整 | Controlled manual match/adjust | None |
| F05.03.004 | Reconciliation approval | 对账审批 | Preparer/reviewer sign-off | None |
| F05.03.005 | Reconciliation history | 对账历史记录 | Historical reconciliations retained | None |
| F05.03.006 | Reconciliation evidence retention | 对账证据保留 | Stores statements, matches, sign-offs as evidence | None |
| F05.03.007 | Cross-system balance reconciliation | 跨系统余额核对 | Compare balances between ERP/subledgers/bank | None |

## F06 Financial Q&A & Analytics（财务知识问答与分析）

### F06.01 Knowledge Q&A（知识问答）

| ID | Feature | 中文 | Definition | Tests |
|---|---|---|---|---|
| F06.01.001 | Accounting knowledge Q&A | 会计知识问答 | Answers accounting standards questions | None |
| F06.01.002 | Internal policy Q&A | 企业内部制度问答 | Answers from company policies | None |
| F06.01.003 | Source citation in answers | 信息来源引用 | Cites document/record used | None |
| F06.01.004 | Refusal / unanswerable handling | 无法回答时的处理 | Declines when insufficient data | None |
| F06.01.005 | Hallucination detection | 幻觉检测 | Detects unsupported statements | None |
### F06.02 Data Query（数据查询）

| ID | Feature | 中文 | Definition | Tests |
|---|---|---|---|---|
| F06.02.001 | Natural-language query of financial data | 财务数据库自然语言查询 | NL questions over ledger data | TC024 |
| F06.02.002 | Text-to-SQL | Text-to-SQL | Generates SQL over finance DB | TC024 |
| F06.02.003 | Numerical calculation accuracy | 数值计算准确性 | Deterministic, verifiable arithmetic | TC024 |
| F06.02.004 | Data permission enforcement in Q&A | 数据权限控制 | Answers respect user's data access | None |
### F06.03 Analysis（分析）

| ID | Feature | 中文 | Definition | Tests |
|---|---|---|---|---|
| F06.03.001 | Financial statement explanation | 财务报表解释 | Narrative explanation of statements | None |
| F06.03.002 | KPI / ratio calculation | 财务指标计算 | Computes standard metrics | None |
| F06.03.003 | Budget variance analysis | 预算差异分析 | Actual vs budget explanations | None |
| F06.03.004 | YoY / MoM analysis | 同比及环比分析 | Period comparisons | None |
| F06.03.005 | Cash flow analysis | 现金流分析 | Cash drivers and forecast | None |
| F06.03.006 | Root-cause analysis | 根因分析 | Drills to drivers of variance | None |

## F07 Reporting, Budgeting & Management Reports（财务报表、预算及管理报告）

### F07.01 Financial Statements（财务报表）

| ID | Feature | 中文 | Definition | Tests |
|---|---|---|---|---|
| F07.01.001 | Balance sheet | 资产负债表 | The product supports: balance sheet | None |
| F07.01.002 | Income statement | 利润表 | The product supports: income statement | None |
| F07.01.003 | Cash flow statement | 现金流量表 | The product supports: cash flow statement | None |
| F07.01.004 | Trial balance | 试算平衡表 | The product supports: trial balance | None |
| F07.01.005 | Management reporting | 管理报表 | Custom management packs | TC025 |
### F07.02 Planning（预算与预测）

| ID | Feature | 中文 | Definition | Tests |
|---|---|---|---|---|
| F07.02.001 | Budgeting | 预算编制 | The product supports: budgeting | None |
| F07.02.002 | Rolling forecast | 滚动预测 | The product supports: rolling forecast | None |
| F07.02.003 | Actual vs budget comparison | 实际与预算比较 | The product supports: actual vs budget comparison | None |
### F07.03 Consolidation（合并）

| ID | Feature | 中文 | Definition | Tests |
|---|---|---|---|---|
| F07.03.001 | Multi-entity reporting | 多实体报表 | The product supports: multi-entity reporting | None |
| F07.03.002 | Consolidation | 合并报表 | The product supports: consolidation | None |
| F07.03.003 | Intercompany elimination | 内部交易抵销 | The product supports: intercompany elimination | None |
### F07.04 Report Delivery & Lineage（报告输出与血缘）

| ID | Feature | 中文 | Definition | Tests |
|---|---|---|---|---|
| F07.04.001 | Auto-generated management commentary | 自动生成管理层解释 | LLM-drafted narrative | TC025 |
| F07.04.002 | Finance dashboard | 财务 Dashboard | The product supports: finance dashboard | None |
| F07.04.003 | Report data lineage | 报表数据血缘 | Drill from report figure to transactions | None |
| F07.04.004 | Report version control | 报表版本管理 | The product supports: report version control | None |
| F07.04.005 | Export Excel/PDF/API | Excel、PDF 及 API 导出 | The product supports: export excel/pdf/api | None |

## F08 Intelligent Financial Close（智能财务月结）  ★重点领域

**评估规则：** 每个产品必须在 F08.04.003 中归类为以下之一：(a) 任务管理（清单、责任人、状态）；(b) 规则自动化（预设规则执行匹配/分录）；(c) Agent（理解任务内容、调用数据与工具完成任务、给出推理和证据，并在失败时恢复）。只有 (c) 才能在 F08.02.009 获得 Native。

### F08.01 Close Planning & Orchestration（月结计划与编排）

| ID | Feature | 中文 | Definition | Tests |
|---|---|---|---|---|
| F08.01.001 | Close checklist | 月结任务清单 | Template of close tasks per period | None |
| F08.01.002 | Task owner assignment | 任务责任人分配 | Owner/reviewer per task | TC013 |
| F08.01.003 | Close calendar | 月结日历 | Day-by-day schedule (WD-3..WD+5) | None |
| F08.01.004 | Task dependencies | 任务依赖关系 | Predecessor/successor enforcement | None |
| F08.01.005 | Auto-initiation of close tasks | 自动发起月结任务 | Tasks created/started automatically on period trigger | TC013 |
| F08.01.006 | Cross-department collaboration | 跨部门协作 | Requests to non-finance contributors | None |
| F08.01.007 | Automated reminders / escalation | 自动催办 | The product supports: automated reminders / escalation | None |
| F08.01.008 | Close status tracking | 月结状态追踪 | Real-time progress view | None |
| F08.01.009 | Blocker identification | 阻塞原因识别 | Explains why a task is stuck | None |
### F08.02 Close Execution（月结执行）

| ID | Feature | 中文 | Definition | Tests |
|---|---|---|---|---|
| F08.02.001 | Accrual processing in close | 应计费用处理 | Agent/automation prepares accruals | None |
| F08.02.002 | Prepaid & amortization in close | 预付款及摊销 | The product supports: prepaid & amortization in close | None |
| F08.02.003 | Depreciation run in close | 固定资产折旧 | The product supports: depreciation run in close | None |
| F08.02.004 | Inventory reconciliation | 存货核对 | The product supports: inventory reconciliation | None |
| F08.02.005 | Bank reconciliation in close | 银行对账 | The product supports: bank reconciliation in close | None |
| F08.02.006 | AP/AR subledger reconciliation | AP/AR 对账 | Subledger to GL tie-out | None |
| F08.02.007 | Intercompany reconciliation | 内部往来对账 | The product supports: intercompany reconciliation | None |
| F08.02.008 | Balance sheet account reconciliation | 资产负债表科目对账 | The product supports: balance sheet account reconciliation | None |
| F08.02.009 | Agent-executed close task (financial reasoning) ⊕ | Agent 执行月结任务 | Agent performs task content (not just tracks it) with reasoning | TC014 |
### F08.03 Review & Analysis（复核与分析）

| ID | Feature | 中文 | Definition | Tests |
|---|---|---|---|---|
| F08.03.001 | Abnormal balance check | 异常余额检查 | The product supports: abnormal balance check | None |
| F08.03.002 | Flux / variance explanation | 月结差异解释 | Explains period-over-period movements | None |
| F08.03.003 | Close evidence collection | 月结证据收集 | Supporting docs attached to tasks | None |
| F08.03.004 | Review and sign-off | 复核及签批 | Preparer/reviewer sign-off with timestamps | None |
| F08.03.005 | Cross-period consistency check | 跨期间一致性检查 | The product supports: cross-period consistency check | None |
| F08.03.006 | Post-close adjustment handling | 月结后调整 | Controlled reopening/adjustments | None |
### F08.04 Resilience & Auditability（韧性与可审计性）

| ID | Feature | 中文 | Definition | Tests |
|---|---|---|---|---|
| F08.04.001 | Close failure recovery | 月结失败恢复 | Resume/retry/rollback when a step fails | TC015 |
| F08.04.002 | Close process auditability | 月结过程可审计性 | Full who/what/when trail of close | None |
| F08.04.003 | Task-tracker vs automation vs agent distinction ⊕ | 任务管理 vs 自动化 vs Agent | Classification field: product only tracks tasks / runs rules / reasons and executes | None |

## F09 Cross-system Workflow Orchestration（跨系统财务流程协作）  ★重点领域

**评估规则：** 区分“有连接器”（Integration）和“能跨系统完成一个事务并验证结果”（F09.04.*）。幂等、补偿事务、执行状态回读是区分点。

### F09.01 System Connectivity（系统接入）

| ID | Feature | 中文 | Definition | Tests |
|---|---|---|---|---|
| F09.01.001 | ERP integration | ERP 集成 | The product supports: erp integration | None |
| F09.01.002 | Accounting software integration | 会计软件集成 | The product supports: accounting software integration | None |
| F09.01.003 | Banking system integration | 银行系统集成 | The product supports: banking system integration | None |
| F09.01.004 | CRM integration | CRM 集成 | The product supports: crm integration | None |
| F09.01.005 | HR & payroll integration | HR 及 Payroll 集成 | The product supports: hr & payroll integration | None |
| F09.01.006 | Excel integration | Excel 集成 | The product supports: excel integration | None |
| F09.01.007 | Email integration | Email 集成 | The product supports: email integration | None |
| F09.01.008 | Chat (Slack/Teams/飞书/钉钉) integration | 即时通信集成 | The product supports: chat (slack/teams/飞书/钉钉) integration | None |
| F09.01.009 | API calls | API 调用 | The product supports: api calls | None |
| F09.01.010 | Webhooks | Webhook | The product supports: webhooks | None |
| F09.01.011 | RPA / UI automation | RPA | For systems without APIs | None |
| F09.01.012 | Cross-system authentication | 跨系统身份认证 | Credential/OAuth handling per system | None |
### F09.02 Data Harmonization（数据协调）

| ID | Feature | 中文 | Definition | Tests |
|---|---|---|---|---|
| F09.02.001 | Data format transformation | 数据格式转换 | The product supports: data format transformation | None |
| F09.02.002 | Master data matching | 主数据匹配 | The product supports: master data matching | None |
| F09.02.003 | Cross-system data consistency check | 数据一致性检查 | The product supports: cross-system data consistency check | None |
### F09.03 Orchestration（编排）

| ID | Feature | 中文 | Definition | Tests |
|---|---|---|---|---|
| F09.03.001 | Multi-system workflow orchestration | 多系统工作流编排 | The product supports: multi-system workflow orchestration | TC014 |
| F09.03.002 | Agent autonomous tool selection | Agent 自主选择工具 | The product supports: agent autonomous tool selection | None |
| F09.03.003 | Long-running task management | 长周期任务管理 | Days/weeks-long processes with state | None |
### F09.04 Transactional Integrity（事务完整性）

| ID | Feature | 中文 | Definition | Tests |
|---|---|---|---|---|
| F09.04.001 | Cross-system transaction handling | 跨系统事务处理 | The product supports: cross-system transaction handling | None |
| F09.04.002 | Idempotency | 幂等性 | Re-running does not duplicate effects | TC015 |
| F09.04.003 | Duplicate execution prevention | 重复执行防控 | The product supports: duplicate execution prevention | None |
| F09.04.004 | Partial failure handling | 部分失败处理 | The product supports: partial failure handling | TC015 |
| F09.04.005 | Rollback / compensating transactions | Rollback 或补偿事务 | The product supports: rollback / compensating transactions | TC015 |
| F09.04.006 | Cross-system evidence linkage | 跨系统证据关联 | Single trace across systems | None |
| F09.04.007 | Cross-system execution state verification | 跨系统执行状态验证 | Reads back target system to confirm effect | TC021 |

## F10 Customizable Internal Controls（企业自定义内控规则）  ★重点领域

**评估规则：** F10.05.002（事前拦截）与 F10.05.003（事后记录）必须分别评估。只在操作完成后报告违规的产品，F10.05.002 不能标 Native。F10.05.007 评估同样的控制是否适用于 AI Agent 身份。

### F10.01 Authorization Rules（授权规则）

| ID | Feature | 中文 | Definition | Tests |
|---|---|---|---|---|
| F10.01.001 | Custom approval rules | 企业自定义审批规则 | The product supports: custom approval rules | None |
| F10.01.002 | Amount thresholds | 金额阈值 | The product supports: amount thresholds | TC010 |
| F10.01.003 | Multi-level approval | 多级审批 | The product supports: multi-level approval | None |
| F10.01.004 | Segregation of duties (SoD) | 职责分离 | The product supports: segregation of duties (sod) | TC011 |
| F10.01.005 | Maker-checker | 制单-复核 | The product supports: maker-checker | None |
| F10.01.006 | Role-based access control (RBAC) | RBAC | The product supports: role-based access control (rbac) | None |
| F10.01.007 | Attribute-based access control (ABAC) | ABAC | The product supports: attribute-based access control (abac) | None |
| F10.01.008 | Least privilege | 最小权限 | The product supports: least privilege | TC018 |
### F10.02 Business Controls（业务控制）

| ID | Feature | 中文 | Definition | Tests |
|---|---|---|---|---|
| F10.02.001 | Budget control | 预算控制 | The product supports: budget control | None |
| F10.02.002 | Procurement authorization control | 采购授权控制 | The product supports: procurement authorization control | None |
| F10.02.003 | Vendor change control | 供应商变更控制 | The product supports: vendor change control | TC012 |
| F10.02.004 | Payment authority control | 付款权限控制 | The product supports: payment authority control | TC010 |
| F10.02.005 | Journal entry controls | 分录控制 | The product supports: journal entry controls | None |
| F10.02.006 | Accounting policy configuration | 企业会计政策配置 | The product supports: accounting policy configuration | None |
### F10.03 Control Frameworks（控制框架）

| ID | Feature | 中文 | Definition | Tests |
|---|---|---|---|---|
| F10.03.001 | SOX control mapping | SOX 控制映射 | The product supports: sox control mapping | None |
| F10.03.002 | ITGC control mapping | ITGC 控制映射 | The product supports: itgc control mapping | None |
| F10.03.003 | Risk & control matrix (RCM) | 风险与控制矩阵 | The product supports: risk & control matrix (rcm) | None |
### F10.04 Policy Engineering（规则工程）

| ID | Feature | 中文 | Definition | Tests |
|---|---|---|---|---|
| F10.04.001 | Policy as code | Policy as Code | Machine-executable rules | None |
| F10.04.002 | Natural language to control rule | 自然语言转换为控制规则 | The product supports: natural language to control rule | None |
| F10.04.003 | Rule versioning | 规则版本管理 | The product supports: rule versioning | TC023 |
| F10.04.004 | Rule effective-period management | 规则生效期间管理 | The product supports: rule effective-period management | TC023 |
| F10.04.005 | Rule conflict detection | 规则冲突检测 | The product supports: rule conflict detection | None |
| F10.04.006 | Rule testing & simulation | 规则测试及模拟 | The product supports: rule testing & simulation | None |
### F10.05 Enforcement & Evidence（执行与证据）

| ID | Feature | 中文 | Definition | Tests |
|---|---|---|---|---|
| F10.05.001 | Exception approval | 例外审批 | The product supports: exception approval | None |
| F10.05.002 | Preventive blocking before execution | 事前自动拦截违规操作 | Blocks the action BEFORE it executes (vs detective) | TC010;TC011;TC012;TC018 |
| F10.05.003 | Detective violation logging ⊕ | 事后记录违规 | Records violation after the fact | None |
| F10.05.004 | Violation notification | 违规通知 | The product supports: violation notification | None |
| F10.05.005 | Control execution evidence | 控制执行证据 | The product supports: control execution evidence | TC017 |
| F10.05.006 | Control effectiveness testing | 控制有效性测试 | The product supports: control effectiveness testing | None |
| F10.05.007 | Controls applied to AI agent actions ⊕ | 对 AI Agent 操作施加控制 | Same controls enforced on agent identities as on humans | TC018 |

## F11 Continuous Internal Auditing（持续性内部审计）  ★重点领域

**评估规则：** F11.04.006 区分“只做异常检测/风险评分”和“支持完整审计程序（抽样、测试、底稿、证据评价、发现、整改）”。异常检测不等于审计能力。

### F11.01 Monitoring（监控）

| ID | Feature | 中文 | Definition | Tests |
|---|---|---|---|---|
| F11.01.001 | Full-population transaction monitoring | 全量交易监控 | The product supports: full-population transaction monitoring | None |
| F11.01.002 | Real-time transaction monitoring | 实时交易监控 | The product supports: real-time transaction monitoring | None |
| F11.01.003 | Risk scoring | 风险评分 | The product supports: risk scoring | None |
| F11.01.004 | Continuous control monitoring | 持续性控制监控 | The product supports: continuous control monitoring | None |
### F11.02 Detection Analytics（检测分析）

| ID | Feature | 中文 | Definition | Tests |
|---|---|---|---|---|
| F11.02.001 | Anomalous transaction detection | 异常交易检测 | The product supports: anomalous transaction detection | None |
| F11.02.002 | Duplicate payment detection (audit) | 重复付款检测 | The product supports: duplicate payment detection (audit) | None |
| F11.02.003 | Unusual journal entry detection | 异常会计分录识别 | The product supports: unusual journal entry detection | TC016 |
| F11.02.004 | Management override detection | 管理层凌驾控制识别 | The product supports: management override detection | None |
| F11.02.005 | Unauthorized activity detection | 未授权操作检测 | The product supports: unauthorized activity detection | None |
| F11.02.006 | SoD conflict detection | 职责分离冲突检测 | The product supports: sod conflict detection | TC011 |
| F11.02.007 | Related-party transaction identification | 关联方交易识别 | The product supports: related-party transaction identification | None |
| F11.02.008 | Fraud risk indicators | 财务舞弊风险提示 | The product supports: fraud risk indicators | None |
### F11.03 Audit Execution（审计执行）

| ID | Feature | 中文 | Definition | Tests |
|---|---|---|---|---|
| F11.03.001 | Automated sampling | 自动抽样 | The product supports: automated sampling | None |
| F11.03.002 | Automated control testing | 自动执行控制测试 | The product supports: automated control testing | None |
| F11.03.003 | Auto-generated workpapers | 自动生成审计底稿 | The product supports: auto-generated workpapers | None |
| F11.03.004 | Audit evidence collection | 审计证据收集 | The product supports: audit evidence collection | TC017 |
| F11.03.005 | Evidence sufficiency assessment | 证据充分性评估 | The product supports: evidence sufficiency assessment | None |
| F11.03.006 | Evidence appropriateness assessment | 证据适当性评估 | The product supports: evidence appropriateness assessment | None |
### F11.04 Findings & Governance（发现与治理）

| ID | Feature | 中文 | Definition | Tests |
|---|---|---|---|---|
| F11.04.001 | Audit findings management | 审计发现管理 | The product supports: audit findings management | None |
| F11.04.002 | Remediation tracking | 整改任务跟踪 | The product supports: remediation tracking | None |
| F11.04.003 | Risk & control dashboard | 风险与控制 Dashboard | The product supports: risk & control dashboard | None |
| F11.04.004 | Independent auditor review | 审计人员独立复核 | The product supports: independent auditor review | None |
| F11.04.005 | False-positive handling & feedback | 误报处理及反馈 | The product supports: false-positive handling & feedback | None |
| F11.04.006 | Anomaly detection vs full audit capability distinction ⊕ | 异常检测 vs 完整审计能力 | Classification: product only flags anomalies or supports full audit procedure | None |

## F12 Agent Execution Record & Independent Verification（Agent 执行记录与独立验证）  ★重点领域

**评估规则（V1–V7 阶梯）：** V1 生成日志 → V2 可查看 → V3 完整性可验证 → V4 来源真实性可验证 → V5 能验证实际操作确实发生 → V6 能验证操作符合授权和控制 → V7 独立第三方在明确信任假设下可验证。支持日志、哈希、签名或可观测性，**不等于**支持独立执行验证。F12.04.014 记录证据所支持的最高等级，且每一级都必须有证据。

### F12.01 Execution Logging（执行记录）

| ID | Feature | 中文 | Definition | Tests |
|---|---|---|---|---|
| F12.01.001 | Agent action logging | Agent action logging | The product supports: agent action logging (verification ladder V1) | None |
| F12.01.002 | Tool-call logging | Tool-call logging | The product supports: tool-call logging (verification ladder V1) | None |
| F12.01.003 | Input parameter capture | 输入参数记录 | The product supports: input parameter capture (verification ladder V1) | None |
| F12.01.004 | Output result capture | 输出结果记录 | The product supports: output result capture (verification ladder V1) | None |
| F12.01.005 | Execution trace | Execution trace | The product supports: execution trace (verification ladder V1/V2) | None |
| F12.01.006 | Execution timestamp | 执行时间记录 | The product supports: execution timestamp (verification ladder V1) | None |
| F12.01.007 | Task execution status record | 任务执行状态记录 | The product supports: task execution status record (verification ladder V1) | None |
| F12.01.008 | Log viewing / search ⊕ | 执行日志查看 | The product supports: log viewing / search (verification ladder V2) | None |
### F12.02 Identity & Authorization Context（身份与授权上下文）

| ID | Feature | 中文 | Definition | Tests |
|---|---|---|---|---|
| F12.02.001 | Agent identity | Agent identity | Distinct, attributable agent identity | None |
| F12.02.002 | Tool identity | Tool identity | Which tool/version was called | None |
| F12.02.003 | User authorization record | 用户授权记录 | Delegation from human to agent recorded | None |
| F12.02.004 | Approval record | 审批记录 | The product supports: approval record | None |
| F12.02.005 | Rule/policy version record | 规则版本记录 | Which control version applied at execution time | TC023 |
| F12.02.006 | Data source record | 数据来源记录 | The product supports: data source record | None |
### F12.03 Evidence Integrity & Provenance（证据完整性与来源）

| ID | Feature | 中文 | Definition | Tests |
|---|---|---|---|---|
| F12.03.001 | Original evidence retention | 原始证据保留 | The product supports: original evidence retention | None |
| F12.03.002 | Evidence provenance | Evidence provenance | The product supports: evidence provenance | None |
| F12.03.003 | Data lineage | 数据血缘 | The product supports: data lineage | None |
| F12.03.004 | Tamper-evident log | 防篡改日志 | The product supports: tamper-evident log (verification ladder V3) | TC020 |
| F12.03.005 | Cryptographic hashing / hash chaining | Cryptographic hashing | The product supports: cryptographic hashing / hash chaining (verification ladder V3) | None |
| F12.03.006 | Digital signatures | Digital signatures | The product supports: digital signatures (verification ladder V4) | None |
| F12.03.007 | External evidence anchoring (timestamp/transparency log) | External evidence anchoring | The product supports: external evidence anchoring (timestamp/transparency log) (verification ladder V3/V7) | None |
| F12.03.008 | Signing key trust boundary ⊕ | 签名密钥信任边界 | Who holds keys; executor cannot forge verifier evidence | None |
### F12.04 Independent Verification（独立验证）

| ID | Feature | 中文 | Definition | Tests |
|---|---|---|---|---|
| F12.04.001 | Log integrity verification | 日志完整性验证 | The product supports: log integrity verification (verification ladder V3) | TC020 |
| F12.04.002 | Log origin authenticity verification | 日志来源真实性验证 | The product supports: log origin authenticity verification (verification ladder V4) | None |
| F12.04.003 | Actual-effect verification (record vs real system state) | 执行记录与实际操作对应 | The product supports: actual-effect verification (record vs real system state) (verification ladder V5) | TC021 |
| F12.04.004 | Authorization validity verification | 授权有效性验证 | The product supports: authorization validity verification (verification ladder V6) | TC022 |
| F12.04.005 | Financial-rule compliance verification | 财务规则合规性验证 | The product supports: financial-rule compliance verification (verification ladder V6) | None |
| F12.04.006 | Independent verifier component | 独立验证器 | The product supports: independent verifier component (verification ladder V7) | TC022 |
| F12.04.007 | Verifier/executor privilege separation | 验证者与执行者权限隔离 | The product supports: verifier/executor privilege separation (verification ladder V7) | TC022 |
| F12.04.008 | Missing record detection | 缺失记录识别 | The product supports: missing record detection | TC019 |
| F12.04.009 | Insufficient evidence detection | 证据不足识别 | The product supports: insufficient evidence detection | None |
| F12.04.010 | Replayable verification | 可重放验证 | The product supports: replayable verification | None |
| F12.04.011 | Forged execution record detection | 伪造执行记录识别 | The product supports: forged execution record detection | TC020 |
| F12.04.012 | Evidence package export | 证据包导出 | The product supports: evidence package export | None |
| F12.04.013 | Third-party audit support | 第三方审计支持 | The product supports: third-party audit support (verification ladder V7) | None |
| F12.04.014 | Verification capability ladder level (V1–V7) ⊕ | 验证能力阶梯等级 | Summary feature: highest V-level evidenced | None |

## F13 AI Agent Core Capabilities（AI Agent 核心能力）

### F13.01 Task Understanding & Planning（任务理解与规划）

| ID | Feature | 中文 | Definition | Tests |
|---|---|---|---|---|
| F13.01.001 | Natural-language task input | 自然语言任务输入 | The product supports: natural-language task input | None |
| F13.01.002 | Finance task understanding | 财务任务理解 | The product supports: finance task understanding | None |
| F13.01.003 | Task planning | Task planning | The product supports: task planning | None |
| F13.01.004 | Task decomposition | Task decomposition | The product supports: task decomposition | None |
### F13.02 Tool Use（工具使用）

| ID | Feature | 中文 | Definition | Tests |
|---|---|---|---|---|
| F13.02.001 | Tool selection | Tool selection | The product supports: tool selection | None |
| F13.02.002 | Tool execution | Tool execution | The product supports: tool execution | None |
| F13.02.003 | MCP server / client support ⊕ | MCP 支持 | Exposes or consumes Model Context Protocol tools | None |
### F13.03 Memory & Context（记忆与上下文）

| ID | Feature | 中文 | Definition | Tests |
|---|---|---|---|---|
| F13.03.001 | Memory | Memory | The product supports: memory | None |
| F13.03.002 | RAG | RAG | The product supports: rag | None |
| F13.03.003 | Context management | 上下文管理 | The product supports: context management | None |
### F13.04 Collaboration & Control（协作与控制）

| ID | Feature | 中文 | Definition | Tests |
|---|---|---|---|---|
| F13.04.001 | Multi-agent collaboration | Multi-agent collaboration | The product supports: multi-agent collaboration | None |
| F13.04.002 | Human-in-the-loop | Human-in-the-loop | The product supports: human-in-the-loop | None |
| F13.04.003 | Long-running tasks | 长周期任务 | The product supports: long-running tasks | None |
| F13.04.004 | Human takeover | 人工接管 | The product supports: human takeover | None |
| F13.04.005 | Autonomy boundary configuration | 自主执行边界 | The product supports: autonomy boundary configuration | None |
| F13.04.006 | High-risk action confirmation | 高风险操作确认 | The product supports: high-risk action confirmation | None |
### F13.05 Models & Reliability（模型与可靠性）

| ID | Feature | 中文 | Definition | Tests |
|---|---|---|---|---|
| F13.05.001 | Model switching | 模型切换 | The product supports: model switching | None |
| F13.05.002 | Local / self-hosted model support | 本地模型支持 | The product supports: local / self-hosted model support | None |
| F13.05.003 | Error detection | 错误检测 | The product supports: error detection | None |
| F13.05.004 | Automatic retry | 自动重试 | The product supports: automatic retry | None |
| F13.05.005 | Agent performance evaluation | Agent 性能评估 | The product supports: agent performance evaluation | None |
| F13.05.006 | Inference & execution cost visibility | 推理及执行成本 | The product supports: inference & execution cost visibility | None |

## F14 Security, Privacy & Enterprise Deployment（安全、隐私与企业部署）

**评估规则：** 认证区分“厂商自述”（E1）与“可独立核实”（如 trust center 提供的报告、认证机构证书查询，E2+）。

### F14.01 Identity & Access（身份与访问）

| ID | Feature | 中文 | Definition | Tests |
|---|---|---|---|---|
| F14.01.001 | SSO | SSO | The product supports: sso | None |
| F14.01.002 | MFA | MFA | The product supports: mfa | None |
| F14.01.003 | RBAC (platform) | RBAC | The product supports: rbac (platform) | None |
| F14.01.004 | User permission inheritance by agent | 用户权限继承 | Agent acts with no more than delegating user's rights | None |
| F14.01.005 | Data access logging | 数据访问日志 | The product supports: data access logging | None |
### F14.02 Data Protection（数据保护）

| ID | Feature | 中文 | Definition | Tests |
|---|---|---|---|---|
| F14.02.001 | Encryption at rest/in transit | 数据加密 | The product supports: encryption at rest/in transit | None |
| F14.02.002 | Tenant isolation | Tenant isolation | The product supports: tenant isolation | None |
| F14.02.003 | Secret management | Secret management | The product supports: secret management | None |
| F14.02.004 | Data residency | 数据驻留 | The product supports: data residency | None |
| F14.02.005 | Data retention policy | 数据保留策略 | The product supports: data retention policy | None |
| F14.02.006 | Data deletion | 数据删除 | The product supports: data deletion | None |
| F14.02.007 | No training on customer data | 客户数据不用于模型训练 | The product supports: no training on customer data | None |
| F14.02.008 | Sensitive financial data protection | 敏感财务数据保护 | The product supports: sensitive financial data protection | None |
### F14.03 AI Security（AI 安全）

| ID | Feature | 中文 | Definition | Tests |
|---|---|---|---|---|
| F14.03.001 | Prompt injection protection | Prompt injection 防护 | The product supports: prompt injection protection | None |
| F14.03.002 | Tool injection protection | Tool injection 防护 | The product supports: tool injection protection | None |
| F14.03.003 | API security | API 安全机制 | The product supports: api security | None |
### F14.04 Deployment（部署）

| ID | Feature | 中文 | Definition | Tests |
|---|---|---|---|---|
| F14.04.001 | Cloud SaaS | 云端部署 | The product supports: cloud saas | None |
| F14.04.002 | Private cloud / VPC | 私有化部署 | The product supports: private cloud / vpc | None |
| F14.04.003 | On-premises | On-premises | The product supports: on-premises | None |
| F14.04.004 | Backup & disaster recovery | Backup and DR | The product supports: backup & disaster recovery | None |
### F14.05 Certifications（认证）

| ID | Feature | 中文 | Definition | Tests |
|---|---|---|---|---|
| F14.05.001 | SOC 1 report ⊕ | SOC 1 | Added: relevant for financial systems relied on by auditors | None |
| F14.05.002 | SOC 2 report | SOC 2 | The product supports: soc 2 report | None |
| F14.05.003 | ISO 27001 | ISO 27001 | The product supports: iso 27001 | None |
| F14.05.004 | GDPR compliance | GDPR | The product supports: gdpr compliance | None |
| F14.05.005 | ISO 42001 (AI management) ⊕ | ISO 42001 | Added: emerging AI management certification | None |

## F15 Product Experience & Commercials（产品体验及商业化能力）

### F15.01 Onboarding & UX（上手与体验）

| ID | Feature | 中文 | Definition | Tests |
|---|---|---|---|---|
| F15.01.001 | Initial configuration complexity | 初始配置复杂度 | The product supports: initial configuration complexity | None |
| F15.01.002 | Onboarding | Onboarding | The product supports: onboarding | None |
| F15.01.003 | Dashboard | Dashboard | The product supports: dashboard | None |
| F15.01.004 | User interface | 用户操作界面 | The product supports: user interface | None |
| F15.01.005 | Natural-language interaction | 自然语言交互 | The product supports: natural-language interaction | None |
| F15.01.006 | Workflow visualization | 工作流可视化 | The product supports: workflow visualization | None |
| F15.01.007 | No-code configuration | No-code configuration | The product supports: no-code configuration | None |
| F15.01.008 | Multi-language UI | 多语言 | The product supports: multi-language ui | None |
| F15.01.009 | Mobile app | 移动端 | The product supports: mobile app | None |
| F15.01.010 | User roles | 用户角色 | The product supports: user roles | None |
| F15.01.011 | Admin console | 企业管理后台 | The product supports: admin console | None |
### F15.02 Developer & Support（开发者与支持）

| ID | Feature | 中文 | Definition | Tests |
|---|---|---|---|---|
| F15.02.001 | API documentation quality | API 文档质量 | The product supports: api documentation quality | None |
| F15.02.002 | Customer support | 客户支持 | The product supports: customer support | None |
### F15.03 Pricing & Access（定价与获取）

| ID | Feature | 中文 | Definition | Tests |
|---|---|---|---|---|
| F15.03.001 | Free trial | 免费试用 | The product supports: free trial | None |
| F15.03.002 | Free tier | 免费版本 | The product supports: free tier | None |
| F15.03.003 | Subscription pricing | 订阅定价 | The product supports: subscription pricing | None |
| F15.03.004 | Per-user pricing | 按用户收费 | The product supports: per-user pricing | None |
| F15.03.005 | Per-transaction pricing | 按交易量收费 | The product supports: per-transaction pricing | None |
| F15.03.006 | Per-agent / usage-based AI pricing | 按 Agent 使用量收费 | The product supports: per-agent / usage-based ai pricing | None |
| F15.03.007 | Public price transparency ⊕ | 价格公开程度 | Added | None |
### F15.04 Total Cost & Fit（总成本与适配）

| ID | Feature | 中文 | Definition | Tests |
|---|---|---|---|---|
| F15.04.001 | Implementation cost | 实施成本 | The product supports: implementation cost | None |
| F15.04.002 | Integration cost | 集成成本 | The product supports: integration cost | None |
| F15.04.003 | Long-term maintenance cost | 长期维护成本 | The product supports: long-term maintenance cost | None |
| F15.04.004 | Target customer type | 客户类型 | The product supports: target customer type | None |
| F15.04.005 | Industry coverage | 行业覆盖 | The product supports: industry coverage | None |
| F15.04.006 | Company size fit | 企业规模适配性 | The product supports: company size fit | None |

⊕ = 研究中补充的功能（原因见 Feature_Taxonomy.xlsx 的 Added_Reason 列）。
