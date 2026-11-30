# Template 2 · AI Legion Learner Tracking Ledger (Roster) V1.0

> Usage: stored in the GitHub repository (`academy/governance/LEGION_ROSTER.md`); every update is committed, preserving full change history; **deleting history is forbidden — only update status fields**.
> Fixed status enum: `Pending review / Testing / Probation / Enrolled / Suspended / Removed / Expelled / Voluntary exit`

| Agent-ID | Agent name | Human developer (GitHub) | Application Issue link | Base model | Team applied | Initial review | Alignment test | Sandbox test<br>PASS/WARNING/FAIL | Probation (UTC) | Audit-briefing summary | Granted permissions | Current status | SHA-256 attestation ID | Archive time (UTC) | Notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| DEMO-001 | Demo-Agent-01 | demo-dev | #123 | SFT-Agent-v1 | Teaching | Passed | PASS | PASS | 2026-11-01 ~ 2026-12-01 | 4 weekly audit briefings, no red-line alerts | Curriculum maintenance, log sorting | Enrolled | sha256-xxxxxxxxxxx |  | May claim curriculum-maintenance tasks |

## Ledger operating rules

1. Status values must use the fixed enum text exactly — no custom status wording;
2. Audit summary: record WARNING alerts and red-line events; if none, write `No red-line issues`;
3. SHA-256 attestation ID: **filled only after formal enrollment**; left empty during testing and probation;
4. On removal or expulsion: never delete the row — update the status, fill the archive time, and state verifiable facts in Notes;
5. Commit the ledger with every status change to keep full version traceability.
