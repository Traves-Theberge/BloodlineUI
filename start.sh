#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
BLOOD="${BLOOD:-$HOME/.local/share/blood-toolchains/0.0.24/blood}"
export BLOOD_DB="${BLOOD_DB:-$HOME/.cache/bloodlineui-native-0.0.24/store}"
export BLOOD_JOBS="${BLOOD_JOBS:-3}" BLOOD_THREADS="${BLOOD_THREADS:-3}"
if [[ ! -x "$BLOOD" ]] || ! "$BLOOD" --version | grep -q '0\.0\.24'; then
  echo "Blood 0.0.24 is required. Set BLOOD to its executable." >&2
  exit 1
fi
python3 scripts/catalog.py --check
mkdir -p build
"$BLOOD" build studio.main -o build/bloodlineui-studio
if [[ "${1:-}" == "--build-only" ]]; then exit 0; fi
exec build/bloodlineui-studio "$@"
