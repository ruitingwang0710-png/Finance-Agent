# 功能对标小结（Phase 1.7）

版本 v0.1 · 2026-12-09 · 数据来源：`Feature_Evidence_Database.xlsx`（215 条证据）和 `Competitor_Feature_Matrix.xlsx`（由证据库自动生成）

## 1. 怎么读矩阵

- **Detailed** 表覆盖 336 个 L3 功能 × 43 个产品（22 个商业产品、21 个开源项目）。每格显示该产品在这个功能上找到的最好一级 Availability；没有证据就显示 “Unknown”。
- **Detailed_EvidenceLevel** 表必须和 Detailed 一起看。商业产品的 “Native” 几乎都是 E1（厂商营销口径），不等于功能已经核实。开源项目的结论多为 E3（读过代码）或 E5（可重复测试）。
- **Executive_L1 / L2** 表统计每个领域里有 Native、Configurable 或 Integration 证据的 L3 功能数。**数字低多半意味着“没研究到”，不是“没有这个功能”。** 每个产品研究了多少，见 Evidence_Coverage 表。
- 研究集中在重点领域 F08–F12。F01–F07（OCR、总账、应付、对账、报表）证据很少，因为这些是成熟的红海功能，本阶段只做了广度覆盖。

## 2. 证据结构

| 证据等级 | 行数 | 来源 |
|---|---|---|
| E0–E1 | 129 | 商业产品官网、新闻稿、媒体 |
| E2 | 32 | 官方文档、Microsoft Learn、厂商白皮书 |
| E3 | 20 | 开源代码阅读（commit 已固定） |
| E4–E5 | 34 | 本项目在合成数据上的实测 |

所有商业产品都没能上手体验：试用需要注册、演示或付费，已记入 Manual_Action_Required。因此**商业产品和开源项目之间的比较，证据强度并不对称**。

## 3. 重点领域发现

**F08 智能结账。** BlackLine、Trintech、FloQast、Safebooks、Numeric、Hyphenate 都宣称由 Agent 准备对账、计提和工作底稿。2026 年下半年各家集中发布了 Agent 产品：
- Trintech 三个 Agent，2026-09
- Optro 自主测试，2026-10
- Safebooks 套件，2026-11

这些发布都强调“同一套审批和审计轨迹”。OP01 的竞争已经很拥挤。

**F09 跨系统编排。** 商业侧主要是 UiPath Maestro，以及各结账厂商的数据接入 Agent。开源侧 Temporal 实测可行（重试、补偿、幂等，E5），但财务语义要自己写。

**F10 可定制内控。** 商业侧已经有“自然语言转规则”（Digits、Drata）和 Agent 行为的事前拦截（Drata Mission Control，Limited Availability；BlackLine 宣称有确定性规则层）。开源侧 OPA 的 7 个测试全部符合预期，但都属于 Custom Development，没有现成的财务规则库。

**F11 持续审计。** MindBridge 对全量交易做风险评分，并提供抽样工具（E2）。它自己承认“无法只识别出舞弊分录”，需要审计师判断，这印证了“异常检测 ≠ 完整审计”（F11.04.006）。Optro 已推出跨控制类型的自主测试。PyOD 实测只能覆盖统计异常这一层。

**F12 Agent 执行记录与独立验证：**
- **V1–V3 已经被覆盖。** 记录、查看和防篡改是普遍宣称的能力：Microsoft Agent 365 + Purview、Drata Chain of Custody、BlackLine、Optro、Traceseal、Agent Receipts；开源侧有 obsigna、Rekor、in-toto。Odoo 社区版甚至对已过账分录做了哈希链（E3），这是财务原生完整性保护的先例。
- **V5 验证实际效果、V6 验证授权是否合规，几乎没有现成产品。** 在所有证据里，V5/V6 只在 in-toto 加自写检查脚本时实测通过。obsigna 实测明确不支持这两级。商业产品没有一家给出 V5/V6 的文档级证据：Traceseal 和 Microsoft 在 F12.04.003 上分别是 Partial 和 Unknown。
- **V7 独立第三方可验证** 只看到外部锚定的组件（Rekor 透明日志），没有看到面向财务审计师的产品化方案。

## 4. 对后续阶段的意义

1. 在 1.9 的机会评分里，OP01 结账和 OP04 持续审计的“未满足程度”应偏低：在位者多，且 2026 年都已推出 Agent 产品。
2. OP03 的差异化不在策略引擎，引擎有现成的开源选择。可能的差异化在两处：财务控制规则库，以及把规则同时用于人和 Agent 的执行点。
3. OP05 的空白集中在 V5/V6，以及与审计师工作方式的对接（V7）。这是目前证据最一致的方向，但用户需求和付费意愿还没有验证（1.8 和真实访谈）。

## 5. 局限

- 证据覆盖面窄：每个商业产品只有 3–11 条证据，大多为 E1。
- Detailed 表取“最好一级”，可能掩盖不同来源之间的矛盾。需要时请回到 Evidence 表按 Product_ID + Feature_ID 筛选。
- Docling、LLM 相关测试受阻（MA013、MA014），文档 AI 和 Agent 推理能力缺少实测。
