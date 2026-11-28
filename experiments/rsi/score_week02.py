"""Score the six Week 2 RSI deliverables with the official PLE evaluator."""

import argparse
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import zipfile


REPO = Path(__file__).resolve().parents[2]
CASES_PATH = Path(__file__).with_name("week02_replay.json")
KIT_COMMIT = "8320f0402fdca9f42476607f72bcfd5271cd50c9"


def checksum(path):
    with path.open("rb") as file:
        return hashlib.file_digest(file, "sha256").hexdigest()


def prepare(run, kit, cases, override):
    sys.path.insert(0, str(kit))
    from kit import artifacts, export, spec

    dev_set = kit / "eval/dev_set.yaml"
    digest = artifacts.dev_set_digest(dev_set)
    dev = artifacts.load_dev_set(dev_set)
    entry = run / "entry"
    entry.mkdir()
    (entry / "submission.yaml").write_text(
        "name: rsi-week02-replay\n"
        "model_api: openai-compatible/qwen3.5-plus\n"
        "model_base_url: https://uniapi.thingo.com.cn/v1\n"
        "serve: /bin/false\n",
        encoding="utf-8",
    )
    task_manifests = {}
    expected = {}
    for case in cases:
        task = case["task"]
        target = case["target"]
        source = override or (REPO / case["source"])
        sha = checksum(source)
        if override is None and sha != case["sha256"]:
            raise ValueError(f"{task}: artifact checksum differs from the recorded input")
        if target.endswith(".docx"):
            with zipfile.ZipFile(source) as document:
                if "word/document.xml" not in document.namelist() or document.testzip():
                    raise ValueError(f"{task}: expected a readable .docx")
        elif not source.is_file() or source.stat().st_size == 0:
            raise ValueError(f"{task}: artifact is empty")
        dest = entry / "artifacts" / task / "files" / target
        dest.parent.mkdir(parents=True)
        shutil.copyfile(source, dest)
        task_manifests[task] = {
            "dev_set": digest,
            "files": {target: artifacts.file_blob_id(dest)},
            "deleted": [],
            "skipped": [],
        }
        expected[task] = (target, sha)
    export.write_manifest(entry / "artifacts", {
        "format": artifacts.FORMAT,
        "created": datetime.now(timezone.utc).isoformat(),
        "dev_set": digest,
        "harness": {"name": "rsi-week02-replay"},
        "tasks": task_manifests,
    })
    spec.load(entry)
    review = artifacts.review_directory(entry, dev)
    if not review.accepted or any(review.tasks[task].status != artifacts.OK for task in expected):
        raise ValueError("\n".join(review.lines()))
    with tempfile.TemporaryDirectory(dir=run) as check:
        materialized = Path(check)
        artifacts.materialize(
            review, dev, lambda name: (entry / name).open("rb"), materialized, only=list(expected)
        )
        for task, (target, sha) in expected.items():
            recovered = materialized / task / "files" / target
            if review.tasks[task].status != artifacts.OK or checksum(recovered) != sha:
                raise ValueError(f"{task}: PLE could not recover the exact artifact")
            print(f"{task}: verified {sha}", flush=True)
    return entry


def main():
    catalog = json.loads(CASES_PATH.read_text(encoding="utf-8"))
    aliases = {case["alias"]: case for case in catalog}
    task_ids = {case["task"]: case for case in catalog}
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("task", choices=["all", *aliases, *task_ids])
    parser.add_argument("--prepare-only", action="store_true", help="validate and unpack the replay, without grading")
    parser.add_argument("--artifact", type=Path, help="grade a different deliverable for one selected task")
    parser.add_argument("--tasks-dir", type=Path, default=os.environ.get("PLE_TASK_ROOT"),
                        help="existing PLE task directories, or use the kit's Hugging Face download")
    parser.add_argument("--env-file", type=Path, help="local PLE credentials, outside the repository")
    parser.add_argument("--out", type=Path, help="a new run directory")
    args = parser.parse_args()
    if args.artifact and args.task == "all":
        parser.error("--artifact requires one task")

    kit = Path(os.environ.get("PLE_KIT", Path.home() / "ple_harness/ple")).resolve()
    head = subprocess.run(["git", "-C", str(kit), "rev-parse", "HEAD"],
                          capture_output=True, text=True)
    if head.returncode or head.stdout.strip() != KIT_COMMIT:
        parser.error(f"check out PLE kit commit {KIT_COMMIT} in {kit}")
    if args.tasks_dir and not args.prepare_only and not args.tasks_dir.is_dir():
        parser.error(f"task directory not found: {args.tasks_dir}")
    if args.env_file and not args.prepare_only and not args.env_file.is_file():
        parser.error(f"env file not found: {args.env_file}")
    cases = catalog if args.task == "all" else [aliases.get(args.task) or task_ids[args.task]]
    needs_judge = any(case["judge"] for case in cases)
    if not args.prepare_only and needs_judge and not args.env_file:
        if not all(os.environ.get(name) for name in ("JUDGE_BASE_URL", "JUDGE_MODEL", "JUDGE_API_KEY")):
            parser.error("set JUDGE_BASE_URL, JUDGE_MODEL and JUDGE_API_KEY, or pass --env-file")
    if args.out:
        run = args.out.resolve()
        if run.is_relative_to(REPO):
            parser.error("--out must be outside the repository so PLE can inspect its artifacts")
        run.mkdir(parents=True, exist_ok=False)
    else:
        parent = Path.home() / "ple-rsi-replays"
        parent.mkdir(parents=True, exist_ok=True)
        run = Path(tempfile.mkdtemp(prefix=f"{args.task}-", dir=parent))
    print(f"Run directory: {run}", flush=True)
    entry = prepare(run, kit, cases, args.artifact)
    if args.prepare_only:
        print(f"Prepared replay entry: {entry}")
        return 0

    logs = run / "score"
    command = [
        sys.executable, str(kit / "eval/run.py"), "--artifacts", str(entry),
        "--tasks", ",".join(case["task"] for case in cases), "--trials", "1",
        "--attempts", "1", "--out", str(logs),
    ]
    if args.tasks_dir:
        command += ["--tasks-dir", str(args.tasks_dir.resolve())]
    if args.env_file:
        command += ["--env-file", str(args.env_file.resolve())]
    result = subprocess.run(command, cwd=kit)
    report = logs / "results.json"
    if not report.is_file():
        print(f"No scoring report. See the evaluator output and {logs}", file=sys.stderr)
        return result.returncode or 1
    rows = {row["id"]: row for row in json.loads(report.read_text(encoding="utf-8"))["tasks"]}
    failed = bool(result.returncode)
    for case in cases:
        task = case["task"]
        row = rows.get(task, {})
        if not row.get("measured") or row.get("status") != "ok" or row.get("score") is None:
            print(f"{task}: unmeasured ({row.get('status', 'missing')})", file=sys.stderr)
            failed = True
        else:
            grade = logs / row["trial"] / "verifier/grade.json"
            scorer_output = f"  ({grade})" if grade.is_file() else ""
            print(f"{task}: {row['score']:.3f}{scorer_output}")
    print(f"Scoring report: {report}")
    return int(failed)


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, ValueError, zipfile.BadZipFile) as exc:
        sys.exit(str(exc))
