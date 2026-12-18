---
on:
  roles: [admin, maintain, write]
  slash_command:
    name: agent
    events: [pull_request_comment, pull_request_review_comment]

permissions:
  contents: read
  issues: read
  pull-requests: read

engine:
  id: pi
  model: deepseek-flash
  model-provider: openai
  model-catalog: false
  env:
    OPENAI_BASE_URL: https://api.deepseek.com
    OPENAI_API_KEY: ${{ secrets.DEEPSEEK_API_KEY }}
    CODEX_API_KEY: ${{ secrets.DEEPSEEK_API_KEY }}
  config: |
    {
      "model": {
        "api": "openai-completions",
        "reasoning": true,
        "input": ["text"],
        "contextWindow": 1048576,
        "maxTokens": 393216
      }
    }

network:
  allowed:
    - defaults
    - api.deepseek.com
    - github.com
    - objects.githubusercontent.com
    - release-assets.githubusercontent.com

pre-agent-steps:
  - name: Install reqmd
    uses: dVoo/reqmd/.github/actions/setup@4c110e8fbb5436198b6227bc5071bc06bdd41ea9 # v0.6-alpha
    with:
      version: v0.6-alpha
  - name: Expose reqmd and install Agent Skills
    run: |
      set -euo pipefail
      bin="/tmp/gh-aw/reqmd-bin"
      mkdir -p "$bin"
      for tool in reqmd reqmd-code reqmd-import; do
        src="$(command -v "$tool")"
        install -m 0755 "$src" "$bin/$tool"
      done
      echo "$bin" >> "$GITHUB_PATH"
      reqmd skill install
      mkdir -p .git/info
      grep -qxF '.agents/' .git/info/exclude 2>/dev/null || echo '.agents/' >> .git/info/exclude

tools:
  github:
    min-integrity: approved
    trusted-users: ${{ vars.TRUSTED_USERS }}

safe-outputs:
  staged: true # Remove after Phase 6 dry-run succeeds
  push-to-pull-request-branch:
    required-labels: [agent-managed]
    required-title-prefix: "[agent] "
    max: 1
  add-comment:
    max: 1
  reply-to-pull-request-review-comment:
    max: 5
  noop:
  threat-detection:
    model: deepseek-flash
    engine:
      id: copilot
      model-catalog: false
      env:
        COPILOT_PROVIDER_BASE_URL: https://api.deepseek.com
        COPILOT_PROVIDER_API_KEY: ${{ secrets.DEEPSEEK_API_KEY }}
        COPILOT_PROVIDER_TYPE: openai
        COPILOT_PROVIDER_WIRE_API: completions
    continue-on-error: false

max-turns: 30
---

A trusted reviewer invoked `/agent` on this pull request with the instruction:
"${{ steps.sanitized.outputs.text }}"

Follow these instructions strictly:
1. Read `AGENTS.md`, then read the reqmd skills installed at `.agents/skills/`: `reqmd-authoring/SKILL.md` (how to author and edit requirements) and `reqmd-usage/SKILL.md` (CLI, checks, exit codes). Inspect the checked-out PR branch with `git diff`, commit history, and the trusted review discussion; read code from the checked-out branch, not MCP diff tools.
2. Determine whether the reviewer is requesting changes or asking a question:
   - **If changes are requested:**
     - Edit the requirements markdown (and related files such as `firmware/*.c` trace directives) following the reqmd authoring skill and `AGENTS.md`: keep requirement IDs stable, allocate the next free `<id-prefix>NNN`, keep `trace:` links and `~N` version pins correct (`reqmd repin requirements --yes` when an upstream `version:` changes).
     - Run the repository's full verification commands from `AGENTS.md` in order (`scripts/import-code.sh`, `python3 bench/bench.py --strict -o test-results/bench-tests.ctrf.json`, `reqmd check requirements --strict --results reviews --results test-results/bench-tests.ctrf.json`, both variant checks) and verify everything passes.
     - Push a clean, descriptive commit to the PR branch via `push-to-pull-request-branch`, excluding generated artifacts (`requirements/03-software/code/`, `test-results/`, `.agents/`).
     - Post a concise reply summarizing what changed (with requirement IDs) and the verification results: use `reply-to-pull-request-review-comment` when triggered from an inline review comment, otherwise `add-comment`.
   - **If the comment is purely a question or design discussion:**
     - Answer concisely via comment and finish with `noop` (do not push empty commits).
3. Never modify `.github/workflows/`, `AGENTS.md`, weaken `--strict`, skip tests, or edit `reviews/results.md` to make checks pass.
