---
description: "How every system requirement in this tree is verified — black-box bench runs on the assembled shooter, two inspections, a demonstration, and a review."
---

# System Verification Measures

Each measure here verifies a system requirement, and only a system requirement: it
drives the assembled shooter and observes what comes out of it. The firmware's own
obligations are measured one level down, in `../05-software-tests/`, and no measure
in this document links to a software requirement — a system requirement is
qualified at system level, never by a test of the code that helps satisfy it.

Each measure names the requirements it verifies and carries a `version:`, so a
result recorded against it can pin the revision it was produced from. Five of the
nine are automated (CTRF results in `../../test-results/`); four are manual and
their results live in `../../reviews/`.

## Bench measures

### SYT-001: Deployment timing at 40 m

```reqmd
status: approved
owner: Test & Verification
verify: Test
measure-type: bench-test
disposition: implemented
version: 1
trace: [system/SYS-001~2]
```

Fire the shooters into a 40 m target array at -5 °C, 23 °C, and 45 °C, and assert
every shot reaches full-line tension at 250 ms or less from the trigger.

*Rationale:* The clock runs from the trigger to the line, so a slow cartridge, a
slow valve, and a slow controller all land on the same number — which is the point
of a system-level measure. The pressure the regulator holds, the loop period it
holds it in, and its cold start are the firmware's own obligations, measured on
the regulator rig by SWT-001.

### SYT-002: Static load hold

```reqmd
status: approved
owner: Test & Verification
verify: Test
measure-type: bench-test
disposition: implemented
version: 1
trace: [system/SYS-002]
```

Attach to concrete, structural steel, and glass coupons; apply 40 kg for 60 s
and assert no slip and no detachment.

### SYT-003: Retraction under 20 kg load

```reqmd
status: approved
owner: Test & Verification
verify: Test
measure-type: bench-test
disposition: implemented
version: 1
variant: [Mark I]
trace: [system/SYS-003]
```

Retract a 20 kg load over 10 m on a Mark I assembly and assert the line speed
never falls below 4.0 m/s for the length of the run.

*Rationale:* 4.0 m/s is SYS-003's floor for every model, and this is the Mark I
run that demonstrates it. The 4.5 m/s profile the firmware drives, its 120 ms
ramp, and its ± 0.2 m/s hold band are SW-003's obligations and SWT-003's
measurement; this run only asks whether the line carries the load fast enough.

### SYT-007: Mark II retraction under 20 kg load

```reqmd
status: approved
owner: Test & Verification
verify: Test
measure-type: bench-test
disposition: implemented
version: 1
variant: [Mark II]
trace: [system/SYS-003, system/SYS-006]
```

Run the SYT-003 rig on a Mark II assembly and assert the line speed never falls
below 5.5 m/s and that 10 m is covered in 2 s or less.

*Rationale:* The Mark II has its own speed requirement (SYS-006) on top of the
all-model floor (SYS-003), so one run covers both. The firmware profile behind it
is SW-005 and is measured by SWT-005.

### SYT-009: Tension clamp and cut release

```reqmd
status: approved
owner: Test & Verification
verify: Test
measure-type: bench-test
disposition: implemented
version: 1
trace: [system/SYS-008]
```

Pull a line against a load cell until the tension clamp engages and assert it
holds 45 kg equivalent ± 3 kg; command a cut and assert the clamp force is gone
within 5 ms of the command.

*Rationale:* The clamp hold and the release deadline were asserted inside the
static-load and retraction runs before they were split into SYS-008, so this is
the run that now measures them. The instrument is a load cell on the line, which
is the wearer's side of the shooter: what is measured is the force the product
pulls back with, not the command that produces it. The firmware's cap and its cut
latency are SW-002 and SW-006, measured by SWT-002 and SWT-006.

## Manual measures

### SYT-004: Mass and silhouette inspection

```reqmd
status: approved
owner: Test & Verification
verify: Inspection
measure-type: inspection
disposition: implemented
version: 1
trace: [system/SYS-004, system/SYS-010]
```

Weigh each shooter loaded on a calibrated scale and assert 1.2 kg or less;
inspect the worn assembly against the suit silhouette gauge in the four worn
orientations SYS-010 names and assert nothing protrudes more than 15 mm.

### SYT-005: One-handed reload demonstration

```reqmd
status: approved
owner: Test & Verification
verify: Demonstration
measure-type: demonstration
disposition: implemented
version: 1
trace: [system/SYS-005]
```

Under motion at 3 m/s on the training rig, the wearer swaps a cartridge
one-handed with no tool; three consecutive swap times are recorded and each must
be 3 s or less.

### SYT-006: Over-pressure containment review

```reqmd
status: approved
owner: Test & Verification
verify: Review
measure-type: review
disposition: implemented
version: 1
trace: [system/SYS-009]
```

Review the containment path against the fault tree for a blocked nozzle: the
cartridge valve, the pressure boundary around it, the latch, and the path that
clears the latch. Assert the numbers SYS-009 states: the valve trips above
55 bar, a reading unchanged for 100 ms counts as a stuck sensor and latches the
same fault, and nothing but a cartridge reinsert clears the latch. The overshoot
margin above the trip point is recorded as an observation, not as a criterion.

*Rationale:* The containment is reviewed rather than injected: an over-pressure
cannot be reproduced safely on the bench, so the review walks the fault tree and
the hardware boundary. The firmware's share — which condition closes the valve,
and how the latch behaves — is SW-004 and is reviewed by SWT-004. Version 1 is
this review at system level; it grew out of a single review that covered both
levels, which is the split it now records.

### SYT-008: Mark I pressure relief inspection

```reqmd
status: approved
owner: Test & Verification
verify: Inspection
measure-type: inspection
disposition: implemented
version: 1
variant: [Mark I]
trace: [system/SYS-007]
```

Inspect a Mark I shooter with a full cartridge: operate the relief valve by hand
without tools, time the dump to ambient, assert it finishes in 2 s or less, and
confirm the valve reseals after the cycle.
