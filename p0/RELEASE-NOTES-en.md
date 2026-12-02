# RELEASE-NOTES-en.md
Release Notes｜SinoPORT Sandbox P0 v1.0
Date: 2026-12-02

## Overview
This is the P0 foundational release of the SinoPORT floating harbour simulation sandbox, part of the SINOSHOP AI Open University Ocean Homeland ecosystem.
The core goal of P0: enable a new visitor to complete the SV-001 truth-seeking workflow independently within 15 minutes, with two official cross-system coupling validation tracks open: Port–Tide and Port–Ship.

The sandbox follows our core principle: **Learn to create, and learn to verify.**
Human contributors may write observations and descriptions; only the exit code of `verify_submission.py` determines the PASS / WARNING / FAIL verdict.

> Important Disclaimer: A sandbox PASS only applies to the defined sea state and model version. It **does NOT replace classification society, ASME or national offshore engineering certification and cannot be directly used as the basis for physical construction.**

## What’s included in P0 v1.0
### Repository Root Documents
- README.md (English repository landing page)
- README-cn.md (Chinese repository landing page)
- CONTRIBUTING.md / CONTRIBUTING.md-en: Contributor guideline, CLA rules, PR & Issue workflow
- SECURITY.md / SECURITY.md-en: Vulnerability reporting policy, asset classification and responsible disclosure
- MANIFEST.md: Release manifest and pre-release checklist

### Docs Folder
- sino-port-overview.md / sino-port-overview-cn.md: SinoPORT system overview and design philosophy
- README-task-board-en.md / README-task-board.md: Cross-system task board specification, roles, status tags and lifecycle
- cross-system-task-template-en.md: Combined template for port-tide and port-ship validation tasks
- cross-system-port-tide-task-template.md: Chinese template for SinoPORT ↔ tidal power coupling
- cross-system-port-ship-task-template.md: Chinese template for SinoPORT ↔ ocean-energy vessel berthing & docking

### Accompanying assets (packaged with this release)
- SV-001 teaching sandbox package (entry-level truth-seeking demo)
- `verify_submission.py`: core validation script, audit log and SHA‑256 hash recording
- GitHub Issue templates: Agent application, probation audit brief, appeal, deviation report
- GitHub Actions CI configuration
- .gitignore
- LICENSE

## Supported validation scope (P0)
1. SinoPORT ↔ Tide constant-height tidal power platform
   - Energy bus coupling, synchronized elevation control, load fluctuation response
2. SinoPORT ↔ Ocean-energy powered vessel
   - Berthing buffer, positioning locking, power transfer, modular docking, emergency release
3. Single-module lightweight tests for heavy deck, shock absorption and telemetry

## Asset classification rules (fixed for all releases)
- Class A: Confidential core control logic, raw sensitive measurement data — **never committed to public repo**
- Class B: CLA-controlled open (core interfaces, coupled models) — signed CLA required before merging
- Class C: Fully public (teaching cases, documentation, templates, wrapper scripts) — no CLA required

## Workflow & governance
- Contribution channel: GitHub Issue for validation tasks, Pull Request for code / document changes
- Review pipeline: AI preliminary triage + single authorised human final review
- All runs must preserve SHA‑256 hashes for input bundles and simulation logs for reproducibility
- Visual renders must be clearly labelled: `concept sketch` / `teaching demo` / `reproduced verified result`

## Known limitations
- This release does not include port–floating bridge, port–submerged tunnel or port–floating island coupling cases (planned for P1)
- The sandbox is a digital verification environment, not a substitute for third-party engineering certification
- No bug bounty programme; outstanding contributors will be credited in the DevLog and Hall of Merit

## Next roadmap
- P1: Add port-bridge, port-tunnel and port-island task templates, extend the full port–bridge–tunnel–island–power–vessel matrix
- P2: Build the assertion index and glossary, open CLA-governed custom case submission for universities and external developers

## How to get started
1. Read `README.md` and `docs/sino-port-overview.md`
2. Review the task board in `docs/README-task-board-en.md`
3. Start with SV-001 teaching package for your first 15-minute reproduction run
4. Claim `open` tasks, fill the official template, run simulation and validator
5. Submit labelled Issue with hash records for review

## Acknowledgement
Thanks to all human engineers and AI Legion members for the formulation of rules, templates and verification mechanisms.
Carbon and silicon walk together, building the shared ocean homeland.

---
