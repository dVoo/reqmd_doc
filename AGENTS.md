# AGENTS.md

## Repository overview

`reqmd` requirements-demo repo for "Spider-Man's Web Shooters": a V-model requirements tree backed by stub C firmware and a Python bench harness. Authored requirements are the source of truth; generated artifacts are never committed.

- `requirements/` — five requirement documents plus a `schema.yaml` per directory: `01-stakeholder`, `02-system`, `03-software`, `04-system-tests`, `05-software-tests`. Shared attributes live in `.reqmd/schemas/base.yaml`.
- `requirements/03-software/code/` — GENERATED (gitignored) code-proxy package documents rendered from `firmware/`.
- `firmware/*.c` — C sources carrying `// reqmd:trace <ID>` directives: `limiter`, `regulator`, `retraction`.
- `bench/bench.py` — stdlib-only stand-in for the bench rig; emits CTRF to `test-results/bench-tests.ctrf.json` (GENERATED, gitignored).
- `reviews/` — manual verification records and evidence (`results.md`, `schema.yaml`, `evidence/*.md`).
- `scripts/import-code.sh` — `reqmd-code` + `reqmd-import` pipeline that renders `firmware/` into `requirements/03-software/code/`.
- `.github/workflows/requirements.yml`, `pages.yml` — CI (reference only; do not edit).
- `README.md` — full documentation of the pipeline and CLI usage.

## Toolchain and reqmd skills

`python3` (stdlib only) and the v0.6-alpha binaries `reqmd`, `reqmd-code`, `reqmd-import` on `PATH`. The agentic workflows install them with the `dVoo/reqmd` setup action (pinned to `v0.6-alpha`), expose them via `/tmp/gh-aw/reqmd-bin` on `PATH`, and run `reqmd skill install` before the agent starts, which writes the bundled Agent Skills to `.agents/skills/` (Pi discovers that directory automatically):

- `.agents/skills/reqmd-authoring/SKILL.md` — how to write and edit requirement markdown, IDs, attributes, traces, version pins, rationale.
- `.agents/skills/reqmd-usage/SKILL.md` — reqmd CLI, check modes, filters, exit codes.
- `.agents/skills/reqmd-importers/SKILL.md` — importers/bundles (only relevant when working with `reqmd-code`/`reqmd-import`).

Read the relevant skill before editing requirements. Locally install with the same steps (or run `reqmd skill install` after putting the three binaries on `PATH`); `.agents/` is generated and must not be committed.

## Verification commands

There is no separate build step and no standalone linter or typechecker configured: `reqmd check --strict` is the schema, trace, coverage, and verdict gate; `bench/bench.py` is the test harness. Run these in order from the repo root — render first or the gate fails on the missing generated code layer:

```sh
scripts/import-code.sh
python3 bench/bench.py --strict -o test-results/bench-tests.ctrf.json
reqmd check requirements --strict --results reviews --results test-results/bench-tests.ctrf.json
reqmd check requirements --strict
reqmd check requirements --strict --disjoint-check variant --filter 'variant == nil or "Mark I" in variant'
reqmd check requirements --strict --disjoint-check variant --filter 'variant == nil or "Mark II" in variant'
```

Optional Python lint (not run in CI): `ruff check bench/bench.py`.

## reqmd authoring conventions

- One requirement per heading (`## <ID>: <Title>`, or `###` under a section heading) followed by a fenced ```` ```reqmd ```` YAML block and prose. IDs use the document's `id-prefix` from its `schema.yaml`; keep existing IDs stable and allocate the next free `NNN` for new ones.
- Attributes must satisfy the document schema (which composes `.reqmd/schemas/base.yaml` — `owner`, `verify`, `variant`, etc.). Do not add undeclared attributes; `unevaluatedProperties: false` rejects them.
- Traces point upstream as `trace: [document/ID~N]` (e.g. `[system/SYS-001~2]`). The `~N` version pin must match the upstream requirement's `version:`; after changing an upstream `version:`, run `reqmd repin requirements --yes`. `requires-trace-from` declares which document types must cover each level.
- System and software test documents each verify only their own level; keep `--disjoint-check variant` green for both `Mark I` and `Mark II`.
- Firmware `firmware/*.c` edits keep `// reqmd:trace <ID>` directives attached to the traced symbol. Never hand-edit or revert a file carrying `<!-- reqmd: generated -->`.
- Do not fabricate `reviews/results.md` sign-offs; evidence lives in `reviews/evidence/`.
- Never commit generated paths: `requirements/03-software/code/`, `test-results/`, `html-out/`, `_site/`, `.agents/`. Keep the import output directory basename exactly `code` (generated schemas record it as `imported-from`); delete stale `requirements/03-software/code/<pkg>/` locally when its `firmware/*.c` source is removed.
- C (`firmware/*.c`): 4-space indent, braces on their own line for functions, `//` comments, fixed-width integer types (`stdint.h`). Python (`bench/bench.py`): 4-space indent, double quotes, f-strings, stdlib only, ruff defaults.
- Commits: short imperative sentence case, no Conventional Commit prefix (see `git log`), one coherent change per commit.

## Hard boundaries

- Never modify `.github/workflows/`, `AGENTS.md`, or CI/security configuration unless the task explicitly instructs it.
- Never disable, skip, delete, weaken tests/checks/`--strict` flags, or alter `reviews/` verdicts to make a gate pass; fix the root cause.
- Do not commit generated artifacts or fabricated verification results.
