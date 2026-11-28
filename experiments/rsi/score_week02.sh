#!/usr/bin/env bash
set -euo pipefail

here=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)
if [[ ${1:-} == --help || ${1:-} == -h ]]; then
    exec python3 "$here/score_week02.py" "$@"
fi
export PATH="$HOME/.local/bin:$PATH"
export PLE_KIT="${PLE_KIT:-$HOME/ple_harness/ple}"
python="$PLE_KIT/.venv/bin/python"
if [[ ! -x "$python" ]]; then
    printf 'PLE kit environment missing at %s. See experiments/rsi/REPRODUCE.md.\n' "$python" >&2
    exit 1
fi
exec "$python" "$here/score_week02.py" "$@"
