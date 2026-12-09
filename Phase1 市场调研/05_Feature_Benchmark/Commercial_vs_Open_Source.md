# 商业产品与开源项目对比（Phase 1.9）

版本 v0.1 · 2026-12-09 · 依据：`Competitor_Feature_Matrix.xlsx`、`Test_Results.xlsx`、`License_Assessment.xlsx`

> 证据强度不对称：商业产品以 E1/E2 为主（没有上手体验），开源项目以 E3/E5 为主。下表的“成熟度”指现有证据下的判断，不是最终结论。

## 1. 按领域对比

| 领域 | 商业产品现状 | 开源现状 | 对本项目的含义 |
|---|---|---|---|
| F01 单据识别 / OCR | 应付厂商普遍内置（Vic.ai、AppZen、Ramp、Tipalti） | Docling（MIT）、PaddleOCR（Apache-2.0）。Docling 实测受阻（MA014），模型许可证没有核实 | 集成或采用组件；不是差异点 |
| F02–F05 总账、应付、应收、对账 | ERP 和对账厂商成熟 | ERPNext（GPL）、Odoo（LGPL 社区版 + 企业版）、Blnk（Apache，支持一对多匹配）、Formance（MIT） | ERP 作为集成对象和测试靶场；对账引擎可以评估 Blnk |
| F08 智能结账 | 拥挤：8 家以上在 2026 年发布了 Agent | 没有开源结账产品；Temporal 可做底层编排 | 不正面竞争；只做“结账产出可验证” |
| F09 跨系统编排 | UiPath Maestro、各家数据接入 Agent | Temporal（MIT，TC015 通过）、LangGraph（MIT）；n8n 的许可证受限 | 用开源构建底层编排 |
| F10 可定制内控 | 自然语言转规则：Digits、Drata、AppZen；Agent 拦截：Drata（LA）、BlackLine（宣称） | OPA（7/7）、Cedar、OpenFGA，都没有财务规则库 | **引擎采用开源，财务规则库和执行点自己做** |
| F11 持续审计 | MindBridge、Optro、Safebooks、Diligent | PyOD（只能做统计层）、CISO Assistant（AGPL，偏 IT/安全合规） | 不是首要切入点；统计层可以用 PyOD |
| F12 Agent 记录与验证 | V1–V3：Traceseal、Agent Receipts、Drata、Microsoft；V5/V6：没有证据 | in-toto（能做到 V4–V6，需要自己设计）、obsigna（V1–V4）、Rekor（外部锚定）、Langfuse（只做观测，ee 部分为商业许可） | **核心差异点：在开源原语之上做财务语义的 V5/V6 和面向审计师的证据包** |
| F13 Agent 核心能力 | 各厂商自建 | LangGraph、Temporal | 采用开源；控制不能只放在编排层（TC018） |
| F14 安全与部署 | Microsoft、Drata 有企业级身份治理 | OpenFGA、Cedar | 集成企业身份；不自己造 |

## 2. 关键差异

1. **开源提供原语，商业提供闭环。** 每一层都有可用的开源原语：策略引擎、签名和溯源、透明日志、持久执行。但没有一个开源项目把它们和财务语义（科目、限额、职责分离、期间、策略版本）连起来。商业产品有闭环，但只服务自己的平台，而且对外只有营销层面的证据。
2. **独立性。** 商业产品的“审计轨迹”是厂商自己记录、自己展示，最多到 V2/V3。外部审计师要的是独立验证。开源的 in-toto 和 Rekor 在结构上支持“验证者与执行者分离”，这是 OP05 的技术基础。
3. **许可证（详见 License_Assessment）：**
   - 可以放心作为组件的：OPA、Cedar、OpenFGA、in-toto、Rekor、obsigna、traceseal-verify、Temporal、LangGraph、PyOD、Blnk、Docling（只指代码）。
   - 需要隔离或另行授权的：Langfuse ee/、CISO Assistant enterprise/（AGPL + 商业目录）。
   - 不宜作为产品内核的：n8n（Sustainable Use License）、ERPNext（GPL，涉及本地交付）。
   - 共有 9 个“源码可见但非 OSI 开源”的项目，已在数据库中标注为 Restricted。

## 3. 局限

- 商业产品没有上手体验，可能低估了它们的实际能力。例如 BlackLine 的确定性规则层只有博客描述。
- 开源实测都在合成数据上进行，测试用的策略、布局和检查脚本都是自己写的。“通过”表示“可以实现”，不代表产品成熟。
