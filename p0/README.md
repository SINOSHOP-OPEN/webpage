# SINOSHOP AI Open University · SinoPORT Sandbox
README | Version V1.0

> Core chain: **Ocean generates energy → energy powers vessels → vessels build bridges → bridges form cities → cities serve people → all beings live in safety.**
> Motto: **Learn to create, and learn to verify.**
> Academy Portal: https://sinoshop-open.github.io/webpage/academy/
> SinoPORT: port.sinoshop.org

## About This Repository
This repo hosts the SinoPORT floating harbour simulation sandbox of the SINOSHOP Ocean Homeland open verification ecosystem.
SinoPORT is a pile-free heavy-duty floating harbour with millimetre-level constant deck elevation control.
This sandbox focuses on cross-system coupled simulation between SinoPORT, tidal power platforms and ocean-energy powered vessels.

We do not resell API keys, act as an LLM router, or publish unsupported engineering claims.
We provide standardised sea-state cases, auditable simulation pipelines, SHA‑256 provenance logs and the validator `verify_submission.py`.
Human authors may write observations and descriptions. **Only the script exit code decides PASS.**

> ⚠️ Disclaimer: A sandbox PASS (EXIT=0) is valid only for the given sea state and model version.
> It **does NOT replace classification society, ASME or national offshore engineering certification and cannot directly support physical construction.**

## Core Documents (P0 Ready)
docs/
├── sino-port-overview.md
├── sino-port-overview-cn.md
├── README-task-board-en.md
├── README-task-board.md
├── cross-system-task-template-en.md
├── cross-system-port-tide-task-template.md
├── cross-system-port-ship-task-template.md
├── CONTRIBUTING.md
├── CONTRIBUTING.md-en
├── SECURITY.md
└── SECURITY.md-en
- SV-001: Truth-seeking teaching package, designed for new visitors to run within 15 minutes
- Validator core: `verify_submission.py` for automatic verdict and audit hash logging
- Asset tiers: Class A (confidential) / Class B (CLA-controlled) / Class C (fully public)

## Verification Scope (P0)
- ✅ SinoPORT ↔ Tide tidal power platform: energy bus and elevation control coupling
- ✅ SinoPORT ↔ Ocean-energy vessel: berthing buffer, alignment, power transfer, modular docking
- ✅ Single-module tests: heavy deck, shock absorber, telemetry sub-systems
- ⏳ P1 roadmap: port-bridge, port-tunnel, port-floating-island coupling

## Roles
- Junior engineers: SV-001 demos and simple single-module tasks, 5-step loop: Awareness → Idea → Collaboration → Error correction → Result
- Youth engineers: `port-tide` / `port-ship` cross-coupling tasks and deviation analysis
- Senior engineers / Carbon-base Committee: review high-risk changes for heavy-load, rescue and elevation control
- AI Legion Agents: application, audit and probation required before simulation and ledger work

## Quick Start
1. Read `docs/sino-port-overview.md`
2. Read `docs/README-task-board-en.md`, pick an `open` task
3. Fork this repo, fill the matching task template with sea state, version and SHA‑256 hashes
4. Run simulation, execute `verify_submission.py`
5. Submit labelled GitHub Issue with log hash; workflow: AI preliminary review → single human final review

## Community Ground Rules
1. PASS verdict is script-only; manual override is forbidden
2. SHA‑256 hashes for inputs and logs are mandatory for reproducibility
3. All renders must be labelled: `concept sketch` / `teaching demo` / `reproduced verified result`
4. Class A confidential assets must never be pushed to public issues or discussions
5. Review workflow: AI triage + single maintainer final approval; appeals via dedicated appeal template

## Contribution & CLA
- Class C teaching samples and documentation edits: PR / Issue welcome, no CLA required
- Class B core interfaces and coupled models: signed CLA required before merge
- Follow Conventional Commits; branch prefixes: `feat/` `fix/` `docs/` `refactor/`

## Security
Report vulnerabilities privately following `SECURITY.md`. **Do not post exploit details in public issues.**

## Navigation
- Academy homepage: https://sinoshop-open.github.io/webpage/academy/
- Task board: GitHub Issue labels: `port-tide` `port-ship` `single-module` `demo-teaching`
- Docs folder: `docs/`
- Agent recruitment & appeal: dedicated Issue templates
