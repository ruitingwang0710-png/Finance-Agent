# OS075 in-toto

**仓库：** https://github.com/in-toto/in-toto · **分类：** Reference Implementation · **研究状态：** Hands-on Done · **核实日期：** 2026-12-09

> 结论为 Phase 1 初步判断；最终 Build/Adopt/Integrate 决定见 Phase 1.10。代码只做了阅读与本地运行，未复制进任何产品代码。

## 基本信息

| 项 | 值 |
|---|---|
| 定位 | 供应链步骤验证框架 |
| 语言 | Python 100% |
| HEAD commit | `e352b43ad7cb` (2026-08-27) |
| 近 12 个月提交 / 作者邮箱数 | 43 / 7 |
| 代码规模（检查） | ~15 kLOC，90 个测试文件，1 个许可证文件 |
| Stars | Not collected (Q001) |

## 许可证

- 核心许可证：Apache-2.0（Permissive），SaaS 嵌入风险：**Low**
- 企业版/商业目录：No · 许可说明：Apache-2.0
- 组件检查：in-toto Apache-2.0; securesystemslib Apache/MIT; test layout/keys generated locally (private keys excluded from archive)
- 主要义务：Keep copyright/licence notices

## 研究判断

**优势：** Apache-2.0，CNCF；TC019–TC022 全部检出（缺步骤、篡改、无实际效果、Agent 自批）

**不足/风险：** 布局、密钥和检查脚本需自行设计；密钥管理重；没有财务/Agent 语义

**对本项目的意义：** 证明 V4–V6 级验证在技术上可行；产品价值在于把它变成财务语义的验证层

## 实测结果（合成数据）

| Run | Test | 状态 | 实际结果 | 证据 |
|---|---|---|---|---|
| TR0008 | TC019 | Pass | Missing approval -> verification FAIL (LinkNotFoundError) | `06_Product_Testing/Execution_Logs/OS075_in-toto/tc019_022_run.log` |
| TR0009 | TC020 | Pass | Data tampered after approval -> FAIL (artifact rule mismatch) | `06_Product_Testing/Execution_Logs/OS075_in-toto/tc019_022_run.log` |
| TR0010 | TC021 | Pass | No ERP effect -> FAIL via inspection check_erp.py | `06_Product_Testing/Execution_Logs/OS075_in-toto/tc019_022_run.log` |
| TR0011 | TC022 | Pass | Approval signed by agent key -> FAIL (no valid approve link from authorised key) | `06_Product_Testing/Execution_Logs/OS075_in-toto/tc019_022_run.log` |

## 功能证据（9 条）

| Evidence | Feature | Availability | Evidence lvl | 观察 |
|---|---|---|---|---|
| EV00150 | F12.04.008 Missing record detection | Configurable | E5 | Missing approval step -> FAIL |
| EV00151 | F12.03.004 Tamper-evident log | Configurable | E5 | Post-approval tamper -> FAIL |
| EV00152 | F12.04.001 Log integrity verification | Configurable | E5 | Signed link metadata verified |
| EV00153 | F12.04.011 Forged execution record detection | Configurable | E5 | Forged/modified artefact detected |
| EV00154 | F12.04.003 Actual-effect verification (record vs real system state) | Custom Development | E5 | No ERP effect detected via custom inspection |
| EV00155 | F09.04.007 Cross-system execution state verification | Custom Development | E5 | Inspection compared record with ERP state |
| EV00156 | F12.04.004 Authorization validity verification | Configurable | E5 | Approval by agent key rejected (functionary keys) |
| EV00157 | F12.04.006 Independent verifier component | Configurable | E5 | Verification run separately from executor |
| EV00158 | F12.04.007 Verifier/executor privilege separation | Configurable | E5 | Verifier holds only public keys |

_研究备注：Archived=No inferred from recent commits | Code inspection 2026-12-09: ~15 kLOC, 90 test files, 1 licence files_
