# Manual Verification Results

One result per manual measure, each pinning the measure revision it was produced
from. `reqmd check requirements --results reviews` rolls these verdicts up onto
the measures in `requirements/04-system-tests/` and
`requirements/05-software-tests/`.

VR-002 and VR-003 are the two halves of one review: the same minutes record a
system-level question and a software-level one, so each level gets its own
verdict and its own pin. A single result cannot cover both — a result traces to
one measure.

## VR-001: Mass and silhouette inspection result

```reqmd
status: approved
x-reqmd.outcome: pass
x-reqmd.verifier: "M. Parker"
x-reqmd.evidence: evidence/2026-10-08-silhouette-inspection.md
x-reqmd.verified-at: 2026-10-08
trace: [SYT-004~1]
```

The left shooter measured 1.14 kg loaded and the right 1.13 kg (limit 1.2 kg).
The worn assembly cleared the silhouette gauge in all four orientations with
3 mm to spare.

## VR-002: Over-pressure containment review result

```reqmd
status: approved
x-reqmd.outcome: pass
x-reqmd.verifier: "G. Stacy"
x-reqmd.evidence: evidence/2026-10-21-failsafe-review.md
x-reqmd.verified-at: 2026-10-21
trace: [SYT-006~1]
```

The system-level half of the review walked the blocked-nozzle fault tree against
the hardware: the cartridge valve, the pressure boundary around it, and the latch
with its reset path. The valve trips above 55 bar, a reading unchanged for 100 ms
counts as a stuck sensor and latches the same fault, and nothing but a cartridge
reinsert clears the latch. Two follow-up observations were raised and did not
block the verdict.

## VR-003: Pressure failsafe interlock review result

```reqmd
status: approved
x-reqmd.outcome: pass
x-reqmd.verifier: "G. Stacy"
x-reqmd.evidence: evidence/2026-10-21-failsafe-review.md
x-reqmd.verified-at: 2026-10-21
trace: [SWT-004~1]
```

The software-level half of the same review read the interlock as code: both trip
conditions latch one fault, the latch holds until a reinsert, and no other path
clears it early. The regulator loop peaked 15 bar above the 55 bar trip point
on the bench; that is an observation against SW-001, not a criterion for the
interlock.

## VR-004: One-handed reload demonstration result

```reqmd
status: approved
x-reqmd.outcome: pass
x-reqmd.verifier: "M. Parker"
x-reqmd.evidence: evidence/2026-10-29-reload-demonstration.md
x-reqmd.verified-at: 2026-10-29
trace: [SYT-005~1]
```

Three timed swaps on the moving rig: 2.4 s, 2.8 s, and 2.6 s, all under the 3 s
limit, with no visible seal wear.

## VR-005: Mark I pressure relief inspection result

```reqmd
status: approved
x-reqmd.outcome: pass
x-reqmd.verifier: "M. Parker"
x-reqmd.evidence: evidence/2026-11-04-relief-valve-inspection.md
x-reqmd.verified-at: 2026-11-04
trace: [SYT-008~1]
```

Two hand-operated dump cycles on a full cartridge: 1.6 s and 1.7 s against the
2 s limit, valve resealed both times, no tools required.
