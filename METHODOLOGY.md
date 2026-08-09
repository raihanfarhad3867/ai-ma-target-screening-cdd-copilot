# Methodology

## 1. Problem Definition

The project models a hypothetical European Strategy & Technology Consultancy seeking AI/data/digital-transformation capability through M&A.

The analysis is an outside-in screening exercise using public information only.

## 2. Universe Construction

Nine publicly listed European technology-consulting / digital-engineering companies were selected because public disclosures allow:
- auditable company profiling
- consistent source traceability
- benchmarking of scale, growth, and profitability
- public-event checks

The universe is a portfolio research sample, not an exhaustive market map.

## 3. Evidence Hierarchy

Priority order:
1. official annual / year-end reports
2. official investor-relations presentations
3. official company capability pages
4. official corporate-event / takeover announcements
5. BCG public material for M&A methodology and market context

No unsourced financial input should be added.

## 4. Normalization

Revenue stays in local reporting currency.

Cross-company scale is measured primarily using employee / professional count, avoiding arbitrary FX conversion.

Operating profitability uses each company's disclosed metric:
- EBITDA margin
- adjusted EBITDA margin
- EBITA / adjusted EBITA margin
- adjusted EBIT margin
- EBIT margin

The metric type is retained explicitly because these measures are not perfectly interchangeable.

## 5. Scoring

Seven dimensions are scored from 1 to 5 and weighted to a 100-point composite:
- AI & Data Capability — 25%
- Strategic Business Adjacency — 20%
- Geographic Fit — 15%
- Scale Fit — 15%
- Growth Quality — 7.5%
- Profitability Quality — 7.5%
- Deal Availability / Execution — 10%

Scale, growth, and profitability scores are formula-driven.
AI capability, adjacency, geography, and availability are analyst judgments supported by documented public evidence.

## 6. Shortlisting

Pilot shortlist condition:
- composite score >= 85
- availability score >= 3

A live transaction can therefore remove an otherwise strategically attractive candidate.

## 7. Commercial Due Diligence

For the priority targets, the project develops outside-in hypotheses across:
- market / demand durability
- strategic fit
- capability differentiation
- customer concentration
- organic vs acquisition-led growth
- talent dependency
- cross-sell synergies
- integration complexity

These are questions to validate, not conclusions presented as facts.

## 8. AI Workflow

The automated workflow separates:
- source queue creation
- evidence extraction
- structured normalization
- scoring
- CDD question generation
- executive communication

Python handles deterministic scoring and prompt generation.
Claude Code can be used for source-grounded profiling and memo generation.
Human review is mandatory before any final output is treated as reliable.
