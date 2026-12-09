# Decision Log — Phase 1

记录研究方法和数据结构上的决定（不是产品决定）。产品层面的 Build/Adopt 建议见 `09_Product_Strategy/`。

| ID | 日期 | 决定 | 理由 | 影响 |
|---|---|---|---|---|
| D001 | 2026-12-09 | 结构化数据以 `10_Evidence/Supporting_Materials/source_data/*.csv` 为唯一事实来源，Excel 由 `build_scripts/build_all.py` 生成 | 满足“具备后续自动更新能力”“详细矩阵由证据数据库自动生成”；避免多文件手工同步产生不一致 | 直接修改 Excel 后需回写 CSV，否则下次生成会被覆盖 |
| D002 | 2026-12-09 | F12 采用 V1–V7 七级验证能力阶梯，F10 区分 Detective / Preventive | 简报要求严格区分日志、可观测性与独立验证；避免把“有哈希/签名”当成独立验证 | Evidence DB 中 F12 相关 L3 按阶梯逐项评估 |
| D003 | 2026-12-09 | 在简报枚举基础上为 Automation_Level、Implementation_Type 等增加 Unknown / Not Applicable 选项 | 简报要求“保留 Unknown，不用空白代替结论”；多数 desk research 无法确定自动化等级 | 下拉列表多出两个值 |
| D004 | 2026-12-09 | 竞品矩阵单元格取该产品该功能所有证据中“最好”的 Availability，并配套给出最高证据等级 | 一个格子只能显示一个值；同时展示证据等级，避免把 E1 宣传读成已核实能力 | 来源之间的矛盾要回到 Evidence 表查看 |
| D005 | 2026-12-09 | 机会评分对 Unknown 项不赋值：按已知项重新归一化权重，并另给出 Unknown 取 1 和取 5 时的区间 | 简报要求没有证据时用 Unknown，不能虚构分数；同时要让不确定性可见 | OP02、OP05 的付费意愿为 Unknown，排名以区间解读 |
| D006 | 2026-12-09 | 用户需求库不使用 Interview Verified；厂商赞助的调查在 Frequency 字段中标注 | 简报禁止模拟访谈；减少调查偏差带来的误读 | 访谈后再更新验证状态 |
| D007 | 2026-12-09 | Build/Adopt/Integrate 只给“候选方向”，以 OP03+OP05 假设为前提，不确定技术栈 | 简报禁止 Phase 1 确定最终技术栈 | Phase 2 需在访谈验证后复核 |
| D008 | 2026-12-09 | Phase 1.11 新增证据只追加到 feature_evidence.csv（EV00216 起），并在覆盖矩阵中区分 Phase 1 / Phase 1.11；Phase 1 的 md 报告不改 | 简报要求保留原始文件和结论；同时数据管道以 CSV 为唯一来源 | 重建后 Feature_Evidence_Database / 竞品矩阵包含新增 23 条；Phase 1 报告中的 215 指 Phase 1 结束时 |
| D009 | 2026-12-09 | 定位对比 v2 不把创始人背景作为评分标准；MVP 按 A–E 各给候选，不与长期范围混用 | 简报明确要求 | 能力地图的 MVP 列只是示例，不是决定 |
