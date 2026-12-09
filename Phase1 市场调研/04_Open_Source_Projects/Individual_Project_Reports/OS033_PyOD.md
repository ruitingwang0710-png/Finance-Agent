# OS033 PyOD

**仓库：** https://github.com/yzhao062/pyod · **分类：** Component Candidate · **研究状态：** Hands-on Done · **核实日期：** 2026-12-09

> 结论为 Phase 1 初步判断；最终 Build/Adopt/Integrate 决定见 Phase 1.10。代码只做了阅读与本地运行，未复制进任何产品代码。

## 基本信息

| 项 | 值 |
|---|---|
| 定位 | 异常检测算法库 |
| 语言 | Python 100% |
| HEAD commit | `e9d86709c0a8` (2026-11-21) |
| 近 12 个月提交 / 作者邮箱数 | 272 / 32 |
| 代码规模（检查） | ~58 kLOC，105 个测试文件，1 个许可证文件 |
| Stars | Not collected (Q001) |

## 许可证

- 核心许可证：BSD-2-Clause（Permissive），SaaS 嵌入风险：**Low**
- 企业版/商业目录：No · 许可说明：BSD
- 组件检查：BSD-2-Clause; runtime deps numpy/scipy/scikit-learn (BSD); pandas used only in test
- 主要义务：Keep copyright/licence notices

## 研究判断

**优势：** BSD-2，算法多，接口统一；TC016 中 IForest/ECOD/COPOD 前 1% 召回 5/6

**不足/风险：** 纯统计：漏掉需要业务上下文的异常（近似重复供应商 JE-A06）；精度 0.25 意味着大量误报

**对本项目的意义：** 持续审计中“统计异常”一层可直接采用，但必须叠加规则与业务上下文

## 实测结果（合成数据）

| Run | Test | 状态 | 实际结果 | 证据 |
|---|---|---|---|---|
| TR0007 | TC016 | Partial | IForest/ECOD/COPOD each recall 5/6 in top 1% (precision 0.25); all miss JE-A06 near-duplicate vendor below threshold | `06_Product_Testing/Execution_Logs/OS033_PyOD/tc016_run.log` |

## 功能证据（1 条）

| Evidence | Feature | Availability | Evidence lvl | 观察 |
|---|---|---|---|---|
| EV00149 | F11.02.003 Unusual journal entry detection | Integration | E5 | IForest/ECOD/COPOD recall 5/6 in top 1% (precision 0.25); missed near-duplicate vendor JE-A06 |

_研究备注：Archived=No inferred from recent commits | Code inspection 2026-12-09: ~58 kLOC, 105 test files, 1 licence files_
