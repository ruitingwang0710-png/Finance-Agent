# OS065 OpenTelemetry Collector

**仓库：** https://github.com/open-telemetry/opentelemetry-collector · **分类：** Infrastructure · **研究状态：** Desk Research Done · **核实日期：** 2026-12-09

> 结论为 Phase 1 初步判断；最终 Build/Adopt/Integrate 决定见 Phase 1.10。代码只做了阅读与本地运行，未复制进任何产品代码。

## 基本信息

| 项 | 值 |
|---|---|
| 定位 | 遥测采集管道 |
| 语言 | Go 100% |
| HEAD commit | `aa40ced452c6` (2026-12-09) |
| 近 12 个月提交 / 作者邮箱数 | 1172 / 191 |
| 代码规模（检查） | ~290 kLOC，913 个测试文件，3 个许可证文件 |
| Stars | Not collected (Q001) |

## 许可证

- 核心许可证：Apache-2.0（Permissive），SaaS 嵌入风险：**Low**
- 企业版/商业目录：No · 许可说明：Apache-2.0
- 组件检查：Core repository licence file only
- 主要义务：Keep copyright/licence notices

## 研究判断

**优势：** Apache-2.0，事实标准；GenAI 语义约定在演进

**不足/风险：** 只负责采集与转发，不提供完整性或验证

**对本项目的意义：** Agent 执行记录的采集层候选

## 实测结果（合成数据）

本轮未实测（代码阅读与文档研究）。

## 功能证据（0 条）

暂无功能级证据行（Phase 1.7 补充）。

_研究备注：Archived=No inferred from recent commits | Code inspection 2026-12-09: ~290 kLOC, 913 test files, 3 licence files_
