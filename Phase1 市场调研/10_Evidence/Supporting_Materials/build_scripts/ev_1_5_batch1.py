"""Phase 1.5 evidence batch 1: close & agentic finance (FloQast, BlackLine, Numeric, Trintech, Digits, Hyphenate).
All rows are desk research from fetched pages on 2026-12-09 (WebFetch); no hands-on testing."""
from evlib import Evidence
e = Evidence()
PR, NA = "Press Release", "News Article"

# FloQast CP042
s = e.src("https://www.floqast.com/press-releases/floqast-launches-auditable-ai-agents-to-bridge-the-talent-gap-and-elevate-accountants-from-preparers-to-strategic-reviewers", "FloQast launches auditable AI agents", "FloQast", PR, "2025-03-25", "CP042")
e.add("CP042", "F08.02.001", "Native", s, "Journal Entry Agent 'automates the creation of journal entries, such as Coupa Accruals' and posting accrual entries from Coupa data",
      impl="LLM Agent", auto="A3", ai="Generation", mat="GA", elevel="E1", integ="Coupa data source named", notes="Press release; one named source system only")
e.add("CP042", "F08.02.009", "Partial", s, "Agents 'automate complex, recurring workflows across close management, compliance, and reporting'; three launch agents (Journal Entry, Data Transformation, Custom)",
      impl="LLM Agent", auto="A3", ai="Generation", mat="GA", elevel="E1", lim="Scope limited to three agent types at launch; custom agent categories 'will soon expand'")
e.add("CP042", "F13.01.001", "Native", s, "Data Transformation Agent 'standardizes unstructured data using natural language, not extensive code'", impl="LLM", ai="Generation", mat="GA")
e.add("CP042", "F12.01.001", "Unknown", s, "'fully auditable and designed for trust'; 'auditable AI at its core'",
      elevel="E1", notes="Release does not describe audit logs, sign-off, or evidence features — auditability claim unsubstantiated at this evidence level", weakness="Auditability is asserted, not specified")
e.add("CP042", "F12.04.014", "Unknown", s, "'auditable AI' marketing claim", elevel="E1", notes="No evidence beyond V1 claim; ladder level cannot be assigned (Unknown)")
e.add("CP042", "F14.05.005", "Native", s, "'one of few organizations in the world to have obtained ISO 42001 certification'", elevel="E1", notes="Vendor statement; certificate not independently verified (check certification body register)")
e.add("CP042", "F13.04.002", "Partial", s, "Shifts accountants 'from preparers to reviewers'", elevel="E1", notes="Mechanism of review enforcement not described")

# BlackLine CP041
s = e.src("https://www.globenewswire.com/news-release/2026/07/27/3333478/0/en/index.html", "BlackLine advances governed AI with GA of Verity Prepare", "BlackLine via GlobeNewswire", PR, "2026-07-27", "CP041")
e.add("CP041", "F08.02.008", "Native", s, "Verity Prepare will 'autonomously analyze supporting documentation, match transactions, identify reconciling items' for account reconciliations",
      impl="LLM Agent", auto="A3", ai="Generation", mat="GA", elevel="E1", plan="Verity Prepare (add-on; pricing not disclosed)", price="Pricing not disclosed")
e.add("CP041", "F08.02.009", "Native", s, "Multiple specialized agents work across the whole reconciliation preparation workflow; package compiled 'for human sign-off'",
      impl="LLM Agent", auto="A3", ai="Generation", mat="GA", elevel="E1", strength="Agent performs preparation content (not just task tracking)")
e.add("CP041", "F08.03.002", "Native", s, "Agents 'write clear explanations for variances'", impl="LLM", auto="A3", ai="Generation", mat="GA", elevel="E1")
e.add("CP041", "F08.03.004", "Native", s, "'Human judgment remains the final authority'; package for human sign-off", impl="Hybrid", auto="A3", mat="GA", elevel="E1")
e.add("CP041", "F12.01.005", "Native", s, "Each AI recommendation includes 'transparent reasoning, confidence scoring, and a complete audit trail'", impl="Unknown", mat="GA", elevel="E1",
      notes="Audit trail contents not specified; counts as V1/V2 claim only")
e.add("CP041", "F12.04.014", "Partial", s, "'transparent, explainable, traceable, and governed before it becomes part of the financial record'", elevel="E1",
      notes="Claim supports at most V1–V2 (generated and viewable trail). No evidence of integrity verification (V3+) or independent verification")
e.add("CP041", "F13.04.001", "Native", s, "'Multiple specialized agents work together' (multi-agent system)", impl="LLM Agent", mat="GA", elevel="E1")

# Numeric CP043
s = e.src("https://www.numeric.io/blog/numeric-raises-51m-series-b", "Numeric raises $51M Series B", "Numeric", "Official Website", "2025-11", "CP043")
e.add("CP043", "F05.02.001", "Native", s, "'best-in-class 90+% cash matching rate and AI rule builder'", impl="Hybrid", auto="A2", ai="Recommendation", mat="GA", elevel="E1",
      notes="Match rate is vendor-reported, no methodology")
e.add("CP043", "F08.01.001", "Native", s, "Close Checklist listed in product navigation; 'close automation platform that unifies close management, reporting... cash management'", impl="Manual Workflow", auto="A1", mat="GA", elevel="E1")
e.add("CP043", "F13.02.003", "Native", s, "'Numeric MCP' listed in site navigation", impl="Unknown", mat="Unknown", elevel="E1", notes="Existence only; capability not described")
e.add("CP043", "F12.01.001", "Unknown", s, "No audit trail or controls claims on page", elevel="E0", notes="Absence on this page is not evidence of absence")

