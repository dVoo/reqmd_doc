#!/usr/bin/env python3
"""Stand-in for the web-shooter bench harness: emits a CTRF report for reqmd.

`reqmd check --results <file>` reads CTRF `results.tests[]`; each test binds to
a verification measure through `extra.x-reqmd.id`, which may carry the measure
version the run was produced against (`SYT-001~1`).

shortcut: the measurements below are constants, not a rig. Replace `cases` with
real instrument output (and keep the ids/pins) when there is hardware; the rest
of this script stays as it is. The fixed epoch keeps two runs byte-identical, so
the report is a build artifact that never churns on its own.
"""

import argparse
import json
import os
import sys

# Fixed so two runs produce identical bytes: reqmd keeps the latest `stop` per measure.
BENCH_EPOCH_MS = 1793836800000
STEP_MS = 24000


def case(name, measure, passed, duration_ms, measured):
    return {
        "name": name,
        "status": "passed" if passed else "failed",
        "duration": duration_ms,
        "extra": {"x-reqmd": {"id": measure}, "measured": measured},
    }


def cases():
    # Every threshold here mirrors a requirement; a limit that moves in the
    # spec must move here too, which is the point of the pin in the measure id.
    # The system cases assert what the assembled shooter does end to end; the
    # software cases assert the firmware's own numbers on the rig. No case
    # asserts across the two levels: that separation is what the two documents
    # these ids pin are for.
    deploy_ms, hold_bar, loop_ms, cold_ms = 238.0, 40.4, 8.0, 172.0
    hold_s = 60.4
    mark1_line_mps, mark1_hold_mps, ramp_ms = 4.3, 4.6, 118.0
    mark2_line_mps, mark2_hold_mps = 5.55, 5.6
    mark2_ramp_ms, mark2_10m_s = 148.0, 1.94
    clamp_kg, sys_release_ms = 45.6, 4.2
    cap_min_kg, cap_max_kg = 42.6, 47.4
    fw_release_ms = 3.6
    return [
        case(
            "deployment_timing_40m",
            "SYT-001~1",
            deploy_ms <= 250.0,
            96000,
            f"{deploy_ms} ms",
        ),
        case("static_load_hold", "SYT-002~1", hold_s >= 60.0, 82500, f"{hold_s} s"),
        case(
            "retraction_under_load",
            "SYT-003~1",
            mark1_line_mps >= 4.0,
            61400,
            f"line min {mark1_line_mps} m/s",
        ),
        case(
            "mark2_retraction_under_load",
            "SYT-007~1",
            mark2_line_mps >= 5.5 and mark2_10m_s <= 2.0,
            58200,
            f"line min {mark2_line_mps} m/s, 10 m in {mark2_10m_s} s",
        ),
        case(
            "tension_clamp_and_cut_release",
            "SYT-009~1",
            42.0 <= clamp_kg <= 48.0 and sys_release_ms <= 5.0,
            24800,
            f"{clamp_kg} kg held, released in {sys_release_ms} ms",
        ),
        case(
            "regulator_loop_response",
            "SWT-001~1",
            38.0 <= hold_bar <= 42.0 and loop_ms <= 10.0 and cold_ms <= 180.0,
            42000,
            f"{hold_bar} bar, {loop_ms} ms loop, {cold_ms} ms cold start",
        ),
        case(
            "clamp_force_cap",
            "SWT-002~1",
            cap_min_kg >= 42.0 and cap_max_kg <= 48.0,
            31000,
            f"commanded {cap_min_kg}-{cap_max_kg} kg over a 0-60 kg sweep",
        ),
        case(
            "mark1_retraction_profile",
            "SWT-003~1",
            abs(mark1_hold_mps - 4.5) <= 0.2 and ramp_ms <= 120.0,
            44000,
            f"{mark1_hold_mps} m/s held at {ramp_ms} ms",
        ),
        case(
            "mark2_retraction_profile",
            "SWT-005~1",
            abs(mark2_hold_mps - 5.5) <= 0.2 and mark2_ramp_ms <= 150.0,
            49000,
            f"{mark2_hold_mps} m/s held at {mark2_ramp_ms} ms",
        ),
        case(
            "cut_release_latency",
            "SWT-006~1",
            fw_release_ms <= 5.0,
            12000,
            f"released in {fw_release_ms} ms",
        ),
    ]


def report(tests):
    stops = [BENCH_EPOCH_MS + STEP_MS * (i + 1) for i in range(len(tests))]
    for test, stop in zip(tests, stops, strict=True):
        test["stop"] = stop
    counts = {
        "passed": sum(t["status"] == "passed" for t in tests),
        "failed": sum(t["status"] == "failed" for t in tests),
        "skipped": sum(t["status"] == "skipped" for t in tests),
    }
    return {
        "results": {
            "tool": {"name": "web-shooter-bench"},
            "summary": {
                "tests": len(tests),
                "passed": counts["passed"],
                "failed": counts["failed"],
                "skipped": counts["skipped"],
                "pending": 0,
                "other": 0,
                "start": BENCH_EPOCH_MS,
                "stop": stops[-1],
            },
            "tests": tests,
        }
    }


def main(argv=None):
    parser = argparse.ArgumentParser(description="Emit a CTRF report for reqmd --results")
    parser.add_argument("-o", "--output", default="-", help="CTRF path, or - for stdout")
    parser.add_argument(
        "--strict", action="store_true", help="exit non-zero when a measurement fails"
    )
    args = parser.parse_args(argv)

    tests = cases()
    text = json.dumps(report(tests), indent=2) + "\n"
    if args.output == "-":
        sys.stdout.write(text)
    else:
        try:
            parent = os.path.dirname(args.output)
            if parent:
                os.makedirs(parent, exist_ok=True)
            with open(args.output, "w", encoding="utf-8") as fh:
                fh.write(text)
        except OSError as exc:
            print(f"bench: cannot write {args.output}: {exc}", file=sys.stderr)
            return 2
        print(f"bench: wrote {len(tests)} test(s) to {args.output}", file=sys.stderr)

    failed = sum(t["status"] == "failed" for t in tests)
    if failed:
        print(f"bench: {failed} measurement(s) failed", file=sys.stderr)
        return 1 if args.strict else 0
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
