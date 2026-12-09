# 产品定位方案（Phase 1.10，初步）

版本 v0.1 · 2026-12-09 · 依据：`Opportunity_Register.xlsx`、`Market_Gap_Report.md`、`Commercial_vs_Open_Source.md`、`User_Research_Report.md`

> 以下是待验证的选项，不是决定。真实用户访谈（MA012）之前，任何方案都不应进入正式开发。

## 方案 A：财务 Agent 的“控制与验证层”（OP03 + OP05 组合）★ 初步推荐

**一句话：** 让财务团队和审计师可以放心让 AI Agent 执行财务操作。执行前，用同一套财务控制规则约束人和 Agent；执行后，独立证明操作真实发生、在授权范围内，并生成审计师可以复核的证据。

- **目标用户：** 已部署或准备部署财务 Agent 的中大型企业，包括 CFO、财务总监、SOX/内控负责人，以及他们的外部审计师。
- **不做：** 不做自己的结账、记账、OCR Agent。与 BlackLine、FloQast、Trintech、ERP 内置 Agent 等**互补**，验证它们的产出。
- **依据：**
  - OP03 和 OP05 在 6 组权重下都是前两名。
  - V5/V6 在市场上没有产品证据。
  - 工作流层的审批门可以被绕过（TC018）。
  - 审计师对 AI 产出很谨慎（UN011）。
  - Founder fit 最高。
- **风险：**
  - 付费意愿 Unknown。
  - 需求可能要等 Agent 大规模上线后才变得迫切（时机风险）。
  - Microsoft、Drata、ERP 厂商可能向下延伸。
- **最先验证：** 访谈 H3、H5、H6；与 4 名外部审计师走查一份纸面证据包。

## 方案 B：面向财务的可定制内控平台（只做 OP03）

**一句话：** 用业务语言配置的财务控制规则库，并在付款、主数据、分录等操作执行前强制生效。规则对人和 Agent 同样适用。

- **依据：** 加权分最高（3.75），可行性已验证（OPA 7/7），开源复用度最高，证据可信度 Medium。
- **风险：**
  - 与 GRC（Optro）、费控与付款（Ramp、Tipalti、AppZen）、Drata 的边界模糊。
  - 很多控制本身已在 ERP 里配置，替换动力可能不足。
- **和方案 A 的关系：** 这是方案 A 的第一阶段。如果 OP05 的付费意愿被证伪，就退回到这里。

## 方案 C：Agent 执行独立验证（只做 OP05，横向）

**一句话：** 面向所有企业 Agent 的独立验证服务，不限于财务。

- **依据：** 未满足程度最高（4），差异化最高（4）。
- **风险：** 横向市场已有 Traceseal、Agent Receipts、Drata、Microsoft。离开财务语义就失去了 V5/V6 的优势，也用不上创始人的审计背景。
- **判断：** 不推荐。财务语义正是差异点所在。

## 方案 D：中型企业的 AI 结账产品（OP01）

- **依据：** 需求强、付费意愿明确。
- **风险：** 至少 8 家在位厂商在 2026 年发布了结账 Agent（未满足程度 2，差异化 2），而且需要很深的 ERP 集成。
- **判断：** 不推荐作为切入点。

## 对比

| 维度 | A 控制与验证层 | B 只做内控 | C 横向验证 | D AI 结账 |
|---|---|---|---|---|
| 机会得分（基准） | OP03 3.75 + OP05 3.71 | 3.75 | 3.71 | 3.05 |
| 主要竞争 | Drata、Microsoft、Traceseal（部分重叠） | GRC、费控、ERP 内置 | Traceseal、Agent Receipts、Drata、Microsoft | BlackLine、FloQast、Trintech 等 |
| 开源复用 | OPA/Cedar、in-toto、Rekor、Temporal | OPA/Cedar | in-toto、Rekor | 少 |
| 创始人匹配 | 高 | 高 | 中 | 中 |
| 最大不确定性 | 付费意愿、时机 | 替换动力 | 差异化 | 竞争 |
| 证据可信度 | Low–Medium | Medium | Low | Medium |

## 推荐的验证顺序

1. 访谈 12 人（第一轮），重点验证 H3、H5、H6。
2. 若 H5/H6 成立，按方案 A 推进；否则按方案 B 推进。
3. 若两者都不成立，回到 Opportunity_Register 重新评分。
