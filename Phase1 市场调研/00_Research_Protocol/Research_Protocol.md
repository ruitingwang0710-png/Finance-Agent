# Research Protocol — Financial AI Agent, Phase 1

版本：v1.0 · 建立日期：2026-12-09 · 维护者：Bonnie（项目发起人）

## 1. 目的与边界

本协议规定 Phase 1 市场调研的研究方法、数据结构、证据标准和质量控制规则。

- 本阶段只形成有证据支撑的产品决策基础。不写产品代码、不实现架构、不确定技术栈。
- 允许：网络/GitHub 检索、阅读官方文档与源码、隔离环境部署开源项目、使用合成数据测试、编写数据采集与整理脚本。
- 初始产品定位（月结、跨系统协作、自定义内控、持续审计、独立执行验证）只是待验证假设，不是结论。

## 2. 研究问题（对应最终验收标准）

| RQ | 问题 |
|---|---|
| RQ01 | 市场上有哪些财务 AI Agent 及相关财务自动化产品？ |
| RQ02 | 每个产品具体能做什么、不能做什么？ |
| RQ03 | 哪些能力经过实际测试，哪些只是厂商声明？ |
| RQ04 | 每个功能领域最优秀的商业方案是什么？ |
| RQ05 | 每个功能领域最值得采用的开源项目是什么？ |
| RQ06 | 商业与开源的实际能力差距是什么？ |
| RQ07 | 财务人员有哪些真实且未被充分满足的需求？ |
| RQ08 | 哪些功能应复用、集成或购买？ |
| RQ09 | 哪些功能值得自主研发？ |
| RQ10 | 哪些功能不值得投入？ |
| RQ11 | 最有机会进入哪个细分市场？ |
| RQ12 | 相对竞争者能提供什么差异化价值？ |
| RQ13 | 最适合首先开发的 MVP 方向？ |
| RQ14 | 哪些结论仍需真实访谈或技术验证？ |

## 3. 唯一 ID 规则

| 对象 | 格式 | 示例 | 说明 |
|---|---|---|---|
| 商业产品 | `CP###` | CP001 | 一经分配不复用、不重排 |
| 开源项目 | `OS###` | OS001 | 同上 |
| 功能 | `F##` / `F##.##` / `F##.##.###` | F01.01.001 | L1/L2/L3；新增只追加，不改旧号 |
| 来源 | `S####` | S0001 | 每个被引用的网页/文档/代码位置 |
| 测试用例 | `TC###` | TC001 | 统一测试场景 |
| 测试执行 | `TR####` | TR0001 | 某产品对某 TC 的一次执行 |
| 证据记录 | `EV#####` | EV00001 | Feature Evidence Database 的一行 |
| 用户需求 | `UN###` | UN001 | User Needs Database |
| 机会 | `OP##` | OP01 | Opportunity Register |
| 人工操作 | `MA###` | MA001 | Manual_Action_Required |
| 决策 | `D###` | D001 | Decision_Log |
| 开放问题 | `Q###` | Q001 | Open_Questions |

## 4. 标准化取值（下拉选项）

**Availability**：Native / Configurable / Integration / Custom Development / Partial / Not Supported / Unknown / Not Applicable
- 官网未提及 ≠ Not Supported。Not Supported 必须有明确的否定证据（文档明确说不支持、源码确认缺失、测试确认失败）。

**Automation_Level**：A0 完全人工 / A1 辅助信息 / A2 规则驱动 / A3 AI 辅助+人工决策 / A4 授权范围内自主执行 / A5 受控条件下多步骤自主执行并处理异常
- 自动化等级高不等于质量好。

**Evidence_Level**：E0 无证据 / E1 官网营销 / E2 正式文档或 API 文档 / E3 源码或可检查实现 / E4 实际部署或功能测试 / E5 可重复测试（保存输入、输出、执行记录）
- 证据等级描述的是对具体功能的验证程度，不是产品质量。

**Implementation_Type**：Rule-based / ML Model / LLM / LLM Agent / Workflow Engine / RPA / Manual Workflow / External Service / Hybrid / Unknown

**AI_Involvement**：None / Extraction / Classification / Recommendation / Generation / Autonomous Action / Unknown

**Maturity**：GA / Beta / Preview / Announced / Deprecated / Community / Unknown

**Product_Type**：Commercial / Open Source / Open Core

**OS Classification**：Direct Competitor / Partial Competitor / Component Candidate / Infrastructure / Reference Implementation / Not Relevant

**Test Status**：Pass / Partial / Fail / Blocked / Not Tested

**Need Validation_Status**：Interview Verified / Public Feedback / Industry Research / Researcher Inference / Unvalidated Hypothesis

**BAI Decision**：ADOPT / INTEGRATE / EXTEND / BUILD / BUY / DEFER / DROP

