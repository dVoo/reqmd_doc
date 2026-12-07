#!/bin/sh
# Render the code-proxy layer from firmware/ — the local equivalent of the
# shipped `code-proxies` GitHub action. The layer is not committed (see
# .gitignore); every check that expects it must render it first.
#
# Usage: scripts/import-code.sh [out-dir]     (default: the committed tree)
set -eu
cd "$(dirname "$0")/.."

out="${1:-requirements/03-software/code}"

# Two steps over a file, never `reqmd-code | reqmd-import`: under pipefail a
# bundle the renderer rejects can leave the writer dying of SIGPIPE, and the
# step then reports 141 from the tool that was working. A file keeps each
# tool's own exit status (1 bundle rejected, 2 destination unwritable); it is
# cleaned up on exit.
# INT/TERM exit explicitly: a shell that resumes after an INT handler (dash)
# would otherwise delete the bundle and carry on with the next command.
bundle="$(mktemp "${TMPDIR:-/tmp}/reqmd-code-bundle.XXXXXX")"
trap 'rm -f "$bundle"' EXIT
trap 'exit 130' INT TERM

reqmd-code firmware --id-prefix CODE- -o "$bundle"
reqmd-import "$bundle" -o "$out"

# reqmd-import never deletes: a source package that disappeared leaves its old
# page behind. The CI drift check catches it; locally, remove it by hand.
echo "code proxies regenerated in $out" >&2
