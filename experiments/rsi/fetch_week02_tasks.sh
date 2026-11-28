#!/usr/bin/env bash
set -euo pipefail

if [[ $# -eq 1 && ( ${1:-} == --help || ${1:-} == -h ) ]]; then
    printf 'Usage: bash fetch_week02_tasks.sh [DATA_DIRECTORY]\n'
    printf 'Downloads the six PLE tasks into DATA_DIRECTORY/tasks using your Hugging Face access.\n'
    exit 0
fi
if [[ $# -gt 1 || ${1:-} == -* ]]; then
    printf 'Usage: bash fetch_week02_tasks.sh [DATA_DIRECTORY]\n' >&2
    exit 2
fi

here=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)
kit="${PLE_KIT:-$HOME/ple_harness/ple}"
python="$kit/.venv/bin/python"
if [[ ! -x "$python" ]]; then
    printf 'PLE kit environment missing at %s. See experiments/rsi/REPRODUCE.md.\n' "$python" >&2
    exit 1
fi

"$python" - "$here/week02_replay.json" "${1:-$HOME/ple_harness/data}" <<'PY'
import json
from pathlib import Path
import sys

from huggingface_hub import snapshot_download
from huggingface_hub.errors import GatedRepoError


dataset = "google/physical-engineerings-last-exam"
revision = "e0c21fa558c3127785656398e3b3bd7da5e5a5a6"
catalog = Path(sys.argv[1])
destination = Path(sys.argv[2]).expanduser().resolve()
task_ids = [entry["task"] for entry in json.loads(catalog.read_text(encoding="utf-8"))]
try:
    snapshot_download(
        repo_id=dataset,
        repo_type="dataset",
        revision=revision,
        allow_patterns=[f"tasks/{task}/**" for task in task_ids],
        local_dir=destination,
    )
except GatedRepoError:
    raise SystemExit(
        f"Request access at https://huggingface.co/datasets/{dataset}, then sign in or set HF_TOKEN."
    ) from None

tasks = destination / "tasks"
missing = []
for task in task_ids:
    folder = tasks / task
    for filename in ("instruction.md", "task.toml"):
        if not (folder / filename).is_file():
            missing.append(f"{task}/{filename}")
    for directory in ("environment", "tests"):
        if not (folder / directory).is_dir():
            missing.append(f"{task}/{directory}/")
if missing:
    raise SystemExit("Incomplete task download: " + ", ".join(missing))

print(f"Verified {len(task_ids)} tasks. PLE_TASK_ROOT: {tasks}")
PY
