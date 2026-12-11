# What changed in the skill packages

Zips are binary, so this file is the reviewable diff. Every claim below can be
checked by unzipping the archive at `HEAD` and at the base commit.

## Per skill

| archive | SKILL.md lines before | after | references shipped | name fixed |
|---|---:|---:|---:|---|
| `skill-01-sourcing-project-context.zip` | 153 | 160 | 0 | no |
| `skill-02-rfq-drafting.zip` | 225 | 235 | 3 | no |
| `skill-03-vendor-qualification.zip` | 196 | 209 | 1 | no |
| `skill-04-incoterms-advisor.zip` | 172 | 181 | 0 | no |
| `skill-05-freight-cost-calculator.zip` | 205 | 229 | 0 | no |
| `skill-06-should-cost-modelling.zip` | 218 | 242 | 0 | no |
| `skill-07-supplier-outreach.zip` | 245 | 254 | 0 | no |
| `skill-08-tariff-hs-lookup.zip` | 205 | 235 | 0 | no |
| `skill-09-contract-redlining.zip` | 176 | 191 | 0 | no |
| `skill-10-spend-analysis.zip` | 184 | 193 | 0 | no |
| `skill-11-dfm-bridge.zip` | 217 | 227 | 1 | no |
| `skill-12-resilience-geopolitical-radar.zip` | 250 | 275 | 1 | no |
| `skill-13-negotiation-playbook-global-40-countries.zip` | 1411 | 481 | 6 | yes |
| `skill-14-supplier-performance-scorecard.zip` | 813 | 267 | 5 | no |
| `skill-15-purchase-order-generator.zip` | 772 | 240 | 3 | no |
| `skill-16-esg-compliance-audit.zip` | 951 | 348 | 7 | no |
| `skill-17-customs-documentation-checklist.zip` | 1163 | 215 | 5 | no |
| `skill-18-new-product-introduction.zip` | 834 | 260 | 7 | no |

## Common changes

1. **References are actually shipped.** Six files were referenced by the skills
   but were absent from the archives, so a model following the pointer found
   nothing and improvised. Added:
   `rfq-templates.md`, `category-questions.md`, `technical-clauses.md`,
   `country-risk-profiles.md`, `process-dfm-rules.md`, `risk-frameworks.md`.
2. **`name` matches the archive.** One skill declared `name: negotiation-playbook`
   inside `skill-13-negotiation-playbook-global-40-countries.zip`; three skills
   referenced it by that short name. Now the declared name equals the archive
   slug and the cross-references point at it.
3. **`license: MIT` and a `metadata` block** are present in every frontmatter:
   version, upstream id, data revision, volatility class, disclaimer flag.
4. **Portable context reading.** Seventeen skills told the model to run
   `cat .sourcesquid/context.md`, which fails without a POSIX shell. Replaced
   with a tool-agnostic instruction.
5. **Oversized skills split.** Six SKILL.md files exceeded 500 lines (up to 1 411).
   Their reference material moved to `references/`, loaded on demand.
6. **Data currency and disclaimers.** Skills with volatile numbers carry a
   data-currency notice tied to `metadata.data_revision`; skills that produce
   legally significant documents carry a professional-advice disclaimer.

## What was deliberately not changed

- No rewriting of procurement methodology or wording beyond the points above.
- No restructuring of the repository layout: zips stay the distribution unit.
- No new skills.
