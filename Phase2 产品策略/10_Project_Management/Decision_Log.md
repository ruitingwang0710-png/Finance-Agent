# Decision Log — Phase 2

Phase 1 的决定（D001–D009）在 `01_Market_Research/00_Research_Protocol/Decision_Log.md`，编号延续，不重新分配。
"发起人决策"是 Bonnie 做的暂定战略决策；"研究方法决定"是研究者为满足简报要求做的处理，Bonnie 可以推翻。

| ID | 日期 | 类型 | 决定 | 理由/来源 | 影响 |
|---|---|---|---|---|---|
| D010 | 2026-12-09 | 发起人决策 | 路径 E→B→A，从第一阶段起内置 C（控制 + 独立执行验证） | Bonnie Phase 2 简报 | Product_Strategy_v1.0 |
| D011 | 2026-12-09 | 发起人决策 | 市场：P0 澳洲（验证 + 首次商业化），P1 中国（只研究，不部署），P1 美国（对标） | Bonnie Phase 2 简报 | 所有法规与竞品研究以澳洲为主 |
| D012 | 2026-12-09 | 发起人决策 | 首批客户：澳洲会计事务所、记账事务所、成长型中小企业、中型财务团队 | Bonnie Phase 2 简报 | 环境 E1/E2/E4 优先，E3 次之 |
| D013 | 2026-12-09 | 发起人决策 | 第一个产品 = AP Agent | Phase 2A 简报；选择矩阵 AP 在 5 套权重中都排第 1 | Task 3–10 全部围绕 AP |
| D014 | 2026-12-09 | 发起人决策 | 银行对账作为 AP 付款后验证组件，以后可能独立 | Phase 2A 简报 | Bank_Reconciliation_Process_Analysis.md |
| D015 | 2026-12-09 | 发起人决策 | 先集成 Xero，MYOB 后续 | Phase 2A 简报 | Xero API 限额与条款纳入规则 BR-42 |
| D016 | 2026-12-09 | 发起人决策 | v1 不执行真实银行付款 | Phase 2A 简报 | BR-31；付款流程只到生成文件为止 |
| D017 | 2026-12-09 | 发起人决策 | 保留假设 H-A1–H-A7 | Phase 2A 简报 | Business_Hypothesis_Validation（Task 7） |
| D018 | 2026-12-09 | 研究方法决定 | Phase 2 结构化数据继续以 Phase 1 的 source_data 为唯一事实来源，新文件以 `p2_` 为前缀；生成脚本放在 `02_Product_Strategy/_build/`；人工任务（MA017+）、来源（S0292+）、问题（Q012+）、决定（D010+）的编号沿用 Phase 1 序列 | 简报要求"复用现有 source_data 和脚本机制""不得重新分配已有唯一编号" | 不要手工改 xlsx |
| D019 | 2026-12-09 | 研究方法决定 | 流程分为 Reference Process（有官方或厂商文档来源）和 Hypothetical Process（一般实务，无来源）两类；没有"观察到的客户流程"这一类 | 简报禁止把未经访谈的流程说成客户流程 | 34 个步骤：17 Reference，17 Hypothetical |
| D020 | 2026-12-09 | 研究方法决定 | 付款后验证的结果中，"付到正确账户"必须有银行出具、含目的账户的证据；拿不到时判为 Insufficient Evidence | ABA 规范（S0300）和 CoP（S0296）表明对账单与 ABA 文件都不能证明目的账户 | BR-35；Task 5 的结果分类 |
| D021 | 2026-12-09 | 研究方法决定 | 新增 ID 格式：流程 AP-<段><序号>；规则 BR-xx；异常 EX-xx；后续任务使用 RK-（风险）、CT-（控制）、RQ-（需求）、US-（用户故事）、AT-（验收测试） | 简报要求新增 ID 类型，并保证追溯链完整 | 全部 Phase 2A 文件 |
| D022 | 2026-12-09 | 研究方法决定 | V7 保留 Phase 1 定义：独立第三方在明确的信任假设下完成验证。简报中 "Independent Review" 描述的是支持第三方复核的产品能力，记为需求 IVR-07 "V7-ready"。产品只能声称"支持 V7 复核" | 简报要求保留原定义，差异要记录并解决 | Independent_Verification_Requirements.md 第 3 节；测试用例文件 V_Ladder_Reconciliation 工作表 |
| D023 | 2026-12-09 | 研究方法决定 | 控制分为三层：Basic（所有客户，包括 E1）、Growth（E2/E4）、Complex（E3 及以上）。不对所有中小企业套用 SOX | 简报要求 | RCM 的 Control Tier 字段：Basic 23 行，Growth 13 行，Complex 2 行 |
| D024 | 2026-12-09 | 研究方法决定 | 新增 5 个澳洲 AP 竞品，编号 CP072–CP076（ApprovalMax、Dext Prepare、Eftsure、Lightyear、Hubdoc），写入 Phase 1 的 commercial_products.csv，并标注 Research_Status = "Phase 2A addition"。Phase 1 报告里"71 个商业产品"的说法作为历史口径保留 | Task 8 需要 AP 专项竞品；编号不能重新分配 | Phase 1 矩阵重新生成后会多出这 5 个产品 |
| D025 | 2026-12-09 | 研究方法决定 | 竞品测试按 P0 优先：Xero → ApprovalMax → Eftsure（演示）。Hubdoc 并入 Xero 一起测试，Vic.ai 只作为基准 | 与首选集成对象和差异化风险的相关性最高 | MA020–MA026 |
| D026 | 2026-12-09 | 研究方法决定 | MVP 三个候选范围按用户故事归属定义（Lite 17 / Core 28 / Extended 39），MoSCoW 以 MVP-Core 为参照。研究倾向 MVP-Core 作为 Phase 2B 验证基线，但**不锁定**；最终范围由发起人在访谈和竞品实测后决定 | 简报禁止把候选 MVP 当作已确认范围；Core 是唯一能直接检验 H-A3 的范围 | AP_MVP_Proposal.md 第 6 节；MVP_Scope_Comparison.xlsx |
| D027 | 2026-12-09 | 研究方法决定 | Lite 和 Core 范围不对付款结果下任何结论（只核实账单和授权）；付款后验证（含 Insufficient Evidence 结果）只在 Extended 中 | 避免在没有银行证据时出现"已核实付款"的说法 | Post_Payment_Verification_Proposal.md 第 6 节 |
| D028 | 2026-12-09 | 研究方法决定 | ROI 模型不计入欺诈或损失避免价值，只在 Excluded_Value 表单独列出期望值公式（输入全部为 Unknown）；订阅费和单价都是占位值，不是定价决定；风险编号用 CRK-（CR- 已用于可配置规则） | 简报要求不把理论上可避免的欺诈损失计入 ROI；禁止编造价格 | Customer_ROI_Model.xlsx；Preliminary_Unit_Economics.xlsx；Commercial_Risk_Register.xlsx |
| D029 | 2026-12-11 | 发起人决策 | Phase 2A 研究准备通过验收，进入 Phase 2B 客户验证。AP Agent 继续作为首选产品，MVP 保持开放 | Bonnie 12-11 审阅意见 | Phase 2B 以访谈、竞品实测、法律意见为先，仍不写产品代码 |
| D030 | 2026-12-11 | 发起人决策 | 首选 AP 的主要依据是选择矩阵：五组权重下 AP 都排第一，去掉"控制与独立验证"一项后仍然第一。"34 步中只有 1 步必须用 AI"用于技术路线，不用来衡量客户价值。付费意愿是唯一的 Unknown，也是唯一能让排名翻转的项：只有当 AP 付费意愿得 1 分、银行对账得 5 分时，总分变为 3.34 对 3.36。第一轮访谈优先解决这个未知数 | First_Product_Selection_Matrix.xlsx Scores 表（Range low/high）；核对见下方注 | 访谈加入 AP 与银行对账付费意愿的对比追问（IQ-J5） |
| D031 | 2026-12-11 | 发起人决策 | MVP-Core 作为验证基线，但不锁定。H-A3 改为窄问题：在节省工时相同时，谁愿意为哪一项控制多付多少钱。第一轮用现有概念卡测试，不需要先实现 28 个故事 | 选了 Core 的受访者可能只是喜欢编码建议 | User_Interview_Guide_v2 Part J；新编码 WTP-CONTROL-SPECIFIC、PREF-CODING-ONLY |
| D032 | 2026-12-11 | 发起人决策 | 锁定 Core 的条件：在**同一类客户**中同时看到三件事：(1) 买家能指出现有工具留下的具体缺口；(2) 能说清为这项控制动用哪笔预算；(3) 愿意安排有价格、有日期的试点。如果事务所和成长型企业给出不同答案，先选购买理由更清楚的那一组 | Bonnie 12-11 | Business_Hypothesis_Validation.xlsx → Core_Lock_Criteria 表 |
| D033 | 2026-12-11 | 发起人决策 | 访谈礼品卡：每人 A$50，8–12 人共 A$400–600。招募时说明这是对时间的补偿；批评产品、拒绝试点都照常发放 | Bonnie 12-11 | 招募模板、Interview_Tracker 增加发放记录；MA012 |
| D034 | 2026-12-11 | 发起人决策 | P0 工作安排：(1) 访谈从最近一笔真实异常开始，事务所和成长型企业分组判断；(2) 竞品试用、演示和访谈共用一个案例（获批后供应商账户变更，付款后只有扣款流水）；(3) MA015 给律师一张具体的数据流图，请律师针对拟议推理路径出意见 | Bonnie 12-11 | User_Interview_Guide_v2.md；Shared_Test_Case_Bank_Change.md；MA015_Legal_Review_Brief.md |
| D035 | 2026-12-11 | 研究方法更正 | T4 自主权限分类补全：34 步 = 禁止 4 + 仅建议 11 + 授权内执行 18 + **不适用 1**。不适用的是 AP-E04"付款时的 Confirmation of Payee 检查"：它由银行在网银付款时执行，产品不参与，只记录结果 | 原 T4 记录只写了三类，合计 33 | Automation_Decision_Matrix.xlsx 中 AP-E04 本来就标为 Not Applicable；进度表备注和 Executive Summary 已更正 |
| D036 | 2026-12-11 | 研究方法决定 | Phase 2B 公开资料核查的结论标签统一为四档：可直接看到 / 可手工查证 / 有明确证据表明该路径不支持 / 公开证据不足。厂商说法、Xero 员工回复、用户亲述、第三方事务所说明分别标注来源类型；搜索摘要只作线索，未打开原文不计入证据 | Bonnie 12-11 第二、三轮核查要求 | Phase2B_Public_Evidence_Checks.md；S0320–S0351 |
| D037 | 2026-12-11 | 研究建议（待发起人确认） | 第一轮核查后建议继续研究，范围收窄到情形②"批准后到付款前的供应商收款账户变更"，情形①（批准后改金额）优先级下调；第三轮核查后保留的候选环节为"放款时 ABA 的每一行绑定到对应核实记录（来源、时间、核实人或方式、记录编号）并对应文件版本，文件替换后结果失效"。竞品未披露不等于市场空白 | 第一轮至第三轮公开资料（S0320–S0351）；付费意愿仍为 Unknown | 不改变 D029–D032；MVP 仍开放；需 Bonnie 确认是否采纳 |

注（D030 核对，2026-12-11）：Scores 表中付费意愿权重 0.12，是两者唯一的 Unknown 项。AP 已知项得分合计 3.22，银行对账 2.76。只有付费意愿分差达到 4 分（AP 1、银行对账 5）时银行对账才会反超（3.34 对 3.36）；分差 3 分或以下，AP 仍排第一。
