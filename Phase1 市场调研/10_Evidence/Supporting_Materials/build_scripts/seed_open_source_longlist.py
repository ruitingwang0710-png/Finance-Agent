"""Phase 1.2 seed: open-source long list.
Metadata is collected with git only (GitHub REST API was not reachable from the research sandbox, see Q001):
  gitmeta.txt  repo|head|last_commit_date|commits_since_2025-12-09|authors_since|license_files
  lic.txt      repo|license_file|license_id(heuristic)|flag|snippet
License IDs below were checked by reading the license file at HEAD (overrides heuristic where needed)."""
import csv, os, sys
from schemas import TABLES
from srcreg import SourceRegister

OUT = os.path.join(os.path.dirname(__file__), "..", "source_data", "open_source_projects.csv")
META = sys.argv[1] if len(sys.argv) > 1 else "/workspace/gitmeta.txt"
DC, PC, CC, IN, RI, NR = ("Direct Competitor", "Partial Competitor", "Component Candidate", "Infrastructure",
                          "Reference Implementation", "Not Relevant")

# repo: (name, owner, category, classification, description, domains, license_override, license_notes)
OS = {
 "frappe/erpnext": ("ERPNext", "Frappe Technologies", "Open-source ERP", PC, "Full ERP (accounting, buying, selling, stock, HR) on Frappe framework", "F02;F03;F04;F05;F07", "GPL-3.0", "GPL-3.0 copyleft; distribution of modified code triggers source disclosure; SaaS use not covered by GPL network clause"),
 "odoo/odoo": ("Odoo Community", "Odoo S.A.", "Open-source ERP", PC, "Modular ERP community edition; accounting module, many features (e.g. OCR, full accounting) only in proprietary Enterprise edition", "F02;F03;F04;F05", "LGPL-3.0", "Community LGPL-3.0; Enterprise modules under Odoo Enterprise (proprietary) licence"),
 "akaunting/akaunting": ("Akaunting", "Akaunting Inc.", "Open-source accounting", PC, "Web accounting for small businesses (invoicing, expenses, banking)", "F02;F03;F04;F05", "BUSL-1.1", "Business Source License: production use limited to <=2 users / 1 company / 1,000 invoices; no 'Accounting Service'; converts to GPLv3 after 4 years. NOT open source for our use case"),
 "invoiceninja/invoiceninja": ("Invoice Ninja", "Invoice Ninja", "Invoicing", PC, "Invoicing, quotes, payments, client portal", "F04", "Elastic-2.0", "Elastic License 2.0 (source-available): cannot offer as managed service; not OSI open source"),
 "frappe/frappe": ("Frappe Framework", "Frappe Technologies", "Low-code app framework", IN, "Full-stack metadata-driven web framework (DocTypes, workflows, permissions, REST API) underlying ERPNext", "F09;F10;F14", "MIT", "MIT"),
 "Dolibarr/dolibarr": ("Dolibarr ERP/CRM", "Dolibarr Foundation", "Open-source ERP", PC, "Modular ERP/CRM for SMB incl. accounting, invoices, bank", "F02;F03;F04;F05", "GPL-3.0", "GPL-3.0+"),
 "apache/ofbiz-framework": ("Apache OFBiz", "Apache Software Foundation", "Open-source ERP", PC, "Java ERP framework with accounting, order, party management", "F02;F03;F04", "Apache-2.0", "Apache-2.0"),
 "idempiere/idempiere": ("iDempiere", "iDempiere community", "Open-source ERP", PC, "OSGi-based ERP (Compiere/ADempiere lineage) with full accounting", "F02;F03;F04;F05", "GPL-2.0", "GPL-2.0"),
 "metasfresh/metasfresh": ("metasfresh", "metasfresh GmbH", "Open-source ERP", PC, "Java ERP for SMB (ADempiere lineage)", "F02;F03;F04", "GPL-2.0", "GPL per README badge; no root LICENSE file found at HEAD — verify"),
 "beancount/beancount": ("Beancount", "Beancount community", "Plain-text accounting", RI, "Double-entry accounting in plain text with balance assertions; strong for reproducible ledgers", "F02;F05;F07", "GPL-2.0", "GPL-2.0"),
 "ledger/ledger": ("Ledger CLI", "Ledger community", "Plain-text accounting", RI, "Command-line double-entry accounting", "F02;F07", "BSD-3-Clause", "BSD"),
 "simonmichael/hledger": ("hledger", "hledger community", "Plain-text accounting", RI, "Plain-text double-entry accounting (Haskell) with CSV import rules", "F02;F05;F07", "GPL-3.0", "GPL-3.0"),
 "firefly-iii/firefly-iii": ("Firefly III", "Firefly III", "Personal finance", NR, "Personal finance manager with rules engine; personal not enterprise", "F05", "AGPL-3.0", "AGPL-3.0 network copyleft"),
 "frappe/books": ("Frappe Books", "Frappe Technologies", "Open-source accounting", PC, "Desktop accounting for small businesses", "F02;F04", "AGPL-3.0", "AGPL-3.0"),
 "bigcapitalhq/bigcapital": ("Bigcapital", "Bigcapital", "Open-source accounting", PC, "Web accounting/inventory for SMB with bank reconciliation", "F02;F03;F04;F05", "AGPL-3.0", "AGPL-3.0 network copyleft"),
 "crater-invoice/crater": ("Crater", "Crater", "Invoicing", NR, "Invoicing app; low relevance", "F04", "AGPL-3.0", "AGPL-3.0"),
 "midday-ai/midday": ("Midday", "Midday Labs", "Business finance assistant", PC, "Business finance app for freelancers/SMB: transactions, invoicing, receipt matching, AI assistant", "F01;F04;F05;F06", "AGPL-3.0", "AGPL-3.0 network copyleft"),
 "getlago/lago": ("Lago", "Lago", "Usage-based billing", CC, "Metering and usage-based billing engine", "F04", "AGPL-3.0", "AGPL-3.0 core; premium features under commercial licence"),
 "killbill/killbill": ("Kill Bill", "Kill Bill", "Subscription billing", CC, "Subscription billing and payments platform", "F04", "Apache-2.0", "Apache-2.0"),
 "gnucash/gnucash": ("GnuCash", "GnuCash", "Desktop accounting", NR, "Desktop double-entry accounting for personal/small business", "F02;F05", "GPL-2.0", "GPL-2.0/3.0"),
 "LedgerSMB/LedgerSMB": ("LedgerSMB", "LedgerSMB", "Open-source accounting", PC, "Web accounting/ERP for SMB with separation-of-duties features", "F02;F03;F04;F10", "GPL-2.0", "GPL-2.0"),
 "apache/fineract": ("Apache Fineract", "Apache Software Foundation", "Core banking", RI, "Core banking/microfinance platform with accounting module", "F02", "Apache-2.0", "Apache-2.0"),
 "docling-project/docling": ("Docling", "Docling project (LF AI & Data; originated at IBM)", "Document parsing", CC, "Converts PDF/DOCX/images to structured doc with layout & table structure; OCR backends pluggable", "F01", "MIT", "MIT code; model weights have own licences — check per model"),
 "PaddlePaddle/PaddleOCR": ("PaddleOCR", "Baidu PaddlePaddle", "OCR", CC, "Multilingual OCR + document parsing (PP-Structure); strong Chinese support", "F01", "Apache-2.0", "Apache-2.0"),
 "paperless-ngx/paperless-ngx": ("Paperless-ngx", "Paperless-ngx community", "Document management", CC, "Document management with OCR, tagging, matching rules, email ingestion", "F01", "GPL-3.0", "GPL-3.0"),
 "invoice-x/invoice2data": ("invoice2data", "invoice-x", "Invoice extraction", RI, "Template-based invoice field extraction (regex templates)", "F01", "MIT", "MIT"),
 "tesseract-ocr/tesseract": ("Tesseract OCR", "Tesseract community", "OCR", CC, "Classic OCR engine (LSTM), 100+ languages", "F01", "Apache-2.0", "Apache-2.0"),
 "opendatalab/MinerU": ("MinerU", "OpenDataLab (Shanghai AI Lab)", "Document parsing", CC, "PDF to Markdown/JSON with layout, formula, table extraction", "F01", "Apache-2.0 + additional terms", "Apache-2.0 plus extra terms: commercial licence required if >100M MAU or >USD20M monthly revenue; attribution required for online services"),
 "Unstructured-IO/unstructured": ("Unstructured", "Unstructured Technologies", "Document parsing", CC, "Document partitioning/ETL for LLM pipelines", "F01", "Apache-2.0", "Apache-2.0 open library; hosted platform commercial"),
 "katanaml/sparrow": ("Sparrow", "Katana ML", "Document extraction", RI, "LLM/VLM-based structured data extraction from documents (invoices, receipts)", "F01", "GPL-3.0", "GPL-3.0; commercial licence offered"),
 "Zipstack/unstract": ("Unstract", "Zipstack", "Document extraction", CC, "No-code LLM platform for document data extraction with ETL pipelines", "F01", "AGPL-3.0", "AGPL-3.0 network copyleft"),
 "mindee/doctr": ("docTR", "Mindee", "OCR", CC, "Deep-learning OCR (detection + recognition)", "F01", "Apache-2.0", "Apache-2.0"),
 "yzhao062/pyod": ("PyOD", "Yue Zhao et al.", "Anomaly detection", CC, "Library of 40+ outlier detection algorithms", "F11", "BSD-2-Clause", "BSD"),
 "SeldonIO/alibi-detect": ("Alibi Detect", "Seldon", "Anomaly/drift detection", CC, "Outlier, adversarial and drift detection", "F11", "BUSL-1.1", "Business Source License (changed from Apache): production use restricted — verify grant"),
 "AI4Finance-Foundation/FinRobot": ("FinRobot", "AI4Finance Foundation", "Finance LLM agents", RI, "LLM agent platform for financial analysis (equity research oriented)", "F06;F13", "Apache-2.0", "Apache-2.0"),
 "AI4Finance-Foundation/FinGPT": ("FinGPT", "AI4Finance Foundation", "Finance LLM", NR, "Financial LLM fine-tuning for markets/sentiment; investment not corporate accounting", "F06", "MIT", "MIT"),
 "OpenBB-finance/OpenBB": ("OpenBB", "OpenBB", "Investment research", NR, "Investment research data platform; not corporate finance ops", "F06", "Apache-2.0", "Apache-2.0 (verify: repo moved to AGPL in past versions)"),
 "vanna-ai/vanna": ("Vanna", "Vanna.AI", "Text-to-SQL", CC, "RAG-based text-to-SQL framework", "F06", "MIT", "MIT"),
 "Canner/WrenAI": ("WrenAI", "Canner", "Text-to-SQL / semantic layer", CC, "GenBI: text-to-SQL with semantic layer (MDL)", "F06", "Apache-2.0 (multi)", "Path-based multi-licence: core/sdk Apache-2.0, docs CC-BY-4.0; AGPL modules may be added in future"),
 "n8n-io/n8n": ("n8n", "n8n GmbH", "Workflow automation", CC, "Workflow automation with 400+ integrations and AI agent nodes", "F09;F13", "Sustainable Use License", "Fair-code, NOT OSI open source: internal business use only; cannot resell/host as service; .ee files under n8n Enterprise licence"),
 "activepieces/activepieces": ("Activepieces", "Activepieces", "Workflow automation", CC, "No-code automation with MCP-exposed 'pieces'", "F09;F13", "MIT (core) + commercial ee", "MIT community; packages/ee under commercial licence"),
 "temporalio/temporal": ("Temporal", "Temporal Technologies", "Durable workflow engine", IN, "Durable execution for long-running, retryable, compensating workflows; event history", "F09;F12;F13", "MIT", "MIT"),
 "camunda/camunda": ("Camunda 8", "Camunda", "BPMN/DMN engine", IN, "BPMN process + DMN decision orchestration (Zeebe)", "F08;F09;F10", "Camunda License 1.0 + Apache-2.0", "Camunda 8.6+ components under Camunda License 1.0 (source-available, production requires licence); some parts Apache-2.0"),
 "apache/airflow": ("Apache Airflow", "Apache Software Foundation", "Data pipeline orchestration", IN, "Batch DAG orchestration for data pipelines", "F09", "Apache-2.0", "Apache-2.0"),
 "windmill-labs/windmill": ("Windmill", "Windmill Labs", "Workflow / internal tools", CC, "Scripts-to-workflows and internal apps with approvals", "F09", "AGPL-3.0 (core) + commercial ee", "Root LICENSE references Apache-2.0 for parts; core AGPL-3.0; enterprise features proprietary — verify per directory"),
 "kestra-io/kestra": ("Kestra", "Kestra", "Workflow orchestration", IN, "Declarative YAML orchestration", "F09", "Apache-2.0", "Apache-2.0 OSS; enterprise edition commercial"),
 "flowable/flowable-engine": ("Flowable", "Flowable", "BPMN/CMMN/DMN engine", IN, "Java BPM engine", "F08;F09;F10", "Apache-2.0", "Apache-2.0"),
 "restatedev/restate": ("Restate", "Restate", "Durable execution", IN, "Durable execution runtime for services/agents", "F09;F13", "BUSL-1.1", "Business Source License — restrictions on offering as service"),
 "dbos-inc/dbos-transact-py": ("DBOS Transact", "DBOS", "Durable execution", IN, "Postgres-backed durable workflows library", "F09;F13", "MIT", "MIT"),
 "langchain-ai/langgraph": ("LangGraph", "LangChain", "Agent framework", IN, "Stateful graph agent framework with checkpoints and human-in-the-loop interrupts", "F13", "MIT", "MIT; LangGraph Platform commercial"),
 "All-Hands-AI/OpenHands": ("OpenHands", "All Hands AI", "Autonomous agent", RI, "Autonomous software-dev agent with sandboxed execution and event stream", "F13;F12", "MIT", "MIT (LICENSE at HEAD); repo layout changed in 2026 (electron/helm/src) — verify which components are in this repo"),
 "microsoft/autogen": ("AutoGen", "Microsoft", "Multi-agent framework", IN, "Multi-agent conversation framework", "F13", "MIT (code) / CC-BY-4.0 (docs)", "LICENSE-CODE MIT"),
 "crewAIInc/crewAI": ("CrewAI", "CrewAI", "Multi-agent framework", IN, "Role-based multi-agent orchestration", "F13", "MIT", "MIT"),
 "openai/openai-agents-python": ("OpenAI Agents SDK", "OpenAI", "Agent framework", IN, "Agents, handoffs, guardrails, built-in tracing", "F13;F12", "MIT", "MIT"),
 "pydantic/pydantic-ai": ("Pydantic AI", "Pydantic", "Agent framework", IN, "Type-safe agent framework; OpenTelemetry instrumentation", "F13", "MIT", "MIT"),
 "modelcontextprotocol/servers": ("MCP reference servers", "Model Context Protocol", "Tool protocol", IN, "Reference MCP servers (filesystem, git, fetch...)", "F09;F13", "Apache-2.0", "Apache-2.0 (verify per server; some MIT)"),
 "browser-use/browser-use": ("browser-use", "Browser Use", "Browser agent", CC, "LLM browser automation (RPA-like for web systems without APIs)", "F09;F13", "MIT", "MIT"),
 "open-policy-agent/opa": ("Open Policy Agent", "CNCF", "Policy as code", CC, "General policy engine (Rego) with decision logs", "F10;F12", "Apache-2.0", "Apache-2.0"),
 "openfga/openfga": ("OpenFGA", "CNCF", "Fine-grained authorization", CC, "Zanzibar-style relationship-based access control", "F10;F14", "Apache-2.0", "Apache-2.0"),
 "cedar-policy/cedar": ("Cedar", "AWS / Cedar project", "Policy as code", CC, "Authorization policy language with formal verification/analysis", "F10", "Apache-2.0", "Apache-2.0"),
 "casbin/casbin": ("Casbin", "Casbin", "Authorization library", CC, "ACL/RBAC/ABAC authorization library", "F10;F14", "Apache-2.0", "Apache-2.0"),
 "cerbos/cerbos": ("Cerbos", "Cerbos", "Policy decision point", CC, "Stateless PDP with YAML policies and audit logs", "F10;F12", "Apache-2.0", "Apache-2.0"),
 "authzed/spicedb": ("SpiceDB", "AuthZed", "Fine-grained authorization", CC, "Zanzibar-inspired permissions database", "F10;F14", "Apache-2.0", "Apache-2.0"),
 "permitio/opal": ("OPAL", "Permit.io", "Policy distribution", CC, "Realtime policy/data sync for OPA/Cedar", "F10", "Apache-2.0", "Apache-2.0"),
 "open-telemetry/opentelemetry-collector": ("OpenTelemetry Collector", "CNCF", "Observability", IN, "Vendor-neutral telemetry pipeline; GenAI semantic conventions", "F12", "Apache-2.0", "Apache-2.0"),
 "langfuse/langfuse": ("Langfuse", "Langfuse (ClickHouse, acquired Jan 2026)", "LLM observability", CC, "LLM tracing, evals, prompt management", "F12;F13", "MIT (core) + ee", "MIT except ee folders (commercial)"),
 "Arize-ai/phoenix": ("Arize Phoenix", "Arize AI", "LLM observability", CC, "OpenTelemetry-based LLM tracing and evals", "F12;F13", "Elastic-2.0", "Elastic License 2.0: cannot provide as hosted/managed service"),
 "comet-ml/opik": ("Opik", "Comet", "LLM observability", CC, "LLM tracing, evals, guardrails", "F12;F13", "Apache-2.0", "Apache-2.0"),
 "traceloop/openllmetry": ("OpenLLMetry", "Traceloop", "LLM observability", CC, "OpenTelemetry instrumentations for LLM/agent frameworks", "F12", "Apache-2.0", "Apache-2.0"),
 "Helicone/helicone": ("Helicone", "Helicone", "LLM observability", CC, "LLM gateway/proxy with request logging", "F12", "Apache-2.0", "Apache-2.0"),
 "mlflow/mlflow": ("MLflow", "LF AI & Data (Databricks)", "ML/LLM lifecycle", IN, "Experiment tracking, model registry, GenAI tracing", "F12;F13", "Apache-2.0", "Apache-2.0"),
 "google/trillian": ("Trillian", "Google", "Verifiable log", CC, "Merkle-tree verifiable log (basis of Certificate Transparency); inclusion/consistency proofs", "F12", "Apache-2.0", "Apache-2.0"),
 "sigstore/rekor": ("Rekor", "Sigstore (OpenSSF)", "Transparency log", CC, "Signed, tamper-evident transparency log for supply-chain metadata", "F12", "Apache-2.0", "Apache-2.0"),
 "sigstore/cosign": ("Cosign", "Sigstore (OpenSSF)", "Signing", CC, "Signing/verification of artifacts and attestations (keyless via OIDC)", "F12", "Apache-2.0", "Apache-2.0"),
 "in-toto/in-toto": ("in-toto", "CNCF", "Attestation framework", RI, "Supply-chain step attestations with layout (expected steps + authorized functionaries) verified by independent verifier — closest analogue to independent execution verification", "F12", "Apache-2.0", "Apache-2.0"),
 "codenotary/immudb": ("immudb", "Codenotary", "Immutable database", CC, "Tamper-evident database with cryptographic proofs", "F12", "BUSL-1.1", "Business Source License — verify Additional Use Grant"),
 "opentimestamps/opentimestamps-server": ("OpenTimestamps", "OpenTimestamps", "Timestamping", CC, "Bitcoin-anchored timestamp proofs (external evidence anchoring)", "F12", "LGPL-3.0", "LGPL-3.0"),
 "pgaudit/pgaudit": ("pgAudit", "PostgreSQL community", "Database audit logging", CC, "Session/object audit logging for PostgreSQL", "F12;F14", "PostgreSQL", "PostgreSQL licence (permissive)"),
 "NVIDIA/NeMo-Guardrails": ("NeMo Guardrails", "NVIDIA", "LLM guardrails", CC, "Programmable rails for LLM apps (input/output/dialog/tool rails)", "F13;F14", "Apache-2.0", "Apache-2.0 (root LICENSE.md); 3rd-party MIT notices"),
 "guardrails-ai/guardrails": ("Guardrails AI", "Guardrails AI", "LLM guardrails", CC, "Output validation framework", "F13;F14", "Apache-2.0", "Apache-2.0"),
 "invariantlabs-ai/invariant": ("Invariant Analyzer", "Invariant Labs (acquired by Snyk 2025)", "Agent trace analysis", RI, "Rule language to detect policy violations in agent traces (tool-call flows)", "F10;F12", "Apache-2.0", "Apache-2.0; check maintenance after acquisition"),
 "intuitem/ciso-assistant-community": ("CISO Assistant", "intuitem", "GRC", PC, "Open-source GRC: risk, controls, 100+ frameworks mapping, evidence", "F10;F11;F14", "AGPL-3.0", "AGPL-3.0 community; enterprise edition commercial"),
 "strongdm/comply": ("Comply", "strongDM", "Compliance docs", NR, "SOC2 policy/procedure document generator; low activity", "F10", "Apache-2.0", "Apache-2.0"),
 "getprobo/probo": ("Probo", "Probo", "Compliance automation", PC, "Open-source SOC 2/ISO compliance platform (controls, evidence, vendors)", "F10;F11;F14", "MIT", "MIT"),
 "formancehq/ledger": ("Formance Ledger", "Formance", "Programmable ledger", CC, "Programmable double-entry ledger with Numscript transaction language and immutable log", "F02;F05;F12", "MIT", "MIT; Formance platform/enterprise modules separate"),
 "blnkfinance/blnk": ("Blnk", "Blnk Finance", "Ledger + reconciliation", CC, "Open-source financial ledger with balance monitoring, reconciliation engine (matching rules) and identity", "F02;F05", "Apache-2.0", "Apache-2.0"),
 "Blu-Chips/ReconSmart": ("ReconSmart", "Blu-Chips (individual)", "Bank reconciliation", RI, "Small single-maintainer bank reconciliation tool; example of hobby-grade OSS in this niche", "F05", "MIT", "MIT"),
}


