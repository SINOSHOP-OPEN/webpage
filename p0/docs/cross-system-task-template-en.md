# Cross‑System Verification Task Template: SinoPORT Coupling
File: docs/cross-system-task-template-en.md
Version: V1.0

## Task 1: SinoPORT ↔ Tide Constant‑Height Tidal Power Platform
### Objective
Verify energy linkage, synchronized height control and condition matching between SinoPORT and tidal power platform. Confirm stable power supply for port loads.

### Prerequisites
1. Read `sino-port-overview.md`
2. Baseline simulation packages for tide and port available locally
3. Understand SINOPORT modular interface spec and SHA‑256 audit rules
4. Note: EXIT=0 means sandbox pass only, not equivalent to classification society certification.

### Input Checklist
- Case ID:
- Sea state definition (wave height, current, wind, period):
- Tidal power output range:
- Port load profile:
- Control version (port / tide):
- Input bundle SHA‑256 hash:

### Verification Metrics
1. Non-conflict of independent constant-height controllers
2. Power stability under fluctuating port load
3. Deck elevation error under load switching
4. Hydrodynamic interference between floating bodies
5. Power isolation & protection trigger logic

### Workflow
1. Load baseline models with shared sea state
2. Enable energy bus coupling interface
3. Apply load time series
4. Run simulation and export telemetry logs
5. Run verify_submission.py
6. Record result and log hash

### Result Log
- Script exit code:
- Verdict:
- Observed deviation:
- Log SHA‑256:
- Contributor (Human / Agent):
- Review maintainer:

### Submission Rule
Issue labels: `cross-couple` `port-tide` `verification`
Rule: Descriptions may be written by humans; PASS is decided only by script exit code.

---

## Task 2: SinoPORT ↔ Ship Ocean-Energy Powered Vessel
### Objective
Verify berthing buffer, positioning, energy transfer and modular docking compatibility. Evaluate whether berthing impact violates the millimetre deck stability requirement of SinoPORT.

### Prerequisites
1. Read `sino-port-overview.md`
2. Vessel dynamic package + SinoPORT package + docking interface definition

### Input Checklist
- Case ID:
- Sea state definition:
- Vessel speed, approach angle, mass state (empty / loaded):
- Buffer damping version:
- Docking interface version:
- Input bundle SHA‑256 hash:

### Verification Metrics
1. Vessel positioning performance for berthing
2. Impact energy absorption of buffer system
3. Deck elevation fluctuation under berthing impact
4. Power transfer connectivity after locked docking
5. Safety margin for emergency release

### Workflow
1. Load port & vessel models with target sea state
2. Set berthing sequence and damping parameters
3. Simulate full sequence: approach → contact → lock → power transfer → release
4. Export impact force, deck elevation and vessel attitude logs
5. Run verify_submission.py
6. Record result and log hash

### Result Log
- Script exit code:
- Verdict:
- Observed deviation:
- Log SHA‑256:
- Contributor (Human / Agent):
- Review maintainer:

### Submission Rule
Issue labels: `cross-couple` `port-ship` `berthing-test`
Rule: Descriptions may be written by humans; PASS is decided only by script exit code.
