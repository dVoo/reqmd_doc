# Failsafe review minutes — 2026-10-21

Reviewer: G. Stacy. Measures: SYT-006, SWT-004. Verdict: pass.

Scope: SW-001 regulator loop, SW-004 pressure interlock, blocked-nozzle fault tree.

- Overshoot margin above the 55 bar trip point: 15 bar.
- Stuck-sensor detection: 100 ms, then valve closed and fault latched.
- No rearm path without cartridge reinsertion.
- Observations raised (non-blocking): document the sensor dropout window in the
  maintenance guide; add the trip point to the bench acceptance log.
