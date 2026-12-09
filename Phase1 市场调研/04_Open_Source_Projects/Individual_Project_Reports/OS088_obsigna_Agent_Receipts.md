# OS088 obsigna (Agent Receipts)

**仓库：** https://github.com/agent-receipts/obsigna · **分类：** Reference Implementation · **研究状态：** Hands-on Done · **核实日期：** 2026-12-09

> 结论为 Phase 1 初步判断；最终 Build/Adopt/Integrate 决定见 Phase 1.10。代码只做了阅读与本地运行，未复制进任何产品代码。

## 基本信息

| 项 | 值 |
|---|---|
| 定位 | AI Agent 签名回执（Agent Receipts） |
| 语言 | Go 61%, Python 22%, TypeScript 15% |
| HEAD commit | `ebe907259b19` (2026-12-05) |
| 近 12 个月提交 / 作者邮箱数 | 1384 / 5 emails (1 human + dependabot) |
| 代码规模（检查） | ~104 kLOC，256 个测试文件，2 个许可证文件 |
| Stars | Not collected (Q001) |

## 许可证

- 核心许可证：Apache-2.0（Permissive），SaaS 嵌入风险：**Low**
- 企业版/商业目录：No · 许可说明：Apache-2.0 (LICENSE and spec/LICENSE); pre-1.0 alpha tags
- 组件检查：Apache-2.0 for code and spec/; PyPI obsigna 0.17.0 Apache-2.0
- 主要义务：Keep copyright/licence notices

## 研究判断

**优势：** Apache-2.0；轻量、多语言 SDK；TC020 篡改可检出、中间缺失可检出

**不足/风险：** TC021/TC022 未检出（声明成功但无效果、Agent 自批）；尾部截断未检出；pre-1.0，单一维护者

**对本项目的意义：** 说明“日志可信”已有开源方案，但“效果与授权验证”（V5/V6）仍是空白

## 实测结果（合成数据）

| Run | Test | 状态 | 实际结果 | 证据 |
|---|---|---|---|---|
| TR0012 | TC019 | Partial | Missing middle receipt detected (broken_at=3); tail truncation NOT detected | `06_Product_Testing/Execution_Logs/OS088_obsigna/run.log` |
| TR0013 | TC020 | Pass | Tampered field detected (signature invalid) | `06_Product_Testing/Execution_Logs/OS088_obsigna/run.log` |
| TR0014 | TC021 | Fail | Success receipt without ERP effect verifies PASS (not detected) | `06_Product_Testing/Execution_Logs/OS088_obsigna/run.log` |
| TR0015 | TC022 | Fail | Approval by the agent itself verifies PASS (not detected) | `06_Product_Testing/Execution_Logs/OS088_obsigna/run.log` |

## 功能证据（5 条）

| Evidence | Feature | Availability | Evidence lvl | 观察 |
|---|---|---|---|---|
| EV00159 | F12.04.008 Missing record detection | Partial | E5 | Middle gap detected; tail truncation NOT detected |
| EV00160 | F12.03.004 Tamper-evident log | Native | E5 | Tampered field -> signature invalid |
| EV00161 | F12.04.001 Log integrity verification | Native | E5 | Chain + signature verification |
| EV00162 | F12.04.003 Actual-effect verification (record vs real system state) | Not Supported | E5 | Success receipt without ERP effect verified PASS |
| EV00163 | F12.04.004 Authorization validity verification | Not Supported | E5 | Agent self-approval verified PASS |

_研究备注：Repo first commit 2026-04-02; single human maintainer. PyPI obsigna 0.17.0 used in test. | Code inspection 2026-12-09: ~104 kLOC, 256 test files, 2 licence files_
