# 01_Market_Research：Phase 1 市场研究与竞品情报

2026-12-09 · 状态：Phase 1 完成，按简报要求停止，未进入产品开发。

**先读：** [`09_Product_Strategy/Executive_Summary.md`](09_Product_Strategy/Executive_Summary.md)

| 目录 | 主要内容 |
|---|---|
| 00_Research_Protocol | 研究规程、研究日志（Research_Log.csv）、方法决定（Decision_Log.md） |
| 01_Market_Landscape | 市场地图：71 个商业产品、89 个开源项目（Market_Landscape.xlsx + 报告） |
| 02_Feature_Taxonomy | 功能分类 F01–F15，共 336 个 L3 功能，含定义与评估规则 |
| 03_Commercial_Competitors | 商业产品数据库 + 22 份重点产品报告 |
| 04_Open_Source_Projects | 开源数据库、许可证评估、21 份项目报告、仓库清单（commit 已固定） |
| 05_Feature_Benchmark | 功能证据库（215 条）、竞品功能矩阵（公式生成）、功能对标小结、商业与开源对比 |
| 06_Product_Testing | 测试用例 TC001–TC025、测试结果（32 条）、合成数据、执行日志 |
| 07_User_Research | 用户需求库（22 条，均来自公开来源）、访谈提纲与样本计划、研究报告 |
| 08_Market_Gap_Analysis | 机会登记表（加权评分 + 敏感性分析）、市场空白报告 |
| 09_Product_Strategy | Build/Adopt/Integrate 矩阵、定位方案、初步产品愿景、执行摘要 |
| 10_Evidence | 来源登记表（Source_Register.xlsx）；Supporting_Materials 中有 source_data（唯一事实来源 CSV）和 build_scripts |
| 11_Project_Management | 待人工处理事项（MA001–MA016）、研究进度、开放问题（Q001–Q011） |
| 12_Research_Refinement | Phase 1.11 研究复核与补充：质量复核、覆盖矩阵、商业对开源逐项对比、开源复用地图、完整能力地图、澳洲/中国/美国市场、6 类客户、定位 A–E v2、待补研究、执行摘要 v2（从 Executive_Summary_v2.md 开始读） |

## 如何更新

1. 修改 `10_Evidence/Supporting_Materials/source_data/*.csv`，或运行对应的 `gen_*.py` / `ev_*.py` 脚本。
2. 运行 `bash 10_Evidence/Supporting_Materials/build_scripts/rebuild.sh`，重新生成全部 Excel 并重算公式。
3. 直接改 Excel 的内容会在下次重新生成时被覆盖（D001）。

## 研究约束（已遵守）

- 未编写产品代码，未确定技术栈。
- 未虚构测试结果、访谈或市场数据；无法完成的步骤记为 Blocked 或 Unknown。
- 未注册、未付费、未绕过验证（见 Manual_Action_Required）。
- 只使用虚构的合成数据。
- 安装外部工具前做过安全检查（见 Repositories/README.md）。
