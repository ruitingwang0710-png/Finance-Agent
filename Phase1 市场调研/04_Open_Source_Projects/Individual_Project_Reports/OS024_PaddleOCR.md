# OS024 PaddleOCR

**仓库：** https://github.com/PaddlePaddle/PaddleOCR · **分类：** Component Candidate · **研究状态：** Desk Research Done · **核实日期：** 2026-12-09

> 结论为 Phase 1 初步判断；最终 Build/Adopt/Integrate 决定见 Phase 1.10。代码只做了阅读与本地运行，未复制进任何产品代码。

## 基本信息

| 项 | 值 |
|---|---|
| 定位 | OCR 与文档理解 |
| 语言 | Python 80%, TypeScript 7%, C++ 6% |
| HEAD commit | `5cf92330404e` (2026-12-03) |
| 近 12 个月提交 / 作者邮箱数 | 145 / 39 |
| 代码规模（检查） | ~149 kLOC，129 个测试文件，4 个许可证文件 |
| Stars | Not collected (Q001) |

## 许可证

- 核心许可证：Apache-2.0（Permissive），SaaS 嵌入风险：**Low**
- 企业版/商业目录：No · 许可说明：Apache-2.0
- 组件检查：Code Apache-2.0; 4 licence files incl. third-party (Clipper, TensorRT_Pro) in deploy/; pretrained model licences not verified
- 主要义务：Keep copyright/licence notices

## 研究判断

**优势：** Apache-2.0，中文能力强，多种部署方式

**不足/风险：** Paddle 生态依赖重；预训练模型许可需逐个核查；本轮未实测

**对本项目的意义：** 中文票据场景的候选 OCR 组件

## 实测结果（合成数据）

本轮未实测（代码阅读与文档研究）。

## 功能证据（2 条）

| Evidence | Feature | Availability | Evidence lvl | 观察 |
|---|---|---|---|---|
| EV00211 | F01.01.002 Scanned PDF recognition | Native | E3 | Code inspected; not executed |
| EV00214 | F01.02.002 Chinese documents | Native | E3 | Code inspected; not executed |

_研究备注：Archived=No inferred from recent commits | Code inspection 2026-12-09: ~149 kLOC, 129 test files, 4 licence files_
