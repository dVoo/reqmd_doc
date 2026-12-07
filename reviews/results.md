# Manual Verification Results

One result per manual measure, each pinning the measure revision it was produced
from. `reqmd check requirements --results reviews` rolls these verdicts up onto
the measures in `requirements/04-tests/`.

## VR-001: Mass and silhouette inspection result

```reqmd
status: approved
x-reqmd.outcome: pass
x-reqmd.verifier: "M. Parker"
x-reqmd.evidence: evidence/2026-10-08-silhouette-inspection.md
x-reqmd.verified-at: 2026-10-08
trace: [TST-004~1]
```

The left shooter measured 1.14 kg loaded and the right 1.13 kg (limit 1.2 kg).
The worn assembly cleared the silhouette gauge in all four orientations with
3 mm to spare.

## VR-002: Pressure regulator failsafe review result

```reqmd
status: approved
x-reqmd.outcome: pass
x-reqmd.verifier: "G. Stacy"
x-reqmd.evidence: evidence/2026-10-21-failsafe-review.md
x-reqmd.verified-at: 2026-10-21
trace: [TST-006~2]
```

The review found the regulator loop and the SW-004 interlock consistent with the
blocked-nozzle fault tree: the valve trips above 55 bar, a reading unchanged for
100 ms counts as a stuck sensor, and nothing but a cartridge reinsert clears the
latch. The loop overshot the 40 bar target by 15 bar on the bench; that is an
observation, not a criterion. Two follow-up observations were raised and did not
block the verdict.

## VR-003: One-handed reload demonstration result

```reqmd
status: approved
x-reqmd.outcome: pass
x-reqmd.verifier: "M. Parker"
x-reqmd.evidence: evidence/2026-10-29-reload-demonstration.md
x-reqmd.verified-at: 2026-10-29
trace: [TST-005~1]
```

Three timed swaps on the moving rig: 2.4 s, 2.8 s, and 2.6 s, all under the 3 s
limit, with no visible seal wear.

## VR-004: Mark I pressure relief inspection result

```reqmd
status: approved
x-reqmd.outcome: pass
x-reqmd.verifier: "M. Parker"
x-reqmd.evidence: evidence/2026-11-04-relief-valve-inspection.md
x-reqmd.verified-at: 2026-11-04
trace: [TST-008~1]
```

Two hand-operated dump cycles on a full cartridge: 1.6 s and 1.7 s against the
2 s limit, valve resealed both times, no tools required.
