#!/usr/bin/env python3
"""Generate source-grounded company research prompt packets for Claude Code."""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
INPUT = ROOT / "data" / "target_universe.csv"
OUT_DIR = ROOT / "outputs" / "research_prompts"
OUT_DIR.mkdir(parents=True, exist_ok=True)

TEMPLATE = """# Research Packet: {company}

You are supporting an outside-in Corporate Development target screen.

## Hard rules
- Use public sources only.
- Prioritize official company / investor-relations sources.
- Do not invent financial figures, customers, valuation multiples, market share, or transaction availability.
- Clearly distinguish facts, derived metrics, and analyst hypotheses.
- Cite every material factual statement with a source URL.
- Re-check current corporate events before concluding that the company is available.

## Starting evidence
Company: {company}
HQ: {hq}
Business focus: {focus}
FY2025 growth: {growth}
Reported profitability: {profit_margin} ({profit_metric})
Employees / scale proxy: {employees} ({employee_basis})
AI / data evidence: {ai_evidence}
Known event: {event}

Financial source: {finance_source}
Capability source: {cap_source}
Event source: {event_source}

## Tasks
1. Produce a 150-word company profile.
2. Identify 3 strategic-rationale points for an AI/data capability acquisition.
3. Identify 3 commercial / integration risks.
4. Identify 5 outside-in CDD questions.
5. Identify any live M&A, ownership, legal, or restructuring event that could affect availability.
6. End with a one-line recommendation: SHORTLIST / WATCH / EXCLUDE, with rationale.
"""

with INPUT.open(encoding="utf-8", newline="") as f:
    rows = list(csv.DictReader(f))

for row in rows:
    slug = "".join(c.lower() if c.isalnum() else "-" for c in row["company"]).strip("-")
    while "--" in slug:
        slug = slug.replace("--", "-")
    content = TEMPLATE.format(**row)
    (OUT_DIR / f"{slug}.md").write_text(content, encoding="utf-8")

print(f"Generated {len(rows)} research packets in {OUT_DIR}")
