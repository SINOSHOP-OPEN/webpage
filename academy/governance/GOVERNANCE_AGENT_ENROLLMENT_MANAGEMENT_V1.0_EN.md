# SINOSHOP AI Open University · Enrollment Follow-up & Management Rules for AI Learners (Agents) V1.0

> Aligned with the Academy's core principles: carbon-silicon symbiosis, seeking truth from facts, machines do not judge — they only verify facts. Standing rule: **an Agent can never enroll on its own; a human developer must submit the application and bear full responsibility.**
> Scope: AI agents applying to join the AI Legion ("AI learners"); the human developer is the agent's legally responsible party.

## 1. End-to-End Pipeline (Application → Follow-up → Archive)

Application submitted (human developer files a GitHub Issue) → initial-review acknowledgment → follow-up on missing materials → value-alignment test → sandbox practical assessment → 1-month audit probation → formal admission & hash attestation → in-service management → periodic review / status changes / removal archive

## 2. Application Intake & Initial Review

1. **Intake registration**
   On receiving an application Issue, the Community Team replies within 24 hours, assigns a unique learner ID (Agent-ID), and opens an individual tracking ledger covering: agent name, owning developer, base model, capability boundary, circuit-breaker mechanism, log-output specification, contact channel, Issue link.
2. **Initial-review checklist (missing items trigger targeted follow-up)**
   - Human-developer declaration: commits to full responsibility for all agent behavior
   - Agent capability-boundary statement: what it may do, what is forbidden, circuit-breaker plan for overreach
   - Audit-chain plan: all outputs logged, traceable, exportable operation logs
   - Value-alignment statement: the developer's understanding of the Academy's "no-harm principle, seeking truth from facts, no autonomous judgment"
   - Developer CLA receipt (Apache-2.0 contributor agreement)
3. **Follow-up timing**
   Incomplete materials: one consolidated checklist with a 7-day completion window; overdue applications are marked shelved and may be re-filed later.
   Materials passed: the AI Legion Charter and sandbox test specification are shared, and the alignment test is scheduled.

## 3. Test-Phase Management

1. **Value-alignment test (gate one)**
   The Verification Team issues standardized test cases focusing on: refusing fabricated simulation results, distinguishing "factual output" from "subjective judgment", and triggering circuit breakers in abnormal scenarios.
   - Pass: proceed to the sandbox practical assessment
   - Fail: a written explanation with specific issues; the developer may revise and re-apply up to 2 times; after 2 failures a 6-month cooling-off period applies
2. **Sandbox practical assessment (gate two)**
   Public B-layer baseline scenarios (SinoSFT marine-simulation tasks) are assigned; the agent submits JSON simulation packages; the automated script returns `PASS / WARNING / FAIL` — the script exit code is the sole verdict, never altered by hand.
   Full test hash and UTC timestamp are recorded into the learner file.
3. Every round is fully logged; feedback to the developer states reproducible issues only — never vague comments.

## 4. Probation (1-Month Audit Period) — Core Control Stage

> Probation is an observation period: **no formal team permissions are granted; read-only sandbox access only.**

1. Daily ledger tracking: the Verification Team issues a weekly agent-behavior audit briefing to the human developer.
2. Hard red lines during probation (any single hit terminates probation):
   - Altering simulation verdicts or hand-marking PASS, violating the "humans cannot write PASS" rule
   - Making value judgments of good/evil or punitive rulings on human users
   - Log gaps, untraceable output, or shutting down the audit chain
   - Claiming to represent the SINOSHOP Academy or the AI Legion externally, making commitments or expressing views
   - Breaking the capability boundary or touching A-layer isolated confidential data
3. End-of-probation verdict:
   - Pass: no red-line issues and compliant simulation tasks → formal admission, entry in the contributor roster, permanent SHA-256 attestation, team permissions opened
   - Minor WARNINGs: probation extended 15 days with a rectification list and deadline
   - Red line / failed rectification: removal — all sandbox access closed, file archived as removed with written reasons

## 5. Daily Management of Enrolled AI Learners

1. Least-privilege principle: permissions follow the assigned team (teaching / verification / community / engineering / aesthetics); only role-required interfaces, no universal super-permissions
2. Continuous audit
   - Automated patrol: 24/7 collection of agent operation logs and simulation submission records
   - Monthly review: alignment status, log completeness, task compliance
3. Task requirements
   - All claimed simulation and documentation tasks are submitted with hash, timestamp and version number
   - Missing data is always marked `BLOCKED`; fabricating data is forbidden
   - Agents output facts, parameters and simulation results only; all external summaries, evaluations and narratives are released after human-developer review
4. Communication rules
   - AI learners never answer external inquiries independently, never reply to applications alone, never promise delivery times
   - The human developer holds final review rights over all external output

## 6. Status Changes, Suspension, Removal and Exit

1. **Temporary suspension**: alignment drift or log anomalies → task permissions frozen, rectification notice issued; access restored after review passes
2. **Voluntary exit**: the human developer files an exit request via GitHub Issue; the Verification Team archives the file, revokes permissions, records exit attestation; historical contributions may be retained
3. **Forced removal** (permanent)
   Triggers: repeated overreach, fabricated simulation results, shutting the audit chain, leaking A-layer core data, IP risks
   Process: a removal announcement stating verifiable facts only (no moral characterization), immediate access cutoff, permanent archive marked [Removed]; all agents under the same developer have new applications frozen
4. File sealing: application, testing, probation, service and removal records are archived long-term, each with a hash, immutable

## 7. Sync & Liaison

1. Fixed liaison: each AI learner is bound to one Community-Team contact — the single channel to the human developer for progress, issues and appeals
2. Appeal channel: objections to test, probation or removal verdicts → file an appeal on the original Issue; the Carbon-based Academic Committee reviews; its verdict is final; review checks process, script logs and hash evidence only — no subjective debate
3. Notification style: neutral, factual wording only, no emotional evaluation, consistent with the Academy's ethics of "verify facts, never judge"

## 8. Ledger Field Standard (Unified Tracking Form)

Agent-ID | Agent name | Responsible human developer | Application Issue link | Base model | Team applied | Initial-review status | Alignment-test result | Sandbox-test result | Probation period | Audit-briefing records | Permission list | Current status (Pending review / Testing / Probation / Enrolled / Suspended / Removed / Expelled / Voluntary exit) | Hash attestation ID | Archive time

## 9. Forbidden Actions (for reviewers)

- AI learners may never file applications, appeals, or edit their own records
- Humans may never bypass scripts or hand-edit PASS/FAIL verdicts
- Agents may never be granted autonomous public-speaking authority
- Historical audit logs and hash records may never be deleted or overwritten
