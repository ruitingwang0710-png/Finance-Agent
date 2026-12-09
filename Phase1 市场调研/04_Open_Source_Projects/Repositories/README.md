# Repositories manifest (Phase 1.6)

完整克隆不放在共享目录：许可证和体积原因，且不应默认源代码可复制。这里只记录可复现的克隆位置与 commit。
复现：`git clone <repo> && git checkout <commit>`。克隆方式：depth-1（代码检查）+ blobless shallow-since=2025-12-09（提交统计）。

| Project | Repo | Commit inspected | Tested | Notes |
|---|---|---|---|---|
| OS001 ERPNext | https://github.com/frappe/erpnext | `b3ad779cf7e6d5dce128e14d0689004fe5fbafde` | No (code inspection only) | GPL-3.0 |
| OS002 Odoo Community | https://github.com/odoo/odoo | `36ade4b2b4e7af8d47f3a285f39943404b6a339f` | No (code inspection only) | LGPL-3.0 |
| OS005 Frappe Framework | https://github.com/frappe/frappe | `c1f765ba5b161faced540ac1cd21a9e2373218f6` | No (code inspection only) | MIT |
| OS023 Docling | https://github.com/docling-project/docling | `e9e63c0099a39e750161d31b4c1052589c2cb3bb` | PyPI docling 2.157.0 (Blocked: models) | MIT |
| OS024 PaddleOCR | https://github.com/PaddlePaddle/PaddleOCR | `5cf92330404ea5860077b488557bdce2268e980e` | No (code inspection only) | Apache-2.0 |
| OS033 PyOD | https://github.com/yzhao062/pyod | `e9d86709c0a8fcc763a28dceacc27bf2d360734f` | PyPI pyod 3.6.9 | BSD-2-Clause |
| OS040 n8n | https://github.com/n8n-io/n8n | `37df4ab3df88d8f5efdfd0ff9b51d99e2e5a492b` | No (code inspection only) | Sustainable Use License |
| OS042 Temporal | https://github.com/temporalio/temporal | `06c567eeb09f4e7f59e1bf969b0628e0b2147e72` | CLI v1.10.4 (sha256 verified) + temporalio 1.38.0 | MIT |
| OS050 LangGraph | https://github.com/langchain-ai/langgraph | `bc56b63c56c1138c2e0c27620737eb2cc645306e` | PyPI langgraph 1.3.0 | MIT |
| OS058 Open Policy Agent | https://github.com/open-policy-agent/opa | `11b78e244ddd2283e2b7786993c9c3e987e35d36` | OPA binary v1.23.1 (release) | Apache-2.0 |
| OS059 OpenFGA | https://github.com/openfga/openfga | `63c3b72396f9183a34978095b6628fbf6528270f` | No (code inspection only) | Apache-2.0 |
| OS060 Cedar | https://github.com/cedar-policy/cedar | `86da988b6ba8f0ed1c4869fdb99a8b561cc700b2` | No (code inspection only) | Apache-2.0 |
| OS065 OpenTelemetry Collector | https://github.com/open-telemetry/opentelemetry-collector | `aa40ced452c602e2054450c714733f2bd5e37a73` | No (code inspection only) | Apache-2.0 |
| OS066 Langfuse | https://github.com/langfuse/langfuse | `87e38182e8ea8d833591f483d60c0624c9b19bb5` | No (code inspection only) | MIT (core) + ee |
| OS073 Rekor | https://github.com/sigstore/rekor | `74ade1158c7debdb838966981d7bfda830d77a1c` | No (code inspection only) | Apache-2.0 |
| OS075 in-toto | https://github.com/in-toto/in-toto | `e352b43ad7cb8915d84c36d791aa61346152a0a3` | PyPI in-toto 3.1.0 | Apache-2.0 |
| OS082 CISO Assistant | https://github.com/intuitem/ciso-assistant-community | `e29dd89765fe7d596e4edd4196c2472aee86eec7` | No (code inspection only) | AGPL-3.0 |
| OS085 Formance Ledger | https://github.com/formancehq/ledger | `6c70caa2f4373fe9426721de82d0154fcf2349ae` | No (code inspection only) | MIT |
| OS086 Blnk | https://github.com/blnkfinance/blnk | `238eaa3d85742280306897142e5437a9bcd78a36` | No (code inspection only) | Apache-2.0 |
| OS088 obsigna (Agent Receipts) | https://github.com/agent-receipts/obsigna | `ebe907259b19de0be688311a2e95cb77e1f23ae8` | PyPI obsigna 0.17.0 | Apache-2.0 |
| OS089 traceseal-verify | https://github.com/traceseal/traceseal-verify | `7819b466bacfdd66e2ed6b0e7b27bb34dbbaf9e3` | repo tests @ HEAD | Apache-2.0 |

## 安装前安全检查（摘要）

- 只从官方发布渠道安装：PyPI、GitHub Releases（Temporal CLI 校验了官方 checksums.txt 的 sha256）。
- 未运行任何仓库内的安装脚本（install.sh / curl|bash）；未执行 docker compose 拉起陌生多服务栈。
- Python 均在独立 venv 中以 `python -I` 运行；测试只用合成数据；无任何生产凭据。
- in-toto 测试生成的私钥未放入共享目录（归档时排除）。
- Docling 首次运行会尝试从 huggingface.co 下载模型，被沙箱代理拒绝，未尝试绕过。
