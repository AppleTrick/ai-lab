"""Scan inert fixtures; never import or execute the scanned code."""
from datetime import datetime, timezone
from hashlib import sha256
from pathlib import Path
import json
import os
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[2]
STUDY = ROOT / "assets/skillspector/synthetic-2026-12-02"
FIXTURES = STUDY / "fixtures"


def main():
    plan = json.loads((STUDY / "plan.json").read_text(encoding="utf-8"))
    scanner = ROOT / ".venv-skillspector/Scripts/skillspector.exe"
    if not scanner.is_file():
        raise SystemExit("Project SkillSpector installation not found")
    run_dir = STUDY / "runs" / datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")
    run_dir.mkdir(parents=True, exist_ok=False)
    command = [str(scanner), "scan", str(FIXTURES), "--recursive", "--no-llm", "--format", "json"]
    hashes = {p.relative_to(STUDY).as_posix(): sha256(p.read_bytes()).hexdigest()
              for p in sorted(FIXTURES.rglob("*")) if p.is_file()}
    hashes["plan.json"] = sha256((STUDY / "plan.json").read_bytes()).hexdigest()
    environment = dict(os.environ, PYTHONIOENCODING="utf-8")
    started = datetime.now(timezone.utc).isoformat()
    result = subprocess.run(command, cwd=ROOT, env=environment, capture_output=True, timeout=180)
    (run_dir / "report.json").write_bytes(result.stdout)
    (run_dir / "stderr.txt").write_bytes(result.stderr)
    metadata = {"command": command, "cwd": str(ROOT), "started_at_utc": started,
                "finished_at_utc": datetime.now(timezone.utc).isoformat(),
                "exit_code": result.returncode, "input_sha256": hashes,
                "python": sys.version, "fixture_code_executed": False}
    (run_dir / "execution.json").write_text(json.dumps(metadata, indent=2), encoding="utf-8")
    report = json.loads(result.stdout.decode("utf-8"))
    rows = []
    expected = {case["name"]: case for case in plan["cases"]}
    for item in report["skills"]:
        rows.append({"name": item["name"], "expected_signal": expected[item["name"]]["expected_signal"],
                     "score": item["risk_score"], "severity": item["risk_severity"],
                     "recommendation": item["risk_assessment"]["recommendation"],
                     "status": item["analysis_completeness"]["status"],
                     "llm_requested": item["metadata"]["llm_requested"],
                     "inference_usage": item["metadata"]["inference_usage"],
                     "issues": [{"id": issue["id"], "severity": issue["severity"],
                                 "location": issue["location"], "explanation": issue["explanation"]}
                                for issue in item["issues"]]})
    (run_dir / "summary.json").write_text(json.dumps(rows, indent=2, ensure_ascii=False), encoding="utf-8")
    print("Run:", run_dir.relative_to(ROOT).as_posix())
    print("Exit:", result.returncode)
    print("Completeness:", json.dumps(report["analysis_completeness"], ensure_ascii=False))
    for row in rows:
        print(row["name"], row["score"], row["severity"], row["status"],
              ",".join(issue["id"] for issue in row["issues"]) or "no findings")
    assert {row["name"] for row in rows} == set(expected), "Missing or unexpected fixtures"
    assert report["skills_omitted"] == 0, "Some fixtures were omitted"
    assert all(not row["llm_requested"] and not row["inference_usage"] for row in rows)
    current_hashes = {p.relative_to(STUDY).as_posix(): sha256(p.read_bytes()).hexdigest()
                      for p in FIXTURES.rglob("*") if p.is_file()}
    assert all(current_hashes.get(key) == value for key, value in hashes.items() if key != "plan.json")
    return result.returncode


if __name__ == "__main__":
    raise SystemExit(main())
