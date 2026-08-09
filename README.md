# AI-Assisted M&A Target Screening & CDD Copilot

![Executive Dashboard](assets/dashboard_preview.png)

## Overview

An **Excel-first Corporate Development portfolio project** that uses real public company disclosures to screen European digital, AI, and technology-consulting companies for a **hypothetical capability acquisition**.

The project demonstrates a complete outside-in workflow:

**market context → company profiling → target search → peer benchmarking → deal-availability checks → weighted screening → shortlist → commercial due-diligence questions → management dashboard**

It also includes **Python automation** and a **Claude Code-ready research workflow** so the analysis can be reproduced and extended.

> **Independent educational project.** This repository is not affiliated with or endorsed by Boston Consulting Group (BCG), any screened company, or any investor. It is not investment or acquisition advice.

---

## Hypothetical Deal Thesis

**Acquirer:** European Strategy & Technology Consultancy  
**Objective:** Acquire AI, data, and digital-transformation capability  
**Preferred geography:** DACH + Nordics, with adjacent Western Europe acceptable  
**Preferred scale:** approximately 800–5,000 professionals for a bolt-on / capability transaction

The public-company universe is deliberately used as a **transparent research proxy set**. It is not claimed to be an exhaustive European target universe.

---

## Executive Result

The pilot screens **9 public companies** and produces a **5-company shortlist** under the project's transparent scoring rules.

| Rank | Target | Score / 100 | Decision | Deal Availability |
|---:|---|---:|---|---|
| 1 | B3 Consulting Group AB | 94.0 | SHORTLIST | Open screen |
| 2 | adesso SE | 89.0 | SHORTLIST | Open screen |
| 3 | GFT Technologies SE | 86.0 | SHORTLIST | Open screen |
| 4 | Bouvet ASA | 85.0 | SHORTLIST | Open screen |
| 5 | Prevas AB | 85.0 | SHORTLIST | Open screen |
| 6 | Knowit AB | 84.5 | WATCH / EXCLUDE | Open screen |
| 7 | Reply S.p.A. | 82.5 | WATCH / EXCLUDE | Open screen |
| 8 | Netcompany Group A/S | 79.5 | WATCH / EXCLUDE | Recent major integration |
| 9 | Nagarro SE | 75.5 | WATCH / EXCLUDE | Live takeover |

### Top-ranked target: **B3 Consulting Group AB — 94.0 / 100**

Why it ranks highly:
- strong AI/data positioning
- ideal scale for the scenario
- Nordic geographic fit
- strong consulting/business-development adjacency
- reported FY2025 growth of 7.1%

Primary diligence issue:
- reported growth was supported by acquisitions while organic growth was negative, so the durability of underlying demand needs validation.

### Important exclusion signal

**Nagarro SE** remains strategically attractive but is deliberately penalized because a **Persistent Systems takeover process is active**. This illustrates why target availability can override an otherwise strong capability fit.

---

## What the Project Demonstrates

### 1. Company Profiling
Each target includes:
- business focus
- geography
- employee / scale proxy
- FY2025 revenue growth
- reported operating-margin proxy
- AI/data capability evidence
- corporate-event / deal availability
- source URLs
- analyst risk note

### 2. Market Studies & Peer Benchmarking
The workbook compares:
- growth
- profitability
- scale
- AI capability
- strategic adjacency
- geographic fit
- deal availability

### 3. M&A Target Search
The screen applies a weighted framework:

| Dimension | Weight |
|---|---:|
| AI & Data Capability | 25.0% |
| Strategic Business Adjacency | 20.0% |
| Geographic Fit | 15.0% |
| Scale Fit | 15.0% |
| Revenue / Growth Quality | 7.5% |
| Profitability Quality | 7.5% |
| Deal Availability / Execution | 10.0% |

### 4. Commercial Due Diligence
Outside-in deep dives for the priority targets include:
- deal thesis
- strategic rationale
- commercial risks
- questions for management / data room
- integration and demand-validation issues

### 5. AI-Powered Analysis Workflow
This repository includes:
- `automation/score_targets.py` — reproducible target scoring
- `automation/generate_prompt_packets.py` — creates research packets for each company
- `CLAUDE.md` — strict source and workflow instructions for Claude Code
- prompt templates for company profiling and commercial due diligence

The workflow is designed so AI accelerates repetitive research and structuring, while **human judgment remains responsible for the final recommendation**.

---

## Repository Structure

```text
ai-ma-target-screening-cdd-copilot/
├── README.md
├── CLAUDE.md
├── AI_MA_Target_Screening_CDD_Copilot.xlsx
├── assets/
│   └── dashboard_preview.png
├── data/
│   ├── target_universe.csv
│   └── scored_targets.csv
├── automation/
│   ├── score_targets.py
│   ├── generate_prompt_packets.py
│   └── prompts/
│       ├── company_profile_prompt.md
│       └── cdd_prompt.md
├── docs/
│   ├── METHODOLOGY.md
│   ├── SCORING_FRAMEWORK.md
│   ├── SOURCES.md
│   └── CV_ENTRY.md
└── outputs/
    ├── shortlist_memo.md
    └── target_profiles.md
```

---

## Excel Workbook

The workbook contains:

| Sheet | Purpose |
|---|---|
| `Dashboard` | Executive shortlist and visual decision summary |
| `Target_Universe` | Raw public company research and source URLs |
| `Scoring_Model` | Weights, scoring rules, and scenario assumptions |
| `Target_Screen` | Formula-driven ranking and shortlist decision |
| `Peer_Benchmarks` | Growth, profitability, scale, and capability comparisons |
| `Market_Context` | M&A target-search / CDD / AI market context |
| `Deal_Events` | Live transactions and execution constraints |
| `CDD_Deep_Dive` | Outside-in diligence hypotheses and questions |
| `AI_Workflow` | Automation and Claude Code workflow |
| `Sources` | Full source register |
| `README` | In-workbook project documentation |

---

## Reproduce the Ranking

No external Python packages are required.

```bash
python automation/score_targets.py
```

This reads `data/target_universe.csv` and rebuilds `data/scored_targets.csv`.

Generate one Claude Code research packet per target:

```bash
python automation/generate_prompt_packets.py
```

---

## Key Analytical Guardrails

This project intentionally does **not**:
- invent private-company financials
- convert local currencies simply to force false revenue comparability
- claim that different EBITDA / EBITA / EBIT margins are identical
- estimate acquisition valuation, control premium, financing, or antitrust outcome
- treat absence of a public deal announcement as proof that a company is available
- treat AI-generated content as verified without source review

---

## Why This Project Exists

The project was built to demonstrate the intersection of:

**Corporate Development × M&A × Strategy × Data Analysis × AI Automation**

It shows an ability to take an unfamiliar transaction problem, structure the research, collect real evidence, separate facts from assumptions, automate repeatable work, and translate the result into management-ready recommendations.

---

## Future Development

Possible extensions:
- connect the prompt workflow to Claude Code with live web research
- orchestrate the same flow in n8n
- add valuation / trading-comps analysis where consistent market data is available
- expand the target universe to private-company databases where licensing permits
- add deeper customer / vertical / geographic concentration evidence
- build an investment-committee-style PowerPoint output

---

## Disclaimer

All company data in this project is sourced from publicly available materials. Qualitative scores are the author's analytical judgments for a hypothetical scenario.

**Not affiliated with BCG. Not investment advice. Not acquisition advice.**
