---
description: "What the shooters must do, derived from the stakeholder goals and allocated to firmware, mechanics, and verification measures."
---

# Web Shooter System Requirements

Each requirement traces to the stakeholder goal that motivates it. The five
requirements with no software allocation (SYS-002, SYS-004, SYS-005, SYS-007,
SYS-010) narrow their own coverage expectation to the verification measures
instead of inheriting the document default.

## Deployment and attachment

### SYS-001: Web line deployment time

```reqmd
status: approved
owner: Shooter Engineering
verify: Test
version: 2
trace: [stakeholder/STK-GOAL-001]
```

The shooters shall deploy a full 40 m web line in 250 ms or less from the
trigger, at ambient temperatures from -5 °C to 45 °C.

*Rationale:* A target crossing at 15 m/s moves almost 4 m in 250 ms. Anything
slower and the shot is a guess. Version 2 tightened the budget from 400 ms after
the bench trials that became SYT-001.

### SYS-002: Attachment and static load hold

```reqmd
status: approved
owner: Shooter Engineering
verify: Test
requires-trace-from: [system-tests]
trace: [stakeholder/STK-GOAL-001]
```

The web line shall attach to concrete, structural steel, and glass, and hold a
40 kg static load for at least 60 s without slipping or detaching.

*Rationale:* 40 kg covers a wearer plus gear hanging off one line; 60 s is the
longest single hanging hold in the patrol profile.

### SYS-003: Retraction under load

```reqmd
status: approved
owner: Shooter Engineering
verify: Test
trace: [stakeholder/STK-GOAL-001]
```

The shooters shall retract the web line at 4 m/s or faster while the line
carries a 20 kg load.

*Rationale:* Retraction is containment, not travel: the wearer reels a tethered
target off balance from where they already stand, and the speed is what decides
how fast that happens. How hard the line may pull while it does so is SYS-008's
job to keep off the wearer's shoulder.

## Wearability

### SYS-004: Loaded mass

```reqmd
status: approved
owner: Shooter Engineering
verify: Inspection
requires-trace-from: [system-tests]
trace: [stakeholder/STK-GOAL-002]
```

Each shooter shall weigh no more than 1.2 kg loaded.

*Rationale:* The mass budget is what makes an all-day patrol possible.

### SYS-010: Silhouette protrusion

```reqmd
status: approved
owner: Shooter Engineering
verify: Inspection
requires-trace-from: [system-tests]
trace: [stakeholder/STK-GOAL-002]
```

Each shooter shall not protrude more than 15 mm beyond the suit silhouette in
any of its four worn orientations: forward, up, down, and across the body.

*Rationale:* The 15 mm limit is what keeps the shooters out of the suit's
outline, and the number comes from the fabric, not from the mechanics.

## Logistics

### SYS-005: One-handed cartridge swap

```reqmd
status: approved
owner: Shooter Engineering
verify: Demonstration
requires-trace-from: [system-tests]
trace: [stakeholder/STK-GOAL-003]
```

A cartridge shall be replaceable in 3 s or less, one-handed, while the wearer is
moving, with no tool and no visible wear on the cartridge seal.

*Rationale:* The reload happens during the fight, so the measure is a
demonstration under motion, not a bench measurement.

## Wearer safety

Both of these requirements exist so that a failure stays a failure instead of an
injury, which is why they trace to STK-GOAL-004 and not to the goals that make
the shooters useful. SYS-007, the Mark I relief valve, is the third safety
requirement; it sits under Model differences because only one model has one.

### SYS-008: Web line tension limit and cut release

```reqmd
status: approved
owner: Shooter Engineering
verify: Test
trace: [stakeholder/STK-GOAL-004]
```

The shooters shall clamp line tension to 45 kg equivalent ± 3 kg and release the
clamp within 5 ms of a commanded cut.

*Rationale:* The line is the part of the shooter that pulls back on the wearer,
so its tension is capped, and a cut always lets go before the next control
period.

### SYS-009: Over-pressure containment

```reqmd
status: approved
owner: Shooter Engineering
verify: Review
trace: [stakeholder/STK-GOAL-004]
```

The shooter shall contain an over-pressure fault — above 55 bar, or a pressure
sensor stuck for 100 ms — by closing the cartridge valve and latching it until
the cartridge is reinserted.

*Rationale:* A blocked nozzle is the one failure with no warning and no safe
place to vent, so the valve closes, the latch holds, and only a reinsert clears
it.

## Model differences

Two shooter models are in service. Everything above applies to both; these two
requirements do not, which is what `variant` records.

### SYS-006: Mark II retraction speed

```reqmd
status: approved
owner: Shooter Engineering
verify: Test
variant: [Mark II]
trace: [stakeholder/STK-GOAL-001]
```

The Mark II shooter shall retract the web line at 5.5 m/s or faster under a
20 kg load and cover 10 m in 2 s or less.

*Rationale:* The Mark II motor and lighter spool buy 1.5 m/s over SYS-003. The
requirement is a separate ID rather than a wider SYS-003 budget because a Mark I
test must never be read as covering it, and `variant` is what lets the tool
enforce that.

### SYS-007: Mark I pressure relief

```reqmd
status: approved
owner: Shooter Engineering
verify: Inspection
variant: [Mark I]
requires-trace-from: [system-tests]
trace: [stakeholder/STK-GOAL-004]
```

The Mark I shooter shall expose a mechanical pressure relief valve that dumps a
full cartridge to ambient in 2 s or less, reseals after the cycle, and can be
operated without tools.

*Rationale:* A stuck valve leaves a full cartridge at pressure against the
wearer's arm. No software is involved, so the only expectation is the inspection
that verifies it.
