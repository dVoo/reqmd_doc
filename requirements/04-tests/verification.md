---
description: "How every system and software requirement in this tree is verified — automated bench runs, two inspections, a demonstration, and a design review."
---

# Verification Measures

Each measure names the requirements it verifies and carries a `version:`, so a
result recorded against it can pin the revision it was produced from. Five
measures are automated (CTRF results in `../../test-results/`); four are manual
and their results live in `../../reviews/`.

## Bench measures

### TST-001: Deployment timing at 40 m

```reqmd
status: approved
owner: Test & Verification
verify: Test
measure-type: bench-test
disposition: implemented
version: 1
trace: [system/SYS-001~2, software/SW-001~3]
```

Fire the shooters into a 40 m target array at -5 °C, 23 °C, and 45 °C; record
time from trigger to full-line tension and assert every shot is at or under
250 ms. On the same shots, log the regulator chamber pressure, its control loop
period, and its time from cold to target pressure, and assert 40 bar ± 2 bar, a
loop period of 10 ms or less, and a cold start of 180 ms or less.

### TST-002: Static load hold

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

### TST-003: Retraction under 20 kg load

```reqmd
status: approved
owner: Test & Verification
verify: Test
measure-type: bench-test
disposition: implemented
version: 1
variant: [Mark I]
trace: [system/SYS-003, software/SW-003]
```

Retract a 20 kg load over 10 m on a Mark I assembly and assert the line speed
never falls below 4.0 m/s, that the firmware profile reaches 4.5 m/s ± 0.2 m/s
within 120 ms, and that speed stays within ± 0.2 m/s of 4.5 m/s from the end of
the ramp to the end of the 10 m run.

### TST-007: Mark II retraction under 20 kg load

```reqmd
status: approved
owner: Test & Verification
verify: Test
measure-type: bench-test
disposition: implemented
version: 1
variant: [Mark II]
trace: [system/SYS-003, system/SYS-006, software/SW-005]
```

Run the TST-003 rig on a Mark II assembly and assert the line speed never falls
below 5.5 m/s, that 10 m is covered in 2 s or less, and that the firmware
profile settles at 5.5 m/s ± 0.2 m/s within 150 ms and stays within ± 0.2 m/s of
5.5 m/s from the end of the ramp to the end of the run.

### TST-009: Tension clamp and cut release

```reqmd
status: approved
owner: Test & Verification
verify: Test
measure-type: bench-test
disposition: implemented
version: 1
trace: [system/SYS-008, software/SW-002, software/SW-006]
```

Pull a line against a load cell until the tension clamp engages and assert it
holds 45 kg equivalent ± 3 kg; command a cut and assert the clamp torque drops
within 5 ms of the command.

*Rationale:* The clamp hold and the release deadline were asserted inside the
static-load and retraction runs before they were split into SYS-008, so this is
the run that now measures them.

## Manual measures

### TST-004: Mass and silhouette inspection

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

### TST-005: One-handed reload demonstration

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

### TST-006: Pressure regulator failsafe review

```reqmd
status: approved
owner: Test & Verification
verify: Review
measure-type: review
disposition: implemented
version: 2
trace: [system/SYS-009, software/SW-001~3, software/SW-004]
```

Review the regulator control loop and the SW-004 interlock against the fault tree
for a blocked nozzle, and assert the numbers SYS-009 states: the valve trips
above 55 bar, a reading unchanged for 100 ms counts as a stuck sensor and
latches the same fault, and nothing but a cartridge reinsert clears the latch.
The overshoot margin above the trip point is recorded as an observation, not as
a criterion.

*Rationale:* Version 2 adds the SW-004 interlock to the review scope after it was
split out of the regulator requirement, and points the system parent at SYS-009,
the containment obligation the review actually checks.

### TST-008: Mark I pressure relief inspection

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
