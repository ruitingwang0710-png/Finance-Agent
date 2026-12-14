# 概念原型交互流程（Phase 2A Task 9）

> 配合 `index.html`（11 个静态线框界面，截图在 `png/screen_01..11.png`）阅读。
> 这是概念原型，用来在访谈中说明产品"怎么用"，不是 Phase 3 的正式界面设计。所有供应商、金额、ABN、账号都是虚构的。
> 括号里是相关用户故事（US-）和验收测试（AT-）。没有用户测试过（Pending）。

## 界面清单

| # | 界面 | 主要角色 | 范围 |
|---|---|---|---|
| 1 | Finance Workbench（首页） | 所有角色 | Lite 起 |
| 2 | Invoice Inbox | AP Officer、Bookkeeper | Lite 起 |
| 3 | Invoice Review（确认 AI 结果） | AP Officer、Bookkeeper | Lite 起 |
| 4 | Approval Workspace | Approver、Finance Manager | Lite 起（重新审批、过期在 Core） |
| 5 | Exception Centre | AP Officer、Finance Manager | Lite 起 |
| 6 | Control Rules | Administrator（maker）、Business Owner（checker） | Lite 起（版本对比在 Core） |
| 7 | Payment Preparation（不执行付款） | Finance Manager、AP Officer | Extended |
| 8 | Verification Centre | Independent Reviewer、Finance Manager | Lite（V5）；Core（V6）；Extended（付款后） |
| 9 | Audit Evidence | Accountant、Auditor | Core 起 |
| 10 | Client Management（事务所） | Accountant、Administrator | Core（按实体分权）；Extended（多客户工作台） |
| 11 | Settings | Administrator | Core / Extended |

## 流程 1：完成一项业务任务（一张发票从收到到 Xero 草稿账单）

1. 供应商把发票发到客户的专用收件邮箱，或 AP Officer 在 **Inbox（2）** 上传（US-01）。系统保存原件和哈希，状态为"Received"。
2. Agent 识别字段，跑检查：ATO 税务发票要素（US-06）、ABN 核验（US-07）、重复检测（US-09）、编码建议（US-08，Core）。
3. 全部检查通过且置信度高的字段直接标绿；低置信度字段标黄，进入 **Invoice Review（3）**。
4. 用户确认后，账单进入审批路由（流程 3）。
5. 审批通过后，Agent 在 Xero 写入 DRAFT 账单并附上原件，只写一次（US-20，AT-029–031）。
6. 验证器用独立只读凭证从 Xero 读回，比对金额、供应商、日期（US-26，AT-033–035），结果显示在 **Verification Centre（8）**。
7. 状态在 **Workbench（1）** 汇总：待确认、待审批、冻结、验证失败。

Agent 在这条路径上**不能**做的事：审批、付款、修改供应商主数据、修改规则（US-14，AT-023–025）。

## 流程 2：确认 AI 结果

界面：**Invoice Review（3）**

1. 左边是原始发票，右边是识别结果。每个字段显示值、置信度和在原件上的位置（点击字段会高亮原件对应区域）。
2. 低于阈值的字段必须人工确认才能继续（US-05，AT-008）。
3. 用户修改字段时，系统记录修改前后的值、用户和时间。
4. 编码建议显示理由（例如"该供应商过去 12 张账单 10 张用 6-1200"），用户可以接受或改（US-08）。
5. 税务要素检查只显示"缺少哪些要素"，并注明"这不是税务意见，结论请由有资质的人员确认"（US-06）。
6. 点击"Submit for approval"。如果有冻结项（重复、ABN 无效、银行信息变更），按钮不可用，并提示去 Exception Centre。

## 流程 3：审批

界面：**Approval Workspace（4）**

