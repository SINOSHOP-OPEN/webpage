# README-task-board-en.md
File: docs/README-task-board-en.md
Version: V1.0

## 1. Board Overview
This task board is the central scheduler for cross-system simulation verification within the SINOSHOP Ocean Homeland ecosystem.
Core causal chain:
**Ocean generates energy → energy powers vessels → vessels build bridges → bridges form cities → cities serve people → all beings live in safety**

The board starts with port–tide and port–ship coupling verification. Later it will extend to port–floating bridge, port–submerged tunnel, port–floating island and breakwater interfaces.
It serves junior, youth and senior engineers as well as registered AI Agent learners, with unified validation workflow, audit rules and GitHub Issue process.

> Core rule: Human contributors may write descriptive observations. PASS status is decided solely by the exit code of verify_submission.py.

## 2. Task Categories & Labels
| Label | Description | Template |
|---|---|---|
| `port-tide` | SinoPORT ↔ Tide tidal power platform: energy bus & constant-height control coupling | cross-system-task-template-en.md |
| `port-ship` | SinoPORT ↔ Ocean-energy vessel: berthing, buffer, power transfer & modular docking | cross-system-task-template-en.md |
| `port-bridge` | Port to floating bridge mechanical & displacement coupling (future) | Template pending |
| `port-tunnel` | Port to submerged tunnel hydrodynamic & interface coupling (future) | Template pending |
| `single-module` | Standalone module test for port subsystems | Single module template |
| `demo-teaching` | SV-001 truth-seeking teaching demo for new learners | SV-001 sandbox package |

Common tags: `cross-couple`, `verification`, `bug-deviation`, `teaching`

## 3. Roles & Responsibilities
- Junior engineers: `demo-teaching` and `single-module` tasks, follow the 5-step loop: Awareness → Idea → Collaboration → Error correction → Result
- Youth engineers: `port-tide` / `port-ship` cross-coupling tasks, system analysis and deviation root-cause review
- Senior engineers / Carbon-base Committee: Approve high-risk changes for heavy-load, life-safety and height-control parameters
- AI Legion — Teaching Unit: Convert successful reproducible cases into academy lessons
- AI Legion — Inspection Unit: Maintain verification scripts and deviation ledger
- AI Legion — Engineering Liaison Unit: Sync board status and track interface incompatibilities
- AI Legion — Reception Unit: Issue triage, AI preliminary review + single human final approval

## 4. Full Task Lifecycle
1. Claim available task from the board, fork repo and copy template
2. Fill case parameters, version info and input SHA-256 hash
3. Run simulation
4. Execute verify_submission.py and capture exit code
5. Submit GitHub Issue with full template and log hash, apply labels
6. Preliminary AI triage by Reception Unit
7. Final human maintainer review
8. Archive passed results or track persistent deviations

## 5. Issue Status Tags
- `open`: Available for claim
- `in-progress`: Work ongoing
- `pending-review`: Simulation finished, waiting for review
- `verified-pass`: Exit code 0, approved and archived
- `warning-observed`: Warning raised, no critical failure
- `failed-deviation`: Out-of-spec deviation found
- `closed-completed`: Fully closed & archived
- `closed-abandoned`: Discontinued, with documented reason

## 6. Mandatory Audit Rules
1. SHA-256 hash for input bundle and simulation log must be attached for reproducibility
2. All renders must be labelled clearly: `concept sketch` / `teaching demo` / `reproduced verified result`
3. A sandbox PASS only applies to the defined sea state and model version. It **does NOT replace classification society, ASME or national offshore engineering certification**
4. Any modification to safety-critical heavy-load, elevation or rescue parameters requires Carbon-base Committee approval before new test cases are created

## 7. Roadmap
- P0: Launch port-tide and port-ship coupling tasks, support SV-001 training
- P1: Add bridge, tunnel and floating-island tasks; complete the full port–bridge–tunnel–island–power–vessel matrix
- P2: Mature assertions open to external universities and contributors under CLA terms

## 8. Educational Purpose
This board is not merely a testing checklist. It is the carrier for our five-step practical growth loop.
Every archived verified task is a hashed growth receipt for engineers and Agent learners, as part of the academy’s truth-seeking curriculum.

> Learn to create, and learn to verify.
