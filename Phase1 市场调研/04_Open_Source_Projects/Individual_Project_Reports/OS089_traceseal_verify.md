# OS089 traceseal-verify

**仓库：** https://github.com/traceseal/traceseal-verify · **分类：** Reference Implementation · **研究状态：** Hands-on Done · **核实日期：** 2026-12-09

> 结论为 Phase 1 初步判断；最终 Build/Adopt/Integrate 决定见 Phase 1.10。代码只做了阅读与本地运行，未复制进任何产品代码。

## 基本信息

| 项 | 值 |
|---|---|
| 定位 | Traceseal 开源验证器 |
| 语言 | Python 100% |
| HEAD commit | `7819b466bacf` (2026-11-01) |
| 近 12 个月提交 / 作者邮箱数 | 18 / 4 emails (1 human + 2 bot/AI identities) |
| 代码规模（检查） | ~1 kLOC，14 个测试文件，1 个许可证文件 |
| Stars | Not collected (Q001) |

## 许可证

- 核心许可证：Apache-2.0（Permissive），SaaS 嵌入风险：**Low**
- 企业版/商业目录：No · 许可说明：Apache-2.0 verifier only; sealing service is commercial
- 组件检查：Apache-2.0 verifier only; hosted sealing service is a commercial product
- 主要义务：Keep copyright/licence notices

## 研究判断

**优势：** Apache-2.0，独立离线验证；厂商测试 39/39 通过

**不足/风险：** 仅验证器开源，封存服务为商业；格式绑定 Traceseal；约 1 kLOC

**对本项目的意义：** OP05 已有商业玩家的证据；独立验证器模式值得参考

## 实测结果（合成数据）

| Run | Test | 状态 | 实际结果 | 证据 |
|---|---|---|---|---|
| TR0016 | TC020 | Partial | Vendor test suite 39/39 passed (incl. red-team tests); not run on our synthetic logs | `06_Product_Testing/Execution_Logs/OS089_traceseal-verify/vendor_tests_run.log` |

## 功能证据（1 条）

| Evidence | Feature | Availability | Evidence lvl | 观察 |
|---|---|---|---|---|
| EV00164 | F12.04.001 Log integrity verification | Native | E4 | Vendor suite 39/39 passed; not run on our logs |

_研究备注：~1 kLOC Python; vendor tests 39/39 passed. Commercial counterpart in commercial DB. | Code inspection 2026-12-09: ~1 kLOC, 14 test files, 1 licence files_