**Research Status**（产品/项目）：Longlisted / Shortlisted / Desk Research Done / Hands-on Done / Excluded

**Operational_Status**：Active / Acquired / Rebranded / Shut Down / Unknown

## 5. 证据规则

1. 优先官方原始来源（产品文档、API 文档、定价页、源码、发布说明、监管文件）。
2. 每个引用写入 `Source_Register.xlsx`（Source_ID、URL、标题、发布方、来源类型、发布日期、访问日期、可信度）。
3. 关键能力尽量交叉验证（至少两个独立来源，或一个 E2+ 来源）。
4. 营销声明与观察结果冲突时两者都保留，并在 Research_Notes 写明差异。
5. 区分：免费/付费功能、社区版/企业版、原生/集成、规则自动化/AI Agent 自主执行、日志/可观测性/独立验证。
6. 认证（SOC 2、ISO 27001 等）区分“厂商自述”与“可独立核实的证据”（如 trust center 报告、认证机构证书查询）。
7. 失败结果、反面证据和研究局限必须保留，不删除。
8. 所有关键判断能追溯到 Source_ID、Feature_ID 或 Test_ID。

## 6. F12 独立执行验证 — 七级能力阶梯

评估 F12 时必须单独判定以下七级，不能因为“有日志/哈希/签名/可观测性”就认定支持独立验证：

| 级别 | 能力 |
|---|---|
| V1 | 系统生成执行日志 |
| V2 | 系统可以查看执行日志 |
| V3 | 系统能够验证日志完整性（防篡改） |
| V4 | 系统能够验证日志来源真实性（谁写的） |
| V5 | 系统能够验证实际操作是否发生（日志 ↔ 外部系统状态对应） |
| V6 | 系统能够验证实际操作是否符合授权及控制要求 |
| V7 | 独立第三方在明确的信任假设下完成验证 |

F10 内控评估同样区分：Detective（事后记录违规）与 Preventive（操作前阻止违规）。

## 7. 研究方法

- **广度优先**：先长名单（商业 40–60，开源 ≥50），再按相关性筛选重点对象（商业约 15–20，开源 10–20）。
- **筛选标准**：与 15 个功能领域的覆盖度、与 5 个机会假设的相关性、市场地位、可获得证据程度、运营状态。
- **商业产品**：官网 → 文档 → API 文档 → 演示 → 定价 → 试用/Sandbox → 公开评价 → 可行时实际体验。需要注册/验证/付款/企业身份的步骤不绕过，写入 `Manual_Action_Required.xlsx`，该产品保持 Desk Research。
- **开源项目**：元数据通过 GitHub API 采集（记录采集时间）；Stars 不等于质量。部署前检查依赖、权限、网络请求；只用 Docker 或官方推荐的隔离方式；保存 commit hash、命令、日志。
- **许可证**：逐一检查核心代码、插件、模型、数据集、企业扩展的许可证；标注 Copyleft / 网络服务披露（AGPL、SSPL 等）/ 源码可见但非开源（BSL、ELv2、Fair-code 等）。
- **用户研究**：只使用公开反馈（Reddit、G2、Capterra、GitHub Issues 等），标注为 Public Feedback。不模拟访谈。真实访谈由发起人执行。
- **测试数据**：仅使用虚构企业和合成财务数据。禁止真实企业数据、个人隐私数据、生产凭据。

## 8. 交付物数据结构

各数据库的字段定义见 `Data_Schemas.md`（本目录）。所有核心 Excel：筛选、冻结标题行、唯一 ID、标准下拉、证据链接列、Unknown/Not Tested 不留空、统计用公式生成。

**单一事实来源**：结构化数据以 `10_Evidence/Supporting_Materials/source_data/*.csv` 为准，Excel 由 `build_scripts/` 中的脚本生成。Detailed Matrix 由 Evidence Database 通过公式/脚本生成，避免文件间不一致。更新流程：改 CSV → 运行 `python build_all.py` → 重新生成全部 Excel。

## 9. 子阶段检查清单

每完成一个子阶段：更新 Research_Progress.xlsx；保存结果；记录未解决问题（Open_Questions.md）；记录人工协助（Manual_Action_Required.xlsx）；更新 Research_Log.csv；在项目线程提交阶段结论；运行一致性检查脚本（ID 唯一、外键存在、取值合法）。

## 10. 研究局限（已知）

- 研究环境为云容器 + 网络搜索；无法访问需付费或企业身份的产品后台。
- 用户评价平台（G2、Capterra）可能有访问限制，部分内容通过搜索摘要获取，会标注。
- 商业产品能力变化快；每条证据记录 `Last_Verified` 日期。
- 市场规模数据仅引用第三方报告原文，不自行估算并呈现为事实。
