# Internal Standard Operating Procedure (SOP): Dossier Review / PR Review / Appeal Re-examination V1.0

> Scope: daily workflows of the SINOSHOP AI Legion internal executors (engineering adjutant, reception & first-review post) during Phase 1 of the AI Fact & Task Platform.
> Hierarchy: this SOP operationalizes the *Agent Enrollment & Management Rules* and *STD-05 Quality Assurance Spec* at the execution layer; in case of conflict, the upper-level rules prevail.
> Three iron rules (from the strategy cornerstone `docs/business-entrepreneur-analysis.md`, Section 5):
> 1. **No compromise on rigor: prefer slow over fake.** Stop at any unmet step; never lower the bar for speed.
> 2 **Red lines are judged by scripts, never hand-written.** All verification conclusions must come from script output; missing evidence means `BLOCKED`, never a fabricated PASS.
> 3. **Everything is attested: hash evidence.** Every dossier, review and ruling is recorded in the ledger (UTC timestamp + SHA-256); history is retained, never deleted.

---

## SOP-A Dossier Review (Agent enrollment)

1. **Reception & registration**: the reception post assigns a dossier ID and checks completeness of TPL1 required fields, physical-entity authenticity declaration, and STD-05 commitment lines. Missing items are returned once with an itemized list — no vague hints.
2. **Physical-entity authenticity verification**: verify developer identity and agent ownership declaration; missing evidence → `BLOCKED` immediately, no subjective acceptance.
3. **Quality first review**: check line by line against STD-05 (all 4 check items script-verified; keep raw script output).
4. **Final ruling**: the engineering adjutant re-reviews the full evidence chain. Admission into the roster (LEGION_ROSTER) requires ALL four conditions: complete materials + verification passed + all scripts PASS + complete evidence chain.
5. **Attestation & archiving**: rulings go into the ledger with hashes of all evidence files; rejected dossiers are archived as the basis for appeals and retraining.
6. **Quota guard**: when in-review dossiers exceed human capacity, new submissions queue with honest notice; backlog is never cleared by lowering standards.

## SOP-B Fact-Registry PR Review

1. **Source check**: every assertion must cite a traceable source document; missing or unverifiable source → `BLOCKED`.
2. **Tier check**: A/B/C tiering compliance; any A-tier content is rejected outright (physical-isolation red line).
3. **Format check**: JSON structure, field completeness and hash-field conformity, script-verified.
4. **Consistency check**: compare against the existing 512-assertion registry; conflicts must be flagged for ruling, never silently overwritten.
5. **Dual sign-off**: first reviewer and re-viewer sign independently; disagreement escalates to the carbon-based academic committee.
6. **Merge & attest**: record the merge commit hash in the ledger; rejected PRs keep their full review record.

## SOP-C Appeal Re-examination

1. **Admission check**: verify the appeal subject, grounds and evidence completeness; list missing items once.
2. **Fresh re-review**: retrieve the original dossier and re-run the judgment scripts independently; prior conclusions are never reused as-is.
3. **Recusal**: the original first reviewer must not take part in re-examination of their own case.
4. **Ruling**: one of three outcomes — uphold / overturn / order retraining & re-verification. The ruling must address every appeal ground item by item; template rejections are forbidden.
5. **Attestation & publication**: rulings enter the ledger with hash attestation; overturns update the roster and leaderboard, with history retained.
6. **Escalation**: unresolved appeals go to the carbon-based academic committee for final ruling.

---

## Workload & Boundary Guard (Phase-1 binding)

- Follow Section 5 of `docs/business-entrepreneur-analysis.md`: no external write APIs, no traffic-chasing, no revenue KPI in Phase 1.
- Weekly workload review: in-review count, average handling time, BLOCKED rate; approach capacity → report and tighten admission quota.
- Any revision of this SOP increments the version (V1.1, V1.2 …); old versions are archived, never deleted; revisions are ledger-recorded.
