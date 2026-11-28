"""Generate and read back an LES Word note from the original task files."""

import argparse
import json
import os
from pathlib import Path
import sys


SKILLS = Path(__file__).resolve().parent / "rsi-flow-spring-boot/core-flow/src/main/resources/skills"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--tasks-dir", type=Path, default=os.environ.get("PLE_TASK_ROOT"), required=not os.environ.get("PLE_TASK_ROOT"))
    parser.add_argument("--out", type=Path, required=True, help="a new output directory")
    args = parser.parse_args()
    tasks = args.tasks_dir.resolve()
    task = tasks / "les-mesh-resolution"
    instruction = task / "instruction.md"
    if not instruction.is_file() or not (task / "environment/files").is_dir():
        parser.error(f"expected LES instruction.md and environment/files in {task}")
    out = args.out.resolve()
    out.mkdir(parents=True, exist_ok=False)
    os.environ.update(PLE_TASK_ROOT=str(tasks), PLE_ARTIFACT_ROOT=str(out))
    sys.path.insert(0, str(SKILLS))
    import export_les_docx
    import les_resolution_evidence
    import roundtrip_schema_guard
    from skill_common import merge_defaults

    board = merge_defaults({
        "task_id": "les-mesh-resolution",
        "task_dir": "les-mesh-resolution/environment/files",
        "instruction": instruction.read_text(encoding="utf-8-sig"),
        "expected_schema": {"format": "docx"},
    })
    board = les_resolution_evidence.run(board)
    evidence = board["les_resolution_review"]
    if "resolution_index" not in evidence:
        raise SystemExit(board["draft_output"])
    board = roundtrip_schema_guard.run(export_les_docx.run(board))
    (out / "blackboard.json").write_text(json.dumps(board, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    if not board["schema_ok"]:
        raise SystemExit(board["schema_error"])
    print(f"Verified LES resolution index: {evidence['resolution_index']:.1f}")
    print(f"Review disposition: {board['route_status']}")
    print(f"Word: {board['artifact_path']}")


if __name__ == "__main__":
    main()
