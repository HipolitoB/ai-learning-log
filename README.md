# AI Learning Log & Course Portfolio

Structured study notes, Python implementations, and daily progress tracking across core AI & data literacy programs—built alongside my CFGS in International Commerce at **Fundació UAB** (Barcelona).

**Author:** José Hipólito Baez · [LinkedIn](https://www.linkedin.com/in/jose-hipolito-baez) · [GitHub](https://github.com/HipolitoB)

---

## Course Progress Tracker

| Program | Focus Area | Status | Notes & Code |
| :--- | :--- | :---: | :--- |
| **Elements of AI — Introduction to AI** | AI fundamentals, search, probability, ML & ethics | In Progress (Ch. 1 Complete) | [Chapter 1 Notes](./elements-of-ai/intro-to-ai/chapter-01-what-is-ai.md) |
| **Elements of AI — Building AI** | Optimization, Hill Climbing, ML & Python exercises | In Progress (Ch. 1 Complete) | [Ch. 1 Optimization](./elements-of-ai/building-ai/ch01-optimization/) |
| **IBM SkillsBuild** | Applied AI, data analytics & enterprise foundations | Planned / In Progress | [IBM SkillsBuild Tracker](./ibm-skillsbuild/README.md) |
| **Anthropic Academy** | Prompt engineering, tool use, Claude Code CLI, human-agent teams & evals | 7 Badges Completed (Claude API 67/67) | [Anthropic Academy Tracker](./anthropic-academy/README.md) |
| **Port Virtual Lab (PVL — Escola Europea)** | Click & Cargo ERP, Incoterms® 2020, 110% ICC-A, eBL & H1 Customs | In Progress (`261127PVL`) | [AQUA TEAM 5037 Notes](./port-virtual-lab/aqua-team-5037-pvl-notes.md) |
| **Maritime Shipping & Logistics** | Vessel types, chartering, B/Ls, Incoterms & demurrage (Great Learning) | In Progress | `_started 2026-12-01_` |
| **Database Agent Development with LangChain** | SQL/database tool-calling agents & query pipelines | In Progress | `_started 2026-12-01_` |

---

## Shipping & Maritime Python Projects

| Tool | Scope | Verification |
| :--- | :--- | :--- |
| [AI Charterparty / RFQ Pre-Audit Validator](./shipping-projects/charterparty-rfq-validator/charterparty_validator.py) | JSON-schema, UN/LOCODE, Incoterms® 2020 (`CIP`/`CIF` 110%), & EU-ETS pre-audit checks | [Unit Tests](./tests/test_charterparty_validator.py) |
| [3-Way PO & Invoice Reconciliation Engine](./shipping-projects/po-invoice-reconciliation/reconcile_3way.py) | Matches PO, B/L / Packing List receipt & commercial invoice lines (`QTY_MISMATCH`, `PRICE_VARIANCE`, tolerances) | [Unit Tests](./tests/test_reconcile_3way.py) |
| [Voyage Charter TCE & EU-ETS Simulator](./shipping-projects/voyage-tce-eu-ets-simulator/tce_eu_ets_simulator.py) | Models bunker burn (`VLSFO` / `MGO` / `Bio-LNG`), intra/extra-EU carbon scope & net TCE (`EUR/day`) | [Unit Tests](./tests/test_tce_eu_ets_simulator.py) |
| [Container Demurrage Tracker](./shipping-projects/container-demurrage-tracker/demurrage_tracker.py) | Computes port free-time expiration (calendar vs. weekend exclusion) & accrued D&D exposure | [Unit Tests](./tests/test_demurrage_tracker.py) |

---

## Repository Structure

```text
ai-learning-log/
├── README.md
├── .github/workflows/ci.yml
├── port-virtual-lab/
│   └── aqua-team-5037-pvl-notes.md
├── shipping-projects/
│   ├── container-demurrage-tracker/
│   ├── po-invoice-reconciliation/
│   └── voyage-tce-eu-ets-simulator/
├── tests/
├── elements-of-ai/
│   ├── intro-to-ai/
│   │   └── chapter-01-what-is-ai.md
│   └── building-ai/
│       └── ch01-optimization/
│           ├── ex01_pineapple_routes.py
│           └── ex02_pineapple_emissions.py
├── ibm-skillsbuild/
│   └── README.md
├── anthropic-academy/
│   └── README.md
└── daily-log/
    └── 2026-12-01.md
```

---

## Daily Commit Habit

Every study session produces at least one concrete artifact committed cleanly to `main`:
1. Summarize the core concept or problem in Markdown (`elements-of-ai/`, `ibm-skillsbuild/`, or `anthropic-academy/`).
2. Implement and run any code exercises locally (`python ...`).
3. Append a concise entry under `daily-log/YYYY-MM-DD.md` noting what changed and what is next.
