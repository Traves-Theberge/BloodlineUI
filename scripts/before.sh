#!/bin/bash
# Run the original Studio with the same options and working directory as ./start.sh.
set -euo pipefail
cd "$(dirname "$0")/.."
base=464f64ec2daec1b6e10dfa0d2ce4b4710fa7aa5c
snapshot="$(mktemp -d "${TMPDIR:-/tmp}/bloodlineui-before.XXXXXX")"
trap 'rm -rf "$snapshot"' EXIT
mkdir "$snapshot/source"
git archive "$base" -- gallery packages docs scripts package.lock workspace.blood start.sh | tar -x -C "$snapshot/source"
# The live workspace's store is bound to its source root.
# The archived launcher requires 0.0.24 even when BLOOD points to the current compiler.
if [[ -n "${BLOOD_BEFORE:-}" ]]; then
  BLOOD="$BLOOD_BEFORE"
elif [[ -n "${BLOOD:-}" && "$("$BLOOD" --version)" != "blood 0.0.24 "* ]]; then
  unset BLOOD
fi
BLOOD="${BLOOD:-}" BLOOD_DB="$snapshot/store" "$snapshot/source/start.sh" --build-only
"$snapshot/source/build/bloodlineui-studio" "$@"
