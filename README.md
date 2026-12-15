# Spider-Man's Web Shooters — a reqmd demo

A small but complete requirements project built with
[reqmd](https://github.com/dVoo/reqmd): five V-model levels, two shooter models
selected by a filter, trace links with version pins, verification results from a
bench harness and from human reviews, source code imported as requirement
proxies, and the GitHub Actions blocks reqmd ships.

Nothing here is compiled into the product — the Markdown files **are** the
artifact. `reqmd check` validates them against per-directory JSON Schemas,
builds the trace graph, and reports coverage, version-pin, variant, and verdict
findings.

Git holds the authored half only. `requirements/03-software/code/` is rendered
from `firmware/` and `test-results/` is written by the bench harness; both are
gitignored, and both are rebuilt in the run that needs them — a check, a
publish, a PR diff. There is no generated file to be out of date, because there
is no committed generated file.

## Layout

```text
.reqmd/schemas/base.yaml       # shared attributes composed by all five schemas
requirements/                  # the spec tree — the only source of truth
├── 01-stakeholder/
│   ├── schema.yaml            # type: stakeholder-needs   (STK-)
│   └── goals.md               # what the wearer needs
├── 02-system/
│   ├── schema.yaml            # type: system-requirements (SYS-)
│   └── web-shooter.md         # what the shooters must do, per model
├── 03-software/
│   ├── schema.yaml            # type: software-requirements (SW-)
│   ├── firmware.md            # what the firmware must do
│   └── code/                  # GENERATED, gitignored: one dir per C package
│       ├── schema.yaml        # type: imported-requirements
│       └── <pkg>/{schema.yaml,package.md}
├── 04-system-tests/
│   ├── schema.yaml            # type: system-tests         (SYT-)
│   └── verification.md        # how each system requirement is verified
└── 05-software-tests/
    ├── schema.yaml            # type: software-tests       (SWT-)
    └── verification.md        # how each software requirement is verified
firmware/                      # the C the proxies are extracted from
scripts/import-code.sh         # reqmd-code -> reqmd-import, runnable anywhere
bench/bench.py                 # stands in for the bench rig, writes CTRF
reviews/                       # manual verification results (VR-), with evidence
test-results/                  # GENERATED, gitignored: CTRF from bench/bench.py
.github/workflows/
├── requirements.yml           # four jobs: check, variants, verdicts, report
└── pages.yml                  # build + deploy the published export
```

The tree has two honest counts, and the difference is the point: a clone holds
**35 requirements across 5 documents**, and after the layer is rendered it
holds **52 across 9** (the three `code/` package pages and their schema
included), green under `--strict`: 52 unfiltered, 48 under the Mark I filter,
47 under Mark II. Without the layer the strict gate fails with six
`unknown coverage source "imported-requirements"` warnings: the software
requirements expect coverage from a document type that is not on disk yet. That
is a missing build step, not a broken spec.

## Run it

The three tools are one pipeline and ship in one release, so put them all on
`PATH` before anything else — `reqmd`, `reqmd-code`, `reqmd-import`, either
from the release assets or with `go install`. The render script is what every
run, local and CI, executes: same two binaries, same order, same upstream token.

```sh
# 1. Render the code-proxy layer from firmware/. Gitignored, so a fresh
#    clone does not have it, and every check below expects it.
scripts/import-code.sh

# 2. The bench harness, so verdict checks have automated results to load.
python3 bench/bench.py --strict -o test-results/bench-tests.ctrf.json

# 3. The four check modes.
#    a. The gate: schema, trace graph, coverage, and verdicts.
reqmd check requirements --strict \
  --results reviews \
  --results test-results/bench-tests.ctrf.json

#    b. The same tree without result sources: attributes, traces, coverage.
reqmd check requirements --strict

#    c. One model at a time (see "One tree, two shooter models").
reqmd check requirements --strict --disjoint-check variant \
  --filter 'variant == nil or "Mark I" in variant'
reqmd check requirements --strict --disjoint-check variant \
  --filter 'variant == nil or "Mark II" in variant'

# 4. Everything the gate sees, and the attribute breakdown.
reqmd ls requirements
reqmd stats requirements

# 5. A browsable, self-contained report (verdict chips included).
reqmd export html requirements \
  --results reviews --results test-results/bench-tests.ctrf.json -o html-out

# 6. Live preview while editing.
reqmd serve requirements
```

Step 1 is not optional and comes first on purpose. Skip it and the first check
(3a or 3b) prints six warnings and exits 1; run it and the same commands exit
0. A reader who copies the first command should see the clean tree, not six
warnings that look like a broken demo.

## One base schema, five leaves

The attributes every level shares — `owner` (required at every authored level;
the generated proxies do not carry it), `verify`, and the `variant` list — are
declared once, in `.reqmd/schemas/base.yaml`, and composed with plain JSON
Schema:

```yaml
# requirements/02-system/schema.yaml (the leaf)
type: object
allOf:
  - $ref: ../../.reqmd/schemas/base.yaml
required: [verify]
unevaluatedProperties: false
```

Three rules make that safe:

- The base is a **shared definition**, not a document: no `x-reqmd`, no
  redeclared built-in (`trace`, `status`, `version`, …), and no
  `additionalProperties: false` — inside an `allOf` branch that keyword sees
  only the branch's own properties and would reject `priority`, `measure-type`,
  and everything the leaf adds.
- The **leaf closes its own object** with `unevaluatedProperties: false`, which
  sees the whole composition: base, local, and injected built-ins.
- The `allOf` branch's `required` list binds through the composition, so
  `owner` is demanded at every level while only the base declares it.

A composed property is first-class everywhere: `owner` is a column in `reqmd ls`
and the CSV export, a group in `reqmd stats`, and a legal name in a strict
`--filter`. Because each document composes the base instead of copying it,
editing `base.yaml` lands as a schema change on all five leaves, and
`baseline diff` reports it under `--- Schema Changes ---`.

## How the tree is wired

- `trace:` points **downstream → upstream**. Every system requirement names the
  stakeholder goal it serves; every measure names what it verifies.
- `x-reqmd.requires-trace-from` declares the coverage a document expects from
  below, using `document-id` or `type` tokens: stakeholder needs expect
  `system` (the system document's `document-id`), system requirements expect
  `software` *and* `system-tests`, software requirements expect `software-tests`
  *and* `imported-requirements` (the generated proxy documents' type), and the
  two test levels expect nothing.
- The five system requirements that no software implements — `SYS-002`,
  `SYS-004`, `SYS-005`, `SYS-007`, `SYS-010` — narrow their own expectation to
  `[system-tests]` with a requirement-level `requires-trace-from` (no `x-reqmd.`
  prefix) instead of inheriting the document default.
- A measure verifies requirements at its own level and never across: everything
  in `04-system-tests/` links to `system/*`, everything in
  `05-software-tests/` to `software/*`. A system requirement is qualified by
  what the assembled shooter does, never by a test of the firmware that helps
  satisfy it. `requires-trace-from` cannot enforce that — it says what a level
  *receives*, not where its own links go — so the `check` job keeps only the
  measures whose `trace:` leaves their own level and fails on a non-empty
  result.
- Outbound traces are checked against `upstream` tokens: every cross-document
  `trace:` must name a document the source schema admits. `02-system` lists
  `[stakeholder]`, `03-software` `[system]`, the system measures `[system]`,
  the software measures `[software]`, and the generated package documents
  `[software]`; a trace outside that set is an `undeclared-upstream` ERROR.
- `01-stakeholder/` has no `upstream` tokens, so it is the strict top boundary:
  a goal needs no outgoing `trace:`. Its `requires-trace-from: [system]` still
  applies, so a goal that no system requirement traces to *is* a finding ("no
  upstream trace"), and `--strict` turns that warning into a failure. The
  boundary is upstream only, not downward.
- `document-id` and `type` share one token namespace and must be disjoint, so
  the two test documents use `document-id: system-verification` /
  `software-verification` with `type: system-tests` / `software-tests`.
- Container headings (`## Bench measures`) carry no `reqmd` block and are not
  requirements — structure only.

## One tree, two shooter models

Mark I and Mark II shooters differ in retraction speed and in one safety device,
so the tree carries model-specific requirements instead of a second tree:

| Requirement | Model |
| --- | --- |
| `SYS-006` Mark II retraction speed, `SW-005` its firmware profile, `SYT-007` and `SWT-005` their measurements | `[Mark II]` |
| `SW-003` the Mark I retraction profile, `SYT-003` and `SWT-003` their measurements | `[Mark I]` |
| `SYS-007` Mark I pressure relief, `SYT-008` its inspection | `[Mark I]` |
| `SYS-003` the all-model retraction floor: `SYT-003`/`SWT-003` on Mark I, `SYT-007`/`SWT-005` on Mark II | no `variant` |
| everything else | no `variant` — applies to both |

`variant` is declared once in the base schema, so it is available — and
filterable — at every level:

```sh
reqmd check requirements --strict --disjoint-check variant \
  --filter 'variant == nil or "Mark I" in variant'
```

- The filter prunes the tree to one model, and coverage is filter-aware: a
  filtered-out requirement neither requires nor provides coverage, so the Mark I
  run does not complain that no Mark II software traces to `SYS-006`. The strict
  gate therefore passes at 48 requirements for Mark I and 47 for Mark II,
  against 52 unfiltered.
- `--disjoint-check variant` rejects a trace link whose two ends name no model in
  common. Wire `SYT-008` (Mark I) to `SYS-006` (Mark II) and the gate fails with
  a `disjoint-attribute` ERROR instead of a silently green tree — unfiltered or
  under the Mark I filter. Under the Mark II filter above it stays green because
  `SYT-008` is pruned there and the link is never seen.
- An absent `variant` means "applies to all models", which is why the two
  checks pass for both models today.

## Code that traces to software requirements

`firmware/*.c` is the software layer's source. Its doc comments carry
`reqmd:trace` directives, and `reqmd-code` turns every symbol into a proxy
requirement, so the proxy of the function that implements a software
requirement is what covers it:

```c
// reqmd:trace SW-001
// One 10 ms iteration of the nozzle pressure loop: read the sensor, integrate
// the error, and write the new valve duty cycle.
void regulator_tick(regulator_t *r, uint32_t now_ms)
```

Render the layer with the shipped import tools:

```sh
scripts/import-code.sh
```

The script runs the two tool calls chained through a file instead of a pipe,
because under `pipefail` a bundle the renderer rejects reports as exit 141 from
the tool that was working:

```sh
reqmd-code firmware --id-prefix CODE- --upstream software -o "$bundle"
reqmd-import "$bundle" -o requirements/03-software/code
```

Both are release binaries, so both have to be on `PATH` — CI gets them from the
setup action, a local checkout from the release assets.

`--upstream software` gives every generated package document
`upstream: [software]`, which is what permits its `trace:` to SW-* requirements
under `undeclared-upstream`. The umbrella root document never receives that
token: it declares `document-id: imported-root`, `type: imported-requirements`
and no upstream, so it stays a strict top boundary. The same
`type: imported-requirements` is the coverage token `03-software/schema.yaml`
expects.

The output directory is a *view* of `firmware/`, not a cache. It is produced
fresh in every job and in every local run that needs it, and it is in
`.gitignore`, so the clone has no page that can be wrong and there is no
committed copy to compare against:

- 17 generated proxy requirements across three package pages (`limiter`,
  `regulator`, `retraction`), each carrying `x-reqmd.source-file`,
  `x-reqmd.source-line`, and `x-reqmd.symbol-kind`. Seven of them implement a
  software requirement and carry its `trace:`; the other 10 are constants and
  typedefs and are `trace: []`, because a proxy has nothing to trace *to*. IDs
  hash `(package, symbol)`, so moving a symbol down a file keeps its ID and its
  link.
- `requirements/03-software/schema.yaml` expects coverage from
  `imported-requirements`, so **deleting the last symbol that implements a
  software requirement breaks the gate**: render, and that requirement reports
  `no upstream trace: no approved requirement from "imported-requirements"
  traces to this item`, which `--strict` turns into a failure. Delete
  `load_limit_apply` from `firmware/limiter.c`, then run the render and the
  plain `--strict` check from "Run it": the tree drops to 51 requirements and
  `SW-002` is the finding. That is the whole point: the link is checkable, not
  decorative.
- A deleted `.c` file needs no special handling. The renderer writes but never
  deletes, so it *would* leave a stale page behind — except that the tree starts
  without one: the directory is gitignored, and the render that runs in a job
  sees no previous output. Delete `firmware/limiter.c`, render into a tree with
  no `code/`, and `limiter/` simply is not there (48 requirements, 8
  documents). Locally, where the previous render is still on disk, delete the
  package directory by hand before re-rendering; the script says so too.
- `imported-from` in the generated schemas records only the **basename** of the
  `-o` directory, so the last segment has to stay `code`; any other name changes
  every generated schema. `reqmd-import` never overwrites a file that lacks its
  `<!-- reqmd: generated -->` marker, and writes **0 files** when the output is
  already current, so rendering twice costs nothing.

### Is the import live in the pipeline?

Yes, and it is a step, not a check. Each job installs the three binaries with
the shipped setup action and then runs `scripts/import-code.sh`, which leaves
the generated documents exactly where the `reqmd check` that follows reads
them.

```yaml
- uses: dVoo/reqmd/.github/actions/setup@v0.6-alpha
- run: scripts/import-code.sh
```

`reqmd-code` is a tree-sitter extractor (no model, no network) and
`reqmd-import` is a pure renderer; both ship in the same release as `reqmd`, and
the setup action installs all three. The demo does not call the shipped
`code-proxies` action because it exposes no `--upstream` input, and these
generated package documents need `--upstream software`; the local script is the
same two tools in the same order with that one extra flag, and the check that
follows never reads a page from another commit.

Generating instead of committing is a trade-off taken deliberately here. A
committed layer is browsable with no toolchain and makes `git clone && reqmd
check` work out of the box; the cost is a second source of truth that can
disagree with `firmware/`, which is exactly the failure a demo should not have.
This tree pays the other way: one setup step and one render step per job, and
the check is always looking at the code that is in the worktree. What the demo
does not lose is the review workflow — `baseline diff` and `pr-report` still work, because they
compare authored requirements across two refs and the layer is in neither.

## Version pins: what "verified against" means

A `version:` on an upstream requirement and a `~N` on the trace that verified it
turn "this was reviewed" into "this was reviewed at v3". Bump the upstream and
the pin goes stale — that is reqmd's change-impact analysis.

Bump `SYS-001`'s `version: 2` to `version: 3` and run the gate:

```sh
reqmd check requirements
#   ❌  SW-001  outdated version pin: upstream SYS-001 is at v3, this requirement still pins ~2
#   ❌  SYT-001  outdated version pin: upstream SYS-001 is at v3, this requirement still pins ~2
reqmd repin requirements          # dry run: lists the two rewrites
reqmd repin requirements --yes    # applies ~2 → ~3, leaving the prose untouched
```

`repin` proposes exactly those two: `SW-001`, which pins `system/SYS-001~2`,
and `SYT-001`, which pins it too. `SYT-001` carries no second pin: the
software-side pin, `software/SW-001~3`, sits on `SWT-001`, one level down, and
already matches `SW-001`'s `version: 3`.

A pin *ahead* of the upstream version is `predated`, always an ERROR, and
`repin` will not touch it — that is a data-integrity signal, not a formatting
one.

## Verification

The two test levels are the verification measures; results are loaded per run
with `--results` and never written into the tree. Ten measures are automated and
five are manual, which is where the two result sources come from:

| Source | Covers |
| --- | --- |
| `bench/bench.py` → `test-results/bench-tests.ctrf.json` | `SYT-001`, `SYT-002`, `SYT-003`, `SYT-007`, `SYT-009` and `SWT-001`, `SWT-002`, `SWT-003`, `SWT-005`, `SWT-006` — ten rig runs |
| `reviews/results.md` | `SYT-004` inspection, `SYT-005` demonstration, `SYT-006` review, `SYT-008` Mark I inspection, `SWT-004` review |

Only one of those two files is in git. The CTRF report is build output: the
harness writes it in the job (or the local run) that consumes it, and
`test-results/` is gitignored, so a failed measurement cannot be papered over by
an older committed report. The manual results in `reviews/` are committed on
purpose, and that is the one exception to "generated files stay out of git":
`VR-001` … `VR-005` are signed records — who verified what, when, against which
measure revision, with an evidence path — and no command regenerates them.
Deleting them and re-running the harness produces nothing, so committing them is
the only way they survive.

- The harness emits CTRF with `extra.x-reqmd.id` per test, pinned to the measure
  revision it ran against (`SYT-001~1`), and exits non-zero on a failed
  measurement with `--strict`. The measurements are constants: it stands in for
  a rig, and swapping in real instrument output changes nothing else.
- The manual results pin the measure revision they were produced from
  (`trace: [SYT-005~1]`, `[SWT-004~1]`) and carry `x-reqmd.verifier`,
  `x-reqmd.verified-at`, and `x-reqmd.evidence`, an optional path into
  `reviews/evidence/` that is never resolved, so a result can be recorded
  before its minutes are written up. `reviews/schema.yaml` documents that
  block — `reqmd init --preset results` scaffolds it — but `--results` loads
  result documents without validating them against it, so a typo in `outcome`
  is never reported as a schema error — it surfaces as missing-verdict warnings
  instead.
- Verdicts roll up the trace graph, so a requirement needs no result of its own.
  `VR-003` is the clean illustration: it passes `SWT-004`, and because `SW-004`
  traces to `system/SYS-009`, that single pass reaches two levels —
  `VR-003 → SWT-004 → SW-004 → SYS-009`. The chain runs through requirements,
  not through tests: the measure stays at its own level, and the allocation link
  carries the verdict up. A requirement reached by several results reports one
  source, the failing one if there is a failure, and the order of the
  `--results` flags does not change which: set `VR-003` to `fail` and `SYS-009`
  fails against `reviews/results.md` with the CTRF report loaded too.
- `verify` is the method the author planned, not a result: `missing-verdict`
  (WARNING) and `failing-verdict` (ERROR) only run when `--results` is supplied,
  which is why every CI job that gates on verdicts runs the harness first and
  passes the same two paths the local command does.

## CI

`.github/workflows/requirements.yml` has four jobs, each one shape of the
shipped reqmd surface. All four start from the authored tree, render the code
layer, and then ask a different question; every reqmd block is pinned to the
same release tag, `@v0.6-alpha` — no commits, no branches.

| Job | Shape | What it proves |
| --- | --- | --- |
| `check` | `actions/setup` + render script + raw CLI | every PR and every push to `main`: the strict gate over the rendered tree, job status from the exit code (0/1/2), then the level guard |
| `variants` | `actions/setup` + render script + raw CLI, matrix | both shooter models pass `--filter` and `--disjoint-check variant`, and each filter really prunes |
| `verdicts` | `actions/setup` + render script + bench + CLI | push to `main`: the harness produces CTRF, `--results` turns it into verdicts, a failing measurement fails the job |
| `report` | `actions/setup` + render script + bench + `pr-report` | pull requests: one sticky comment with the semantic diff and the verdicts |

Jobs do not share a worktree, so all four render the layer themselves. That
repetition is what generating-at-run-time costs, and three C files make it
cheap: each job checks out authored content, renders, and checks, with no cache
that could be stale.

`variants` also runs the unfiltered gate and asserts that its filtered total is
nonzero and strictly smaller. A filter that matched everything — after a
renamed or dropped `variant` attribute, say — would look green while testing
nothing, turning the matrix leg into a second copy of `check`. Comparing the
totals is what makes the leg mean something.

The reusable `workflows/check.yml` is deliberately not used. A called workflow
owns its checkout and runs `reqmd check` as its first tool, so it cannot render
the layer first — the generated documents would be missing and the gate would
report the six coverage warnings. That is upstream's documented limit of the
reusable block, not an oversight here: the calling job has no hook between
checkout and check. `check` therefore uses setup, the render script, and the
plain CLI, which is the same work with the steps in the order that works.

The setup action installs `reqmd`, `reqmd-code` and `reqmd-import` together:
they are one pipeline, they ship in one release, one `SHA256SUMS.txt` carries
one checksum line per binary, and one `PATH` entry serves all three. Each job
calls setup once, then runs the same render script a local checkout does. The
checksum is
verified against the release's own `SHA256SUMS.txt`, which is transport and
asset integrity, not a supply-chain guarantee against a compromised release
host.

`pr-report` never checks out: it runs in the job that owns the worktree, which
is the only place a freshly written CTRF file exists, so `report` runs the
harness itself first. Its `baseline diff` compares the two git refs, and the
generated layer is in neither of them, so the comment shows authored requirement
changes only — which is the reviewable part. On a fork pull request the token is
read-only: the action detects that and writes the report to the job step
summary instead of the PR.

To see it: push this repository to GitHub, open a pull request that edits a
`reqmd` block or a `.c` file, and watch the comment appear. A `.c` edit changes
what the gate sees without adding one generated line to the diff — the comment
stays readable, and the job still has to re-render to prove the tree is valid.

What the comment shows, top to bottom: the verdict as a heading and a coloured
alert (red for a failed gate, amber for a pass that carries warnings, nothing on
a clean pass) with the counts, and no zero counters; findings grouped by check
code, each requirement linked to its heading line, plus a one-line
`reqmd repin` next step when version pins went stale; a requirement table
grouped per changed document, with attribute deltas and a `body (+A/-R)` /
`rationale (+A/-R)` marker; a **Description changes** section whose prose diffs
are fenced as `diff`, so GitHub paints removals red and additions green; and
schema changes listed once per distinct change, with an enum delta as `added
"tbd"` rather than a truncated before/after pair.

The semantic diff covers a requirement's prose as well as its data: a changed
body or `*Rationale:*` makes the requirement `modified` — in the CLI under
`~ ID (modified)`, and in the comment as the diff block above — so a reviewer
sees what a "shall" now says without opening the file. `bodyDiff` and
`rationaleDiff` carry the same lines in `--json`.

### Publishing the tree

`.github/workflows/pages.yml` publishes the export on push to `main` and on
manual dispatch. It is written out by hand for the same reason `check.yml` is
not used: the shipped `workflows/pages.yml` owns its checkout and cannot run the
render first — and it has no `results:` input either, so a site it publishes
would carry no verdict chips.

The build job therefore renders the layer, runs the bench harness, and exports
with both `--results` paths:

```sh
reqmd export html requirements \
  --results reviews \
  --results test-results/bench-tests.ctrf.json -o _site
```

That is what puts the generated code requirement pages in the site and a `pass`
chip on every verified requirement card. Both inputs exist only in that job —
`test-results/` is gitignored and `code/` is rendered two steps earlier — so the
site is a snapshot of the tree as it is on `main`, not of a committed report
that could have aged. The deploy job never runs on a pull request, and never
cancels an in-flight deployment: replacing a live deploy is worse than waiting
for it. Settings → Pages → Source = "GitHub Actions" is still a prerequisite.

## What this demo deliberately leaves out

Submodule assembly (`--schema-dir` with `git subtree`), CSV importers,
test-to-symbol linking (`reqmd-code --link-tests`, off here because there are no
C unit tests), horizontal item-ref links (`format: item-ref`), and semantic
search (`reqmd serve --semantic`) are all supported but not exercised here. The
demo is about the five levels, the two models, the pins, the code proxies, the
verdicts, and the gate.

Domain data (40 m, 250 ms, 40 kg) is invented for the demo and is not
engineering advice about web shooters.
