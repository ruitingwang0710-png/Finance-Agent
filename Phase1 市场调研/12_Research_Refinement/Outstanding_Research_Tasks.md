# Phase 1.11 待补研究清单（Outstanding Research Tasks）

2026-12-09。按"对定位决策的影响"排序。标注"需人工"的任务按简报不能由研究者自行完成（注册、付款、访谈、法律意见），已同步到 Manual_Action_Required（MA 编号）。

## P0：不做就无法可靠地选定位

| # | 任务 | 回答什么问题 | 影响的选项 | 方法 | 需人工 |
|---|---|---|---|---|---|
| R01 | 真实访谈 20–24 人（中型企业财务、大型企业 SOX/内审、会计事务所、审计师、Agent 开发者） | 付费意愿（OP05）、谁是买家、痛点排序 | 全部，尤其 C、B、E | 07_User_Research/User_Interview_Guide.md（H1–H6） | 是（MA012） |
| R02 | 主要商业产品的演示或试用（BlackLine、FloQast、Numeric、Digits、Drata Agent Governance、Traceseal、Microsoft Agent 365） | 在位厂商是否已有 V5 实际效果验证、V6 授权验证；控制能否覆盖 Agent | C、B、D | 演示脚本按 TC013/TC017/TC018 | 是（MA001–MA011） |
| R03 | 决定是否研究中国大陆市场（Q002） | 是否需要做金蝶/用友/合思/每刻的产品级研究，以及数电票、备案、数据出境合规 | A、B、E 在中国的可行性 | 若是：按 Phase 1 方法补 CN 产品长名单和 L3 证据 | 是（Bonnie 决定） |
| R04 | 澳洲市场产品与客户研究 | Xero/MYOB 生态里的财务 Agent 供给、内控监管强度（无 SOX 404 的影响）、会计事务所渠道 | 全部 | 桌面研究 + 3–5 个澳洲访谈 | 访谈需人工 |

## P1：提高证据可比性

| # | 任务 | 目的 | 方法 | 需人工 |
|---|---|---|---|---|
| R05 | 对 F02/F04/F06/F07（覆盖率 6–17%）补商业 E2 文档证据 | 选项 A/B 的评估目前证据最弱 | 官方文档逐 L3 核对 | 否 |
| R06 | 开源侧"路径已定位"的 183 个 L3 中，挑 MVP 相关的约 40 个读代码（E3）或跑测试（E5） | 复用地图从"路径存在"升级为"行为已验证" | 合成数据测试，沿用 06_Product_Testing 流程 | 否 |
| R07 | Docling / PaddleOCR 实测（TC001–TC004） | 票据处理是否可用开源替代 | 需可访问 Hugging Face 的环境 | 是（MA014） |
| R08 | LLM 相关测试（TC014、TC024、TC025） | Agent 执行结账步骤、自然语言查询的准确率 | 需 LLM API Key，只用合成数据 | 是（MA013） |
| R09 | Blnk 对账、ERPNext 银行对账、Kill Bill 在合成数据上的测试 | 选项 E（对账）的开源基础是否可靠 | 新增测试用例 | 否 |
| R10 | 修正两条矛盾证据（CP044 F08.01.009；CP056 F11.03.002） | 数据一致性 | 再核来源，在 Research_Notes 记录冲突 | 否 |

## P2：决定定位后再做

| # | 任务 | 何时需要 |
|---|---|---|
| R11 | copyleft 复用的法律意见（ERPNext GPL-3.0、Odoo LGPL-3.0、CISO Assistant AGPL-3.0） | 若决定以 ERPNext/Odoo 为底座或嵌入其代码（MA015） |
| R12 | 中国合规路径：增值电信/云服务资质、生成式 AI 备案或登记、数据出境 | 若进入中国大陆（MA015） |
| R13 | SOC 2 / ISO 27001 / ISO 42001 的时间与成本 | 面向大型企业时 |
| R14 | 定价与包装研究（按 Agent、按交易、按实体） | 定位确定后 |
| R15 | Rossum 被 Coupa 收购后的独立产品路线 | 若选择集成第三方票据识别 |
| R16 | 提示注入、工具注入防护（F14.03，本轮未研究） | Agent 自主执行范围确定后 |

## 本轮已完成、无需重复

- 覆盖率与证据对账（Research_Coverage_Matrix.xlsx）
- 336 个 L3 的开源候选与代码路径核对（Open_Source_Reuse_Map.xlsx）
- 15 组商业对开源代表对比（Detailed_Commercial_vs_Open_Source.xlsx）
- 能力地图、市场、客户细分、定位 A–E 对比