# Trintech CP044
s = e.src("https://www.trintech.com/news/trintech-advances-financial-close-with-agentic-ai-built-for-finance/", "Trintech advances financial close with agentic AI", "Trintech", PR, "2026-04-09", "CP044")
e.add("CP044", "F10.02.005", "Native", s, "'AI-assisted journal entry preparation' with 'built-in risk scoring and validation before posting'", impl="Hybrid", auto="A3", ai="Recommendation", mat="GA", elevel="E1",
      notes="'validation before posting' suggests a preventive check; scope of validation not specified")
e.add("CP044", "F05.02.001", "Native", s, "'AI-driven transaction matching and match rule generation' that 'increases auto-match rates'", impl="Hybrid", auto="A2", ai="Recommendation", mat="GA", elevel="E1")
e.add("CP044", "F08.03.001", "Native", s, "Identifies 'unusual balances, reconciliation variances, and policy deviations earlier in the close process'", impl="ML Model", auto="A1", ai="Classification", mat="GA", elevel="E1")
e.add("CP044", "F08.01.009", "Partial", s, "'Intelligent close task prioritization and orchestration'; 'AI-driven close insights and daily briefings'", impl="Unknown", auto="A1", mat="GA", elevel="E1")
e.add("CP044", "F08.03.003", "Native", s, "'AI-generated reconciliation narratives and documentation that streamline audit preparation'", impl="LLM", auto="A3", ai="Generation", mat="GA", elevel="E1")
e.add("CP044", "F12.01.001", "Unknown", s, "'grounded in trust, transparency, and control'", elevel="E1", notes="No explicit audit trail of agent actions or human approval step described")

# Digits CP013
s = e.src("https://www.globenewswire.com/news-release/2026/06/08/3308040/0/en/digits-launches-agentic-close-turning-the-ledger-into-a-continuous-close-system.html", "Digits launches Agentic Close", "Digits via GlobeNewswire", PR, "2026-06-08", "CP013")
e.add("CP013", "F08.02.009", "Native", s, "'end-to-end close system that continuously collects, books, reconciles, schedules, reviews, and reports'", impl="LLM Agent", auto="A4", ai="Autonomous Action", mat="GA", elevel="E1",
      plan="Accounting-firm plans", strength="Continuous (not period-end) close design", notes="Targets accounting firms serving SMB clients")
e.add("CP013", "F10.04.002", "Native", s, "Firms write checks in plain English as 'Agent Instructions', which Digits converts into 'deterministic checks' applied to every new transaction",
      impl="Hybrid", auto="A2", ai="Generation", mat="GA", elevel="E1", strength="NL→deterministic rule compilation is close to OP03 thesis",
      notes="Important: competitor already compiles natural-language controls into deterministic checks (SMB/firm segment)")
e.add("CP013", "F10.05.003", "Native", s, "Clear-cut issues 'resolved automatically'; judgment issues routed to Checklist for accountant review", impl="Hybrid", auto="A4", mat="GA", elevel="E1",
      notes="Detective-then-review pattern; preventive blocking not described")
e.add("CP013", "F02.03.001", "Native", s, "Accrual schedules drafted by Digits, need approval in Checklist before monthly JEs maintained automatically", impl="LLM Agent", auto="A3", ai="Generation", mat="GA", elevel="E1")
e.add("CP013", "F07.04.003", "Native", s, "Reports 'drillable to the source transaction' and commentable at line level", impl="Rule-based", mat="GA", elevel="E1")
e.add("CP013", "F12.04.014", "Partial", s, "Checks are 'deterministic, auditable, always on'; escalations come 'with context and a recommended action'", elevel="E1",
      notes="At most V1/V2 claimed; no integrity or independent verification described")

# Hyphenate CP017
s = e.src("https://thenextweb.com/news/maximor-rebrands-hyphenate-86x-growth-autonomous-finance", "Maximor rebrands as Hyphenate", "The Next Web (contributed)", NA, "2026-10-01", "CP017")
e.add("CP017", "F09.03.001", "Native", s, "'sits on top of the ERP, banks, payroll and other systems'; 'No rip-and-replace'", impl="LLM Agent", auto="A4", ai="Autonomous Action", mat="GA", elevel="E1",
      notes="Contributed article (not editorial); claims are vendor/customer statements")
e.add("CP017", "F08.02.009", "Native", s, "Agents cover 'order-to-cash, treasury, GL accounting and close, procure-to-pay, and reporting'; 'audit-ready agents that execute the work'", impl="LLM Agent", auto="A4", ai="Autonomous Action", mat="GA", elevel="E1")
e.add("CP017", "F13.04.002", "Native", s, "Agents 'bring a person in when the call genuinely requires judgment'", impl="LLM Agent", auto="A4", mat="GA", elevel="E1")
e.add("CP017", "F12.01.001", "Partial", s, "Agents 'show what they did'; 'audit-ready'", elevel="E1", notes="No details on audit-trail mechanics or controls")
s2 = e.src("https://techcrunch.com/2025/09/29/former-microsoft-executives-launch-ai-agents-to-end-excel-driven-finance-for-mid-market-enterprise-businesses", "Former Microsoft executives launch AI agents (Maximor)", "TechCrunch", NA, "2025-09-29", "CP017")
print(e.save(), "evidence rows")
