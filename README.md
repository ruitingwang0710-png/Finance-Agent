# Financial AI Agent

企业级财务 AI Agent 项目。当前阶段：**Phase 2 产品策略与客户验证**（Phase 2A 已完成，2026-12-09；Phase 2B 进行中）。Phase 1 市场调研已于 2026-12-09 完成。

**Phase 2**（本分支 `phase2`）位于 [`Phase2 产品策略/`](Phase2%20产品策略/10_Project_Management/Executive_Summary.md)：首选产品为澳洲 AP Agent（Xero 优先），MVP 未锁定，付费意愿仍为 Unknown。主要入口：
- 执行摘要：[`10_Project_Management/Executive_Summary.md`](Phase2%20产品策略/10_Project_Management/Executive_Summary.md)
- 决策记录 D010–D037、待解决问题 Q012–Q025：[`Decision_Log.md`](Phase2%20产品策略/10_Project_Management/Decision_Log.md)、[`Outstanding_Questions.md`](Phase2%20产品策略/10_Project_Management/Outstanding_Questions.md)
- Phase 2B 公开资料核查（第一至三轮）：[`07_Competitor_Testing/Phase2B_Public_Evidence_Checks.md`](Phase2%20产品策略/07_Competitor_Testing/Phase2B_Public_Evidence_Checks.md)
- 搜索与核查记录：研究日志 L0028–L0041（[`Research_Log.csv`](Phase1%20市场调研/00_Research_Protocol/Research_Log.csv)），来源登记 S0286–S0351（[`Source_Register.xlsx`](Phase1%20市场调研/10_Evidence/Source_Register.xlsx)）。Phase 2 与 Phase 1 共用同一套编号和 `source_data`，不重新分配已有编号。
- 文档中的路径 `01_Market_Research/` 对应本仓库的 `Phase1 市场调研/`，`02_Product_Strategy/` 对应 `Phase2 产品策略/`。

Phase 1 完整交付物见 [`Phase1 市场调研/`](Phase1%20市场调研/README.md)。

**Phase 1.11 研究复核与补充**（2026-12-09）已完成，位于 [`Phase1 市场调研/12_Research_Refinement/`](Phase1%20市场调研/12_Research_Refinement/Executive_Summary_v2.md)：质量复核、商业对开源逐项对比、开源复用地图、完整能力地图、澳洲/中国/美国市场、6 类客户、定位 A–E 对比。结论：没有一个定位明显胜出，待项目发起人决定定位后进入 Phase 2。下方 Phase 1 执行摘要保留原文。

第三方开源仓库未包含在本仓库中，只在 [Repositories/README.md](Phase1%20市场调研/04_Open_Source_Projects/Repositories/README.md) 中以 URL 和 commit 引用。

---

## Phase 1 执行摘要：企业财务 AI Agent 市场研究

2026-12-09 · Phase 1（市场研究与竞品情报）已完成。按简报要求，到此停止，不进入产品开发。

## 一句话结论

财务 AI Agent 的“执行”层（结账、对账、应付）在 2026 年已经很拥挤。真正缺的是**让人敢把执行交给 Agent 的那一层**：执行前，用同一套财务规则约束人和 Agent；执行后，独立验证操作真实发生、在授权范围内，并生成审计师可复核的证据。这个方向（OP03 + OP05）评分最高，也最贴合创始人背景。但**付费意愿尚无证据**，必须先做真实访谈。

## 研究范围

| 项目 | 数量 |
|---|---|
| 商业产品 | 71 个（重点 22 个，均为公开资料研究；上手体验受注册和演示限制，记录在 MA001–MA012） |
| 开源项目 | 89 个，其中 21 个读过代码；8 个在合成数据上实测，生成 32 条测试结果 |
| 功能分类 | 15 个一级领域、60 个二级、336 个三级功能 |
| 功能证据 | 215 条（E5 实测 33 条、E3 代码 20 条、E2 文档 32 条、E1 宣传 127 条） |
| 用户需求 | 22 条，均来自公开来源；**未做访谈** |
| 机会评分 | OP01–OP05，7 项加权，并做了 6 组权重的敏感性分析 |

