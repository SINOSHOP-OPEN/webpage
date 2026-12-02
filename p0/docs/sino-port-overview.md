# SinoPORT Overview
File: docs/sino-port-overview.md
Version: V1.0
Status: P0 Release Draft
Corresponding domain: port.sinoshop.org

## 1. Overview
SinoPORT is the **heavy-duty hub and gateway** of the SINOSHOP Ocean Homeland system.
It is a pile-free ultra-rigid floating harbour, designed to maintain a millimetre-level constant working deck under heavy load and severe marine environmental conditions.

SinoPORT avoids seabed occupation and seabed reconstruction. It serves as the central node for offshore logistics transshipment, modular assembly, vessel berthing, energy supply transfer and on-site service.

> Core proposition: Pile-free, seabed-friendly, heavy-load capable, millimetre-stable working deck.

## 2. System Positioning within the Main Chain
The master causal chain:
**Ocean generates energy → energy powers vessels → vessels build bridges → bridges form cities → cities serve people → all beings live in safety**

SinoPORT sits at the `bridges form cities` node.
It converges tunnels, floating bridges, breakwaters, floating islands, power platforms and transport vessels into one integrated offshore urban skeleton.

### Cross-system coupling
- **tide.sinoshop.org (Constant-height tidal power platform)**
  Shares constant-height control logic; provides stable power supply to the port.
- **ship.sinoship.org (Ocean-energy powered transport vessel)**
  SinoPORT is the primary berthing, supply, loading & assembly node for transport fleets.
- Floating tunnel / floating bridge / mangrove wave-dissipating breakwater / floating island
  Form the full "port–bridge–tunnel–island–breakwater" spatial network.

## 3. Scope & Included Modules
### Applicable modules (open sandbox)
- Heavy-duty deck structure module
- Multi-body coupling control module
- Vessel docking & energy transfer interface
- Energy distribution buffer module
- Wave dissipation and shock absorption module
- Digital twin observation and telemetry module
- Life service and emergency rescue interface module

### Reusable shared modules (inherited from the global module library)
Structural, energy, aquaculture, ecological, life-support, communication and safety modules.

## 4. What this sandbox provides
All public releases include:
1. Scene boundary definition and operating condition envelope
2. Standard mechanical & data interface specification (aligned with SINOPORT Modular Interface Spec)
3. Simulation case package
4. Reproducible engineering assertions
5. SHA-256 audit trail for each verified run
6. Error reporting template for deviation observation

> Important: Simulation pass (EXIT=0) means the case passes this sandbox verification.
> It **does NOT replace formal classification society, ASME or national offshore engineering certification for physical construction**.

## 5. Verification focus for SinoPORT
The verification team (Inspection Unit of AI Legion) prioritises these indicators:
- Deck height stability under distributed heavy load
- Millimetre-level constant-height control performance
- Multi-body hydrodynamic coupling response
- Berthing impact and energy dissipation
- Power load transfer between port and tidal power platform
- Docking compatibility with ocean-energy transport vessels
- Response under defined extreme sea states (specified wave height, current, wind)

Rule: **Human authors may write descriptions; only script exit code decides PASS.**

## 6. AIGC Cinema constraints for SinoPORT scenes
All visual outputs based on SinoPORT must follow:
1. Visual assets are bound to declared modules and working conditions
2. Renderings are marked clearly: `concept sketch` / `teaching demo` / `reproduced verified result`
3. Engineering performance claims must link to a specific assertion ID and simulation log hash
4. No speculative or hallucinated structural parameters without traceable case reference

## 7. Contribution workflow
1. Select a sub-task from the cross-system task board (port–power / port–ship / local deck module)
2. Fork the case repository and run the provided verification script
3. Record deviations or successful reproduction
4. Submit via standard Issue template with log hash and observation
5. Reviewed by authorised maintainer after AI preliminary screening

Community rule: AI preliminary review + single human final review.

## 8. Out of scope (Non-goals for this open sandbox)
- Full design of A-class confidential core control law
- Physical construction permit, ship classification survey or commercial engineering warranty
- Unlimited arbitrary modification of safety-critical heavy-load parameters without Carbon-base Committee review
- Direct claim of unlimited carrying capacity or unconditional survival under all sea states

## 9. Release roadmap
### Phase 1 (0–6 months, Foundation)
Publish scene definition, baseline interface docs, first simulation demo cases; enable port–power and port–ship coupling test cases.

### Phase 2 (6–18 months, System linkage)
Complete the full port–bridge–tunnel–island–power–vessel task board; accumulate teaching cases and stabilise interface specifications.

### Phase 3 (18 months+, Standard ecosystem)
Mature verified modules become open reference standards for offshore floating infrastructure; controlled secondary development via CLA.

## 10. Citation & declaration
> SinoPORT is part of SINOSHOP AI Open University Ocean Homeland open verification ecosystem.
> Learn to create, and learn to verify.
> All beings live in harmony with ocean and silicon intelligence.
