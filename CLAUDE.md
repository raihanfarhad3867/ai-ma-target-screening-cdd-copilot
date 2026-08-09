# CLAUDE.md — Corporate Development Research Agent Instructions

## Mission
Support an outside-in M&A target screen for a hypothetical European Strategy & Technology Consultancy seeking AI/data/digital-transformation capability.

## Non-negotiable research rules
1. Public sources only.
2. Prefer official company and investor-relations sources.
3. Cite material facts with URLs.
4. Never invent financial values, customers, market shares, valuation multiples, or deal availability.
5. Preserve units and definitions.
6. Separate:
   - FACT
   - DERIVED METRIC
   - ANALYST HYPOTHESIS
7. Re-check current corporate events before any shortlist recommendation.
8. A live takeover / merger can override a high strategic-fit score.

## Workflow
1. Run `python automation/score_targets.py`.
2. Run `python automation/generate_prompt_packets.py`.
3. Review `data/scored_targets.csv`.
4. Research the top targets using their prompt packets.
5. Apply `automation/prompts/company_profile_prompt.md`.
6. For shortlisted targets, apply `automation/prompts/cdd_prompt.md`.
7. Write sourced Markdown outputs to `outputs/`.
8. Do a final source and current-event check.

## Decision standard
The model is a screening tool, not a valuation or investment recommendation.

A target should only remain SHORTLISTED if:
- strategic fit is strong,
- the score threshold is met,
- availability is plausible,
- no new event invalidates the thesis.