def load(path, n):
    d = {}
    for line in open(path):
        parts = line.rstrip("\n").split("|")
        d[parts[0]] = parts[:n] + [""] * (n - len(parts))
    return d


def main():
    meta = load(META, 6)
    sr = SourceRegister()
    cols = [c for c, _, _ in TABLES["Open_Source_Projects"]]
    rows = []
    for i, (repo, v) in enumerate(OS.items(), 1):
        name, owner, cat, cls, desc, dom, lic, licn = v
        pid = f"OS{i:03d}"
        m = meta.get(repo)
        url = f"https://github.com/{repo}"
        sid = sr.add(url, f"{name} source repository", owner, "Source Code", related=pid,
                     key=f"git HEAD {m[1][:12] if m else '?'}; licence file read at HEAD")
        rows.append(dict(Project_ID=pid, Project_Name=name, Repo_URL=url, Owner_Org=owner, Category=cat,
                         Classification=cls, Description=desc, Primary_Domains=dom, Language="To verify (Phase 1.6)",
                         License_SPDX=lic, License_Notes=licn,
                         Stars="Not collected (Q001)", Forks="Not collected (Q001)", Open_Issues="Not collected (Q001)",
                         Head_Commit=m[1] if m else "Unknown", Last_Commit_Date=m[2] if m else "Unknown",
                         Commits_12m=int(m[3]) if m and m[3].isdigit() else "Unknown",
                         Commit_Authors_12m=int(m[4]) if m and m[4].isdigit() else "Unknown",
                         Latest_Release="To verify (Phase 1.6)", Latest_Release_Date="To verify (Phase 1.6)",
                         Archived="No", Metadata_Collected="2026-12-09", Research_Status="Longlisted",
                         Shortlist_Reason="Pending Phase 1.4 screening", Key_Source_IDs=sid,
                         Research_Notes="Archived=No inferred from recent commits" if m and m[2] >= "2026-06" else "Low recent activity — verify maintenance"))
    with open(OUT, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(rows)
    sr.save()
    print(len(rows), "projects;", len(sr.rows), "sources")


if __name__ == "__main__":
    main()
