import csv, os
from build_all import P, csvrows
rows = csvrows("feature_taxonomy.csv")
NOTES = {
"F08": "**评估规则：** 每个产品必须在 F08.04.003 中归类为以下之一：(a) 任务管理（清单、责任人、状态）；(b) 规则自动化（预设规则执行匹配/分录）；(c) Agent（理解任务内容、调用数据与工具完成任务、给出推理和证据，并在失败时恢复）。只有 (c) 才能在 F08.02.009 获得 Native。",
"F09": "**评估规则：** 区分“有连接器”（Integration）和“能跨系统完成一个事务并验证结果”（F09.04.*）。幂等、补偿事务、执行状态回读是区分点。",
"F10": "**评估规则：** F10.05.002（事前拦截）与 F10.05.003（事后记录）必须分别评估。只在操作完成后报告违规的产品，F10.05.002 不能标 Native。F10.05.007 评估同样的控制是否适用于 AI Agent 身份。",
"F11": "**评估规则：** F11.04.006 区分“只做异常检测/风险评分”和“支持完整审计程序（抽样、测试、底稿、证据评价、发现、整改）”。异常检测不等于审计能力。",
"F12": "**评估规则（V1–V7 阶梯）：** V1 生成日志 → V2 可查看 → V3 完整性可验证 → V4 来源真实性可验证 → V5 能验证实际操作确实发生 → V6 能验证操作符合授权和控制 → V7 独立第三方在明确信任假设下可验证。支持日志、哈希、签名或可观测性，**不等于**支持独立执行验证。F12.04.014 记录证据所支持的最高等级，且每一级都必须有证据。",
"F14": "**评估规则：** 认证区分“厂商自述”（E1）与“可独立核实”（如 trust center 提供的报告、认证机构证书查询，E2+）。",
}
out = ["# Feature Definitions — Financial Agent Feature Taxonomy v1.0", "",
       "生成自 `source_data/feature_taxonomy.csv`（见 `Feature_Taxonomy.xlsx`）。15 个 L1、60 个 L2、336 个 L3。",
       "", "## 通用规则", "",
       "- **ID 冻结：** Feature ID 一经分配不再修改。新增功能追加到所属 L2 的末尾，并记录 Added_Version、Added_Reason 和 Added_Source。",
       "- **L3 必须可以独立验证：** 每个 L3 都应能通过文档、API、源码或测试得到明确结论。",
       "- **Availability / Automation / Evidence** 的取值见 `00_Research_Protocol/Research_Protocol.md` §4。",
       "- 带 “Added during taxonomy v1.0” 的条目是研究过程中补充的，补充原因记在 Added_Reason 中。", ""]
for r in rows:
    if r["Level"] == "L1":
        out += ["", f"## {r['Feature_ID']} {r['Feature_L1']}（{r['Name_ZH']}）" + ("  ★重点领域" if r["Priority_Domain"] == "Yes" else ""), ""]
        if r["Feature_ID"] in NOTES:
            out += [NOTES[r["Feature_ID"]], ""]
    elif r["Level"] == "L2":
        out += [f"### {r['Feature_ID']} {r['Feature_L2']}（{r['Name_ZH']}）", "", "| ID | Feature | 中文 | Definition | Tests |", "|---|---|---|---|---|"]
    else:
        flag = " ⊕" if r["Added_Reason"].startswith("Added") else ""
        out.append(f"| {r['Feature_ID']} | {r['Feature_L3']}{flag} | {r['Name_ZH']} | {r['Definition']} | {r['Related_Test_IDs']} |")
out += ["", "⊕ = 研究中补充的功能（原因见 Feature_Taxonomy.xlsx 的 Added_Reason 列）。"]
open(P("02_Feature_Taxonomy", "Feature_Definitions.md"), "w", encoding="utf-8").write("\n".join(out) + "\n")
print(len(out))
