# OS023 Docling

**仓库：** https://github.com/docling-project/docling · **分类：** Component Candidate · **研究状态：** Desk Research Done · **核实日期：** 2026-12-09

> 结论为 Phase 1 初步判断；最终 Build/Adopt/Integrate 决定见 Phase 1.10。代码只做了阅读与本地运行，未复制进任何产品代码。

## 基本信息

| 项 | 值 |
|---|---|
| 定位 | 文档解析（PDF→结构化） |
| 语言 | Python 100% |
| HEAD commit | `e9e63c0099a3` (2026-12-09) |
| 近 12 个月提交 / 作者邮箱数 | 1310 / 365 |
| 代码规模（检查） | ~256 kLOC，1411 个测试文件，3 个许可证文件 |
| Stars | Not collected (Q001) |

## 许可证

- 核心许可证：MIT（Permissive），SaaS 嵌入风险：**Low**
- 企业版/商业目录：No · 许可说明：MIT code; model weights have own licences — check per model
- 组件检查：Code MIT; layout/table models are separate HF artefacts with their own licences — not downloadable here (MA014), so model licences NOT verified
- 主要义务：Keep copyright/licence notices

## 研究判断

**优势：** MIT 代码，支持版面、表格、多格式；活跃

**不足/风险：** 依赖 Hugging Face 下载的模型；本环境无法下载，TC001–TC004 记为 Blocked；模型许可证未核实

**对本项目的意义：** 发票/单据解析的候选组件，需在可访问 HF 的环境复测（MA014）

## 实测结果（合成数据）

| Run | Test | 状态 | 实际结果 | 证据 |
|---|---|---|---|---|
| TR0019 | TC001 | Blocked | Converter could not start: layout model download from Hugging Face refused by sandbox proxy (403) for all 8 PDFs | `06_Product_Testing/Execution_Logs/OS023_Docling/docling_run.log` |
| TR0020 | TC002 | Blocked | Converter could not start: layout model download from Hugging Face refused by sandbox proxy (403) for all 8 PDFs | `06_Product_Testing/Execution_Logs/OS023_Docling/docling_run.log` |
| TR0021 | TC003 | Blocked | Converter could not start: layout model download from Hugging Face refused by sandbox proxy (403) for all 8 PDFs | `06_Product_Testing/Execution_Logs/OS023_Docling/docling_run.log` |
| TR0022 | TC004 | Blocked | Converter could not start: layout model download from Hugging Face refused by sandbox proxy (403) for all 8 PDFs | `06_Product_Testing/Execution_Logs/OS023_Docling/docling_run.log` |

## 功能证据（1 条）

| Evidence | Feature | Availability | Evidence lvl | 观察 |
|---|---|---|---|---|
| EV00215 | F01.01.001 Native PDF ingestion | Native | E3 | Code inspected; not executed |

_研究备注：Archived=No inferred from recent commits | Code inspection 2026-12-09: ~256 kLOC, 1411 test files, 3 licence files | TC001-TC004 Blocked: HF model download refused by sandbox proxy (MA014)_