1. 审批人只看到分配给自己、且在自己 DoA 限额内的账单（US-11，AT-016–018）。
2. 一屏里看到：原件、识别值、控制检查结果、规则版本、谁创建的（US-16）。
3. 审批人不能审批自己创建的账单（AT-026–027）。
4. 批准或拒绝都要留痕；拒绝必须填写理由。
5. 批准后如果金额或供应商被修改，系统用账单哈希发现变化，要求重新审批（US-17，AT-028，Core）。
6. 批准超过设定期限还没执行，自动失效（US-18，AT-055，Core）。

## 流程 4：处理异常

界面：**Exception Centre（5）**

1. 冻结项按类型列出：疑似重复、ABN 无效或已注销、供应商银行信息变更、识别失败、Xero 写入失败。
2. **银行信息变更**是最严格的一类（US-13，AT-019–022）：
   - 变更请求自动冻结；
   - 必须记录带外回拨（打已知电话，不打邮件里的电话）：谁打的、打给谁、时间、结果；
   - 必须由第二个人批准（不能是提出变更的人）；
   - Agent 无法解除冻结。
3. 其他冻结项由有权限的人解除或驳回，必须填理由（US-19，AT-056）。
4. Xero 写入失败显示重试和补偿记录，保证不会重复写入（US-22，AT-032，Core）。

## 流程 5：查看实际执行结果

界面：**Verification Centre（8）**

1. 每一行是一个 Agent 声称完成的动作，例如"在 Xero 创建了账单 INV-0042"。
2. 每行显示验证结果类别：Verified Compliant、Verified Non-compliant、Insufficient Evidence、Verification Failed、Pending Verification、Not Applicable（US-30，AT-041）。
3. 展开后看到：验证器独立读到的值、与 Agent 记录的差异、用的证据、规则版本、信任假设、证据缺口。
4. V6 授权验证（Core）：审批人当时是否有权、是否在限额内、是否自批、审批后是否被改、是否过期（US-27，AT-036–038）。
5. 付款后验证（Extended）：银行 feed 匹配结果；目的账户没有银行证据时显示 **Insufficient Evidence**，并说明"对账单只能证明钱已扣走和金额，不能证明付到了哪个账户"（US-28、US-29，AT-039–040、AT-049）。详见 `../Post_Payment_Verification_Proposal.md`。
6. 验证程序出错时显示 Verification Failed，不会默认为合规。

## 流程 6：查看证据

界面：**Audit Evidence（9）**（Core 起）

1. 按账单或付款批次查看证据包：原件、识别记录、修改记录、控制检查结果、审批记录、Xero 读回、验证结论、规则版本（US-31，AT-042–044）。
2. 导出证据包（含清单和哈希）。
3. 审计师或复核人可以校验证据包没有被篡改（US-32，AT-058）。界面明确写着："完整性校验通过只说明文件未被修改，不说明付款已经发生或授权有效。"
4. 重放验证（Extended，US-33）：用存档的证据和当时的规则版本重新跑一次，结论应当一致。
5. 不出现"已被审计师认可"之类的说法。

## 流程 7：切换客户实体（会计事务所）

界面：**Client Management（10）** + 顶部实体切换器

1. 事务所员工登录后，顶部下拉框只列出分配给自己的客户实体（US-37，AT-046，Core）。
2. 切换实体后，所有界面（收件箱、审批、异常、验证、证据）只显示该实体的数据，界面顶部一直显示当前实体名称，避免在错误的客户下操作。
3. 多客户工作台（Extended，US-34）：一张表看所有客户的待处理发票、待审批、冻结、控制失败、验证失败。
4. 每个客户实体有自己的 Xero 连接、审批矩阵和 Agent 工具权限；一个客户的规则不会影响另一个客户。
5. Administrator 默认看不到客户财务数据，除非被分配（权限矩阵）。

## 访谈中怎么用

在 `User_Interview_Guide.md` Part E 展示概念卡片之后，可以挑 2–3 个界面截图给受访者看，问："这个步骤你们现在怎么做？""这样对你有用吗？""哪里会让你不放心？"。不要演示成"产品已经做好了"。
