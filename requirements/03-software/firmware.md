---
description: "Firmware requirements allocated from the system requirements: pressure control, line tension limiting and cut release, retraction profile, and the failsafe interlock."
---

# Web Shooter Firmware Requirements

The firmware closes the control loops the mechanics cannot. Every requirement
here is verified by a measure in `../05-software-tests/`, including the one that is
verified by human review rather than by a bench run.

## SW-001: Pressure regulator control loop

```reqmd
status: approved
owner: Firmware
verify: Test
version: 3
trace: [system/SYS-001~2]
```

The regulator shall hold nozzle pressure at 40 bar ± 2 bar with a control loop
period of 10 ms or less, reaching the target pressure from cold in 180 ms or
less.

*Rationale:* Deployment time is a pressure problem before it is a mechanical
one. Version 3 replaced the bang-bang controller with a PI loop after the review
in SWT-004 flagged pressure overshoot at the cartridge inlet.

## SW-002: Web line tension clamp

```reqmd
status: approved
owner: Firmware
verify: Test
trace: [system/SYS-008]
```

The firmware shall cap the clamp force it commands at 45 kg equivalent ± 3 kg,
regulating the clamp actuator against the line-tension sensor reading.

*Rationale:* The cap belongs in the control law, not in the mechanics: the clamp
pulls exactly as hard as the firmware tells it to, so this is where the wearer's
shoulder is protected. Letting go of it is a separate obligation, in SW-006.

## SW-003: Retraction profile controller

```reqmd
status: approved
owner: Firmware
verify: Test
variant: [Mark I]
trace: [system/SYS-003]
```

The firmware shall accelerate the Mark I retraction motor to 4.5 m/s in 120 ms
and hold that speed within ± 0.2 m/s for the remainder of the retraction.

*Rationale:* 4.5 m/s leaves margin over the 4 m/s system requirement for a line
that is wet or carrying debris, and the Mark I bench measures 4.3 m/s line speed
under load. This is the Mark I profile; the Mark II profile is SW-005, which also
satisfies the SYS-003 floor.

## SW-004: Pressure failsafe interlock

```reqmd
status: approved
owner: Firmware
verify: Review
trace: [system/SYS-009]
```

The firmware shall close the cartridge valve and latch one fault when the
pressure sensor reads above 55 bar or when its reading has not changed for
100 ms, and hold that latch until the cartridge is reinserted.

*Rationale:* This interlock is the only software defence against a blocked
nozzle, so it is verified by a design review (SWT-004) rather than by a bench run
that is hard to reproduce safely.

## SW-005: Mark II retraction profile

```reqmd
status: approved
owner: Firmware
verify: Test
variant: [Mark II]
trace: [system/SYS-003, system/SYS-006]
```

The firmware shall accelerate the Mark II retraction motor to 5.5 m/s in 150 ms
and hold that speed within ± 0.2 m/s until the line is fully retracted.

*Rationale:* The Mark II drivetrain tolerates the higher current, so the profile
is a separate requirement rather than a widened SW-003 — a Mark I firmware build
must not be validated against it. It also implements the SYS-003 floor: 5.5 m/s
is above every model's 4 m/s minimum, so the Mark II profile covers both the
all-model retraction requirement and the Mark II speed.

## SW-006: Tension clamp release on cut

```reqmd
status: approved
owner: Firmware
verify: Test
trace: [system/SYS-008]
```

The firmware shall drive the clamp actuator to released within 5 ms of a
commanded cut, without waiting for the tension loop to unwind.

*Rationale:* 5 ms is one control period, so the clamp is gone in the same cycle
that commanded the cut. Unwinding the tension loop first would spend that period
still holding the line, which is exactly what the deadline exists to prevent.
