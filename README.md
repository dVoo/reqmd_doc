# Spider-Man's Web Shooters — a reqmd demo

A small but complete requirements project built with
[reqmd](https://github.com/dVoo/reqmd): four V-model levels, two shooter models
selected by a filter, trace links with version pins, verification results from a
bench harness and from human reviews, source code imported as requirement
proxies, and the GitHub Actions blocks reqmd ships.

Nothing here is compiled into the product — the Markdown files **are** the
artifact. `reqmd check` validates them against per-directory JSON Schemas,
builds the trace graph, and reports coverage, version-pin, variant, and verdict
findings.

## Layout

```text
.reqmd/schemas/base.yaml       # shared attributes composed by all four schemas
requirements/                  # the spec tree — the only source of truth
├── 01-stakeholder/
│   ├── schema.yaml            # level: stakeholder-needs  (STK-)
│   └── goals.md               # what the wearer needs
├── 02-system/
│   ├── schema.yaml            # level: system-requirements (SYS-)
│   └── web-shooter.md         # what the shooters must do, per model
├── 03-software/
│   ├── schema.yaml            # level: software-requirements (SW-)
│   ├── firmware.md            # what the firmware must do
│   └── code/                  # GENERATED proxies, one dir per C package
│       ├── schema.yaml        # level: imported-requirements
│       └── <pkg>/{schema.yaml,package.md}
└── 04-tests/
    ├── schema.yaml            # level: test-specs          (TST-)
    └── verification.md        # how each of the above is verified
firmware/                      # the C the proxies are extracted from
scripts/import-code.sh         # reqmd-code -> reqmd-import, runnable anywhere
bench/bench.py                 # stands in for the bench rig, writes CTRF
reviews/                       # manual verification results (VR-), with evidence
test-results/                  # written by bench/bench.py (gitignored)
.github/workflows/
├── requirements.yml           # the shipped reqmd blocks, wired up
└── pages.yml                  # publish the HTML export
```

46 requirements across 8 documents (the three `code/` package pages included),
0 findings under `--strict` — 42 under the Mark II filter and 43 under Mark I.

## Run it

```sh
# The bench harness, so verdict checks have automated results to load.
python3 bench/bench.py -o test-results/bench-tests.ctrf.json

# The gate: schema, trace graph, coverage, and verdicts.
reqmd check requirements --strict \
  --results reviews \
  --results test-results/bench-tests.ctrf.json

# One model at a time (see "One tree, two shooter models").
reqmd check requirements --strict --disjoint-check variant \
  --filter 'variant == nil or "Mark II" in variant'

# Everything the gate sees, and the attribute breakdown.
reqmd ls requirements
reqmd stats requirements

# A browsable, self-contained report (verdict chips included).
reqmd export html requirements \
  --results reviews --results test-results/bench-tests.ctrf.json -o html-out

# Live preview while editing.
reqmd serve requirements
```

## One base schema, four leaves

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
editing `base.yaml` lands as a schema change on all four leaves, and
`baseline diff` reports it under `=== Schema Changes ===`.

## How the tree is wired

- `trace:` points **downstream → upstream**. Every system requirement names the
  stakeholder goal it serves; every measure names what it verifies.
- `x-reqmd.requires-trace-from` declares the coverage a document expects from
  below: stakeholder needs expect `system`, system requirements expect
  `software` *and* `tests`, software requirements expect `tests` *and*
  `imported-requirements` (the generated proxy layer), test specs expect
  nothing.
- The five system requirements that no software implements — `SYS-002`,
  `SYS-004`, `SYS-005`, `SYS-007`, `SYS-010` — narrow their own expectation to
  `[tests]` with a requirement-level `requires-trace-from` (no `x-reqmd.`
  prefix) instead of inheriting the document default.
- `01-stakeholder/` has no `upstream.sources`, so it is the top boundary: a goal
  needs no outgoing `trace:`. Its `requires-trace-from: [system]` still applies,
  so a goal that no system requirement traces to *is* a finding ("no upstream
  trace"), and `--strict` turns that warning into a failure. The boundary is
  upstream only, not downward.
- Container headings (`## Bench measures`) carry no `reqmd` block and are not
  requirements — structure only.

## One tree, two shooter models

Mark I and Mark II shooters differ in retraction speed and in one safety device,
so the tree carries model-specific requirements instead of a second tree:

| Requirement | Model |
| --- | --- |
| `SYS-006` Mark II retraction speed, `SW-005` its firmware profile | `[Mark II]` |
| `TST-007` the Mark II retraction bench run | `[Mark II]` |
| `SW-003` the Mark I retraction profile, `TST-003` its bench run | `[Mark I]` |
| `SYS-007` Mark I pressure relief, `TST-008` its inspection | `[Mark I]` |
| `SYS-003` the all-model retraction floor: `SW-003`/`TST-003` on Mark I, `SW-005`/`TST-007` on Mark II | no `variant` |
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
  gate therefore passes at 42 requirements for Mark II and 43 for Mark I,
  against 46 unfiltered.
- `--disjoint-check variant` rejects a trace link whose two ends name no model in
  common. Wire `TST-008` (Mark I) to `SYS-006` (Mark II) and the gate fails with
  a `disjoint-attribute` ERROR instead of a silently green tree — unfiltered or
  under the Mark I filter. Under the Mark II filter above it stays green because
  `TST-008` is pruned there and the link is never seen.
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

Regenerate the committed proxies with the shipped import tools:

```sh
scripts/import-code.sh
```

The script is the local equivalent of the shipped `code-proxies` GitHub
action: the same two tool calls, chained through a file instead of a pipe,
because under `pipefail` a bundle the renderer rejects reports as exit 141
from the tool that was working.

```sh
reqmd-code firmware --id-prefix CODE- -o "$bundle"
reqmd-import "$bundle" -o requirements/03-software/code
```

Both are release binaries, so both have to be on `PATH` — CI gets them from
setup, a local checkout from the release assets.

`reqmd-import` renders the bundle's level as-is, and this tree is built for
that: the generated documents declare `level: imported-requirements`, which is
the coverage token `03-software/schema.yaml` expects.

What that buys:

- 17 generated proxy requirements across three package pages, each carrying
  `x-reqmd.source-file`, `x-reqmd.source-line`, and `x-reqmd.symbol-kind`. Seven
  of them implement a software requirement and carry its `trace:`; the other 10
  are constants and typedefs and are `trace: []`, because a proxy has nothing to
  trace *to*. IDs hash `(package, symbol)`, so moving a symbol down a file keeps
  its ID and its link.
- `requirements/03-software/schema.yaml` expects coverage from
  `imported-requirements`, so **deleting or renaming the last symbol that
  implements a software requirement breaks the gate**: regenerate, and that
  requirement reports a `no upstream trace` warning naming itself, which
  `--strict` turns into a failure. That is the whole point: the trace is
  checkable, not decorative.
- `imported-from` in the generated schemas records only the **basename** of the
  `-o` directory, so the last segment has to stay `code`; any other name changes
  every generated schema and trips the drift check. `reqmd-import` never
  overwrites a hand-authored file, and writes **0 files** when the output is
  already current.
- That second run writing 0 files is what makes the CI drift check possible
  (next section).

### Is the import live in the pipeline?

Yes, and it is one shipped block: `dVoo/reqmd/.github/actions/code-proxies`
runs `reqmd-code` over the source root, renders the bundle with `reqmd-import`,
and leaves the generated documents where the `reqmd check` that follows reads
them. `reqmd-code` is a tree-sitter extractor (no model, no network) and
`reqmd-import` is a pure renderer; both ship in the same release as `reqmd`, and
the action calls the setup action itself to install them. So the pipeline never
trusts a stale generated page: a PR that edits a `.c` file without regenerating
fails.

The demo commits the generated pages, like reqmd's own repository does, because
they are the browseable half of the trace graph. That makes the CI job a
**freshness check** rather than the generator of record:

```yaml
- uses: dVoo/reqmd/.github/actions/code-proxies@v0.5-alpha
  with:
    src: firmware
    out: build/code-proxies/code        # scratch: not the committed tree
    id-prefix: CODE-
    link-tests: 'false'
```

The final segment of `out` is `code` on purpose: that basename is what
`imported-from` records in the rendered schemas, so a scratch render only
matches the committed tree if it ends the same way.

Committing the generated layer is a deliberate trade-off: the shipped
reusable workflows own their checkout (a pre-step is impossible), `baseline
diff` and `pr-report` see only what is committed, and `git clone && reqmd
check` has to work with no toolchain. A large repository can do the opposite
and generate the layer at run time with the same action.

The step after the render is a `diff -ru` against the committed tree, and
comparing the whole tree is what catches an edited `.c` file *and* a deleted
`.c` package: the renderer writes but never deletes, so regenerating in place
would leave the stale page behind and report a clean tree.

## Version pins: what "verified against" means

A `version:` on an upstream requirement and a `~N` on the trace that verified it
turn "this was reviewed" into "this was reviewed at v3". Bump the upstream and
the pin goes stale — that is reqmd's change-impact analysis.

Bump `SYS-001`'s `version: 2` to `version: 3` and run the gate:

```sh
reqmd check requirements
#   ❌  SW-001  outdated version pin: upstream SYS-001 is at v3, this requirement still pins ~2
#   ❌  TST-001  outdated version pin: upstream SYS-001 is at v3, this requirement still pins ~2
reqmd repin requirements          # dry run: lists the two rewrites
reqmd repin requirements --yes    # applies ~2 → ~3, leaving the prose untouched
```

`repin` proposes exactly those two: `SW-001`, which pins `system/SYS-001~2`,
and `TST-001`, which pins it too. `TST-001`'s other pin, `software/SW-001~3`,
already matches `SW-001`'s `version: 3`, so it is not touched.

A pin *ahead* of the upstream version is `predated`, always an ERROR, and
`repin` will not touch it — that is a data-integrity signal, not a formatting
one.

## Verification

The test specs are the verification measures; results are loaded per run with
`--results` and never written into the tree. Five measures are automated and
four are manual, which is where the two result sources come from:

| Source | Covers |
| --- | --- |
| `bench/bench.py` → `test-results/bench-tests.ctrf.json` | `TST-001`, `TST-002`, `TST-003`, `TST-007`, `TST-009` — the five bench runs |
| `reviews/results.md` | `TST-004` inspection, `TST-005` demonstration, `TST-006` review, `TST-008` Mark I inspection |

- The harness emits CTRF with `extra.x-reqmd.id` per test, pinned to the measure
  revision it ran against (`TST-001~1`), and exits non-zero on a failed
  measurement with `--strict`. The measurements are constants: it stands in for
  a rig, and swapping in real instrument output changes nothing else.
- The manual results pin the measure revision they were produced from
  (`trace: [TST-005~1]`, `[TST-006~2]`) and carry `x-reqmd.verifier`,
  `x-reqmd.verified-at`, and `x-reqmd.evidence`, an optional path into
  `reviews/evidence/` that is never resolved, so a result can be recorded
  before its minutes are written up. `reviews/schema.yaml` documents that
  block — `reqmd init --preset results` scaffolds it — but `--results` loads
  result documents without validating them against it, so a typo in `outcome`
  passes silently.
- Verdicts roll up the trace graph, so a requirement needs no result of its own.
  `VR-002` is the clean illustration: it passes `TST-006`, and because `SW-001`
  pins `system/SYS-001~2`, that single pass reaches four requirements over three
  levels — `VR-002 → TST-006 → {SYS-009, SW-001, SW-004} → SYS-001`. A
  requirement reached by several results reports one source, the failing one if
  there is a failure, and the order of the `--results` flags does not change
  which: set `VR-002` to `fail` and `SYS-001` fails against `reviews/results.md`
  with the CTRF report loaded too.
- `verify` is the method the author planned, not a result: `missing-verdict`
  (WARNING) and `failing-verdict` (ERROR) only run when `--results` is supplied,
  which is why every CI job that gates on verdicts passes the same two paths the
  local command does.

## CI

`.github/workflows/requirements.yml` has five jobs, each one shape of the
shipped reqmd surface. Every reqmd block in it is pinned to the same release
tag, `@v0.5-alpha` — no commits, no branches.

| Job | Block | What it proves |
| --- | --- | --- |
| `check` | `workflows/check.yml` (reusable) | every PR, and every push to `main`: strict gate, step summary, exit code 0/1/2 |
| `proxies` | `actions/code-proxies` + `diff -ru` | the committed proxies match a live render of `firmware/` |
| `variants` | `actions/setup` + raw CLI | both shooter models pass `--filter` and `--disjoint-check` |
| `verdicts` | `actions/setup` + raw CLI | bench harness → CTRF → `--results`, on push to `main` |
| `report` | `actions/pr-report` (composite) | one sticky PR comment with the semantic diff and the verdicts |

Two guards keep those jobs honest. `proxies` clears `build/code-proxies` before
the action, because `reqmd-import` never deletes and a stale scratch page would
hide a deleted source package. `variants` also runs the unfiltered gate and
asserts its filtered total is strictly smaller, because a filter that matched
everything would turn the job into a second copy of `check`.

The setup action installs `reqmd`, `reqmd-code` and `reqmd-import` together:
they are one pipeline, they ship in one release, one `SHA256SUMS.txt` carries
one checksum line per binary, and one `PATH` entry serves all three. So a job
that needs the import tools lists nothing extra — `code-proxies` calls setup
itself, and a repeat call only re-publishes the `PATH` entry. The checksum is
verified against the release's own `SHA256SUMS.txt`, which is transport and
asset integrity, not a supply-chain guarantee against a compromised release
host.

`--filter` is a `check.yml` input, so a model-specific gate can use the reusable
workflow. `--disjoint-check` is the one flag the reusable surface does not
expose, and that is why `variants` uses the setup action and calls the CLI — the
documented escape hatch for a flag the shipped workflows do not cover.

The gate owns its checkout and installs the checksum-verified release binaries.
`pr-report` never checks out: it runs in the job that owns the worktree (the
only place a freshly generated CTRF file exists), so that job runs the harness
itself first. On a fork pull request the token is read-only: the action detects
that and writes the report to the job step summary instead of the PR.

To see it: push this repository to GitHub, open a pull request that edits a
`reqmd` block or a `.c` file, and watch the comment appear.

### Publishing the tree

`.github/workflows/pages.yml` calls the shipped `workflows/pages.yml`, at the
same `@v0.5-alpha` tag, on push to `main` and on manual dispatch, and publishes
the HTML export. It needs Settings → Pages → Source = "GitHub Actions" first,
and it does not pass `--results`, so the published pages carry no verdict chips
— add a job using the setup action and `reqmd export html requirements
--results reviews -o _site` if you want them.

## What this demo deliberately leaves out

Submodule assembly (`--schema-dir` with `git subtree`), CSV importers,
test-to-symbol linking (`reqmd-code --link-tests`, off here because there are no
C unit tests), and semantic search (`reqmd serve --semantic`) are all supported
but not exercised here. The demo is about the four levels, the two models, the
pins, the code proxies, the verdicts, and the gate.

Domain data (40 m, 250 ms, 40 kg) is invented for the demo and is not
engineering advice about web shooters.