## 关键发现

1. **在位厂商在 2026 年集中推出了 Agent。** BlackLine、Trintech、FloQast、Safebooks、Optro（原 AuditBoard，2026-03 更名）、MindBridge、NetSuite 都有发布。结账（OP01）和持续审计（OP04）的未满足程度低。
2. **“记录可信”已经有人做，“执行可信”还没有：**
   - Traceseal、Agent Receipts、Drata（Limited Availability）、Microsoft Agent 365 覆盖了记录和防篡改（V1–V3）。
   - 验证实际效果（V5）和验证授权（V6）没有任何产品给出证据。
   - 实测中，签名回执工具 obsigna 发现不了“声称成功但系统没发生”和“Agent 自批”；in-toto 加自写检查脚本可以发现，说明技术可行。
3. **控制必须落在执行点。** 策略引擎 OPA 在 7 个内控场景中全部给出预期结果，包括限额、职责分离、供应商银行账户变更、Agent 工具白名单、策略版本按生效日切换。而 LangGraph 的人工审批门可以在流程外被绕过。
4. **需求侧的信号：**
   - 财务负责人接受有边界的自主：77% 接受部分自主，14% 接受关键决策完全自主（Deloitte，n=1,434）。
   - 48% 的 CFO 已经负责“AI 可信度”。
   - 外部审计师对 AI 产出非常谨慎，审计所在推动 PCAOB 出台指引。
   - 付款欺诈高发，74% 的组织遭遇过商务邮件诈骗（AFP）。
5. **开源只提供原语，没有财务闭环：**
   - 可以放心复用：OPA、Cedar、in-toto、Rekor、Temporal、LangGraph、PyOD（Apache、MIT、BSD）。
   - 不宜作为内核：n8n（SUL）、ERPNext（GPL）、CISO Assistant（AGPL + 商业目录）。
   - 有 9 个项目是“源码可见但非开源”。

## 机会排名（基准权重）

| 排名 | 机会 | 得分 | 证据可信度 |
|---|---|---|---|
| 1 | OP03 可定制内控（人和 Agent 同一套规则） | 3.75 | Medium |
| 2 | OP05 Agent 执行独立验证（V5–V7） | 3.71（Unknown 取值不同时为 3.30–3.90） | Low |
| 3 | OP01 智能结账 | 3.05 | Medium |
| 4 | OP02 跨系统编排 | 2.94 | Low |
| 5 | OP04 持续内审 | 2.90 | Medium |

## 初步建议

- **定位：** 方案 A，“财务 Agent 的控制与验证层”。与现有结账和 ERP 的 Agent 互补，而不是竞争。如果 OP05 的付费意愿被证伪，退回方案 B（只做内控）。
- **Build/Adopt/Integrate 初步方向：**
  - 自己构建：财务控制规则库、执行点、财务语义验证器（V5/V6）、证据包。
  - 采用或扩展开源：策略引擎、签名和外部锚定、持久执行。
  - 集成：ERP、结账工具、身份系统。

## 需要你决定或协助的事

1. **Q002 / Q003：** 是否覆盖中国大陆？目标企业规模是什么？（当前默认中大型企业，以美国和跨国企业为主。）
2. **MA012：** 按访谈提纲做 20–24 场真实访谈，优先验证付费意愿和审计师接受度。
3. **MA001–MA011：** 重点商业产品的演示或试用，需要以企业身份申请。
4. **MA013 / MA014：** LLM API Key，以及可以访问 Hugging Face 的测试环境。两者都只用合成数据。

## 主要局限

- 商业产品没有上手体验，证据以厂商宣传（E1）为主，和开源实测（E5）的证据强度不对称。
- 没有用户访谈，付费意愿全部是 Unknown 或间接证据。
- 部分调查由厂商赞助，其中一份的赞助方是竞品。
- GitHub stars 等社区指标没有采集（Q001）。
