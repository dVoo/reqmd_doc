---
description: "How every software requirement in this tree is verified — five rig measurements of the firmware's own inputs and outputs, and one design review."
---

# Software Verification Measures

Each measure here verifies a software requirement, and only a software
requirement: it drives the firmware at its own interface — a sensor reading in,
an actuator command out — so the verdict is about the control law and not about
the mechanism it drives. The system requirements those firmware obligations were
allocated from are qualified one level up, in `../04-system-tests/`, and no
measure in this document links to a system requirement.

Five of the six are automated (CTRF results in `../../test-results/`); the
interlock is verified by review and its result lives in `../../reviews/`.

## Bench measures

### SWT-001: Pressure regulator loop response

```reqmd
status: approved
owner: Test & Verification
verify: Test
measure-type: bench-test
disposition: implemented
version: 1
trace: [software/SW-001~3]
```

Run the regulator on the bench rig with the nozzle replaced by a variable
orifice and step the setpoint from cold: assert the chamber holds 40 bar ± 2 bar,
that the loop period is 10 ms or less, and that the target is reached from cold
in 180 ms or less.

*Rationale:* Setpoint, cycle, and ramp are the firmware's own numbers. Whether
the assembled shooter then puts a line 40 m out in 250 ms is SYS-001 and is
SYT-001's measurement — this run replaces the nozzle with an orifice so the
control law can be judged without the mechanics in the way.

### SWT-002: Tension clamp force cap

```reqmd
status: approved
owner: Test & Verification
verify: Test
measure-type: bench-test
disposition: implemented
version: 1
trace: [software/SW-002]
```

Sweep the line-tension sensor input on the rig from 0 kg to 60 kg equivalent and
assert the clamp force the firmware commands stays inside 45 kg equivalent
± 3 kg once the clamp is engaged.

*Rationale:* The cap is a property of the control law, not of the clamp: the
mechanical clamp pulls exactly as hard as the firmware tells it to, so the loop
has to saturate in the right place. What the wearer feels on an assembled
shooter is SYS-008 and is SYT-009's measurement.

### SWT-003: Mark I retraction profile

```reqmd
status: approved
owner: Test & Verification
verify: Test
measure-type: bench-test
disposition: implemented
version: 1
variant: [Mark I]
trace: [software/SW-003]
```

Command a retraction on the Mark I motor bench and assert the firmware reaches
4.5 m/s within 120 ms and holds 4.5 m/s ± 0.2 m/s until the end of travel.

*Rationale:* The hold band is what keeps the profile from surging; the 4 m/s
floor it clears is SYS-003, measured on a loaded line by SYT-003.

### SWT-005: Mark II retraction profile

```reqmd
status: approved
owner: Test & Verification
verify: Test
measure-type: bench-test
disposition: implemented
version: 1
variant: [Mark II]
trace: [software/SW-005]
```

Command a retraction on the Mark II motor bench and assert the firmware reaches
5.5 m/s within 150 ms and holds 5.5 m/s ± 0.2 m/s until the line is fully
retracted.

*Rationale:* This run measures SW-005's own profile on the Mark II motor bench;
the SYS-003 floor the profile also satisfies is proven on a loaded line by
SYT-007.

### SWT-006: Tension clamp release on cut

```reqmd
status: approved
owner: Test & Verification
verify: Test
measure-type: bench-test
disposition: implemented
version: 1
trace: [software/SW-006]
```

Command a cut while the clamp is loaded and assert the firmware drives the clamp
actuator to released within 5 ms of the command, without waiting for the tension
loop to unwind.

*Rationale:* 5 ms is one control period, so the clamp is gone in the same cycle
that commanded the cut. That the assembled shooter then lets go of the line
within the same 5 ms is SYS-008 and is SYT-009's measurement.

## Manual measures

### SWT-004: Pressure failsafe interlock review

```reqmd
status: approved
owner: Test & Verification
verify: Review
measure-type: review
disposition: implemented
version: 1
trace: [software/SW-004]
```

Review the interlock state machine: assert that a reading above 55 bar closes the
cartridge valve and latches one fault, that a reading unchanged for 100 ms
latches the same fault, and that the latch clears on a cartridge reinsert and on
nothing else.

*Rationale:* The interlock is the only software defence against a blocked
nozzle, and an over-pressure is not something a bench run reproduces safely, so
the conditions are reviewed as code rather than exercised. The containment
the interlock serves is SYS-009, reviewed at system level by SYT-006;
this review is about the conditions and the latch, not the hardware they command.
