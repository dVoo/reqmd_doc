#!/bin/sh
# Render the code-proxy layer from firmware/. The layer is not committed (see
# .gitignore); every check that expects it must render it first. CI runs this
# same script after the shipped setup action installs the three binaries.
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

# The generated package documents trace to software requirements, so their
# x-reqmd.upstream must name the software document (reqmd-check rejects a
# cross-document trace outside upstream as undeclared-upstream). The umbrella
# root document never receives these tokens and stays a strict top boundary.
reqmd-code firmware --id-prefix CODE- --upstream software -o "$bundle"
reqmd-import "$bundle" -o "$out"

# reqmd-import never deletes: a source package that disappeared leaves its old
# page behind. In CI the clone starts without the generated directory, so no
# stale page survives there; locally, remove the package directory by hand.
echo "code proxies regenerated in $out" >&2
