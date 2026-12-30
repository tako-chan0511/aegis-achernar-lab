from pathlib import Path
from datetime import datetime, timezone
from run_sprint2 import schema_profile
import subprocess
import hashlib
import json
import os
import shutil
import sys
import tarfile

root = Path.cwd()
fixture = root / "samples/sprint4"
cases = sys.argv[1:]

def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

def now():
    return datetime.now(timezone.utc).isoformat()

def save(p, data):
    p.write_text(
        json.dumps(data, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8"
    )

assert cases and all(
    c in ("npm-prod", "npm-dev", "requirements-direct",
          "requirements-metadata", "cycle", "conditional")
    for c in cases
)

subprocess.run(
    ["python3", "-B", "samples/sprint4/verify.py"],
    check=True
)

assert sha(fixture / "freeze.json") == (
    "85a15e012c1d0957d89c3f8fdb8142824"
    "c9a619868b830a20bb32aef40593da0"
)

errors, checker, formats, missing = schema_profile()
assert not missing, missing

run_id = datetime.now(timezone.utc).strftime(
    "S4-%Y%m%dT%H%M%S%fZ"
) + "-" + cases[0]

run = root / "results/sprint4" / run_id
cache = root / ".cache/sprint4-execution" / run_id

run.mkdir(parents=True, exist_ok=False)
cache.mkdir(parents=True, exist_ok=False)

shutil.copy2(fixture / "freeze.json", run)
shutil.copy2(__file__, run / "runner.py")

plan = root / "management/poc/achernar.json"
plan_hash = sha(plan)

save(run / "plan-snapshot.json", {
    "run_id": run_id,
    "cases": cases,
    "expectation_revision": 3,
    "fixture_revision": 1,
    "target_ids": [
        "TP-A-02-02-002", "TP-A-06-03-001"
    ],
    "management_sha256": plan_hash,
    "freeze_sha256": sha(fixture / "freeze.json")
})

base_env = {
    k: v for k, v in os.environ.items()
    if not k.startswith("TRIVY_")
    and k != "VIRTUAL_ENV"
}

version = subprocess.check_output(
    ["${TRIVY_EXECUTABLE}", "--version"],
    text=True, env=base_env
)
assert "Version: 0.77.0" in version
(run / "trivy-version.txt").write_text(version)

executions, validation = [], []
stop = False

for case in cases:
    folder = run / case
    folder.mkdir()

    expected = fixture / case / "expected.json"
    shutil.copy2(expected, folder)

    profile = json.loads(
        expected.read_text()
    )["runtime_profile"]

    env = base_env.copy()

    if profile["virtual_env"]:
        env["VIRTUAL_ENV"] = str(
            fixture / case / profile["virtual_env"]
        )

    for fmt, suffix, schema in [
        ("cyclonedx", "cdx", "cyclonedx-1.7.schema.json"),
        ("spdx-json", "spdx", "spdx-2.3.schema.json"),
    ]:
        output = folder / f"{case}.{suffix}.json"

        cmd = [
            "${TRIVY_EXECUTABLE}", "--config", "",
            "--cache-dir", str(cache),
            "--timeout", "5m", "fs",
            "--disable-telemetry", "--skip-version-check",
            "--offline-scan", "--skip-db-update",
            "--skip-java-db-update",
            "--pkg-types", "library",
            "--scanners", "license"
        ]

        if profile["include_dev_deps"]:
            cmd.append("--include-dev-deps")

        cmd += [
            "--format", fmt,
            "--output", str(output),
            f"samples/sprint4/{case}/input"
        ]

        print(f"\n=== {case} / {fmt} ===", flush=True)
        started = now()

        with (folder / f"{suffix}.stdout.log").open("wb") as out, \
             (folder / f"{suffix}.stderr.log").open("wb") as err:
            try:
                result = subprocess.run(
                    cmd, stdout=out, stderr=err,
                    env=env, timeout=330
                )
                code = result.returncode
                timed_out = False
            except subprocess.TimeoutExpired:
                code, timed_out = 124, True

        executions.append({
            "case": case, "format": fmt,
            "argv": cmd, "cwd": str(root),
            "virtual_env": env.get("VIRTUAL_ENV"),
            "started_at": started,
            "finished_at": now(),
            "exit_code": code,
            "watchdog_timeout": timed_out,
            "output_exists": output.is_file(),
            "output_sha256": sha(output)
                if output.is_file() else None
        })

        save(run / "execution.json", executions)
        print("Exit code:", code)

        if code != 0 or not output.is_file():
            print("生成失敗。追加実行せず停止。")
            stop = True
            break

        try:
            doc = json.loads(output.read_text())
            observed = errors(doc, schema)

            declaration_ok = (
                doc.get("bomFormat") == "CycloneDX"
                and doc.get("specVersion") == "1.7"
            ) if suffix == "cdx" else (
                doc.get("spdxVersion") == "SPDX-2.3"
                and doc.get("dataLicense") == "CC0-1.0"
            )

            passed = declaration_ok and not observed

            validation.append({
                "case": case,
                "file": str(output.relative_to(run)),
                "schema": schema,
                "declaration_matched": declaration_ok,
                "errors": observed,
                "structural_passed": passed
            })

            print("Schema errors:", len(observed))
            print("Schema verdict:", "PASS" if passed else "FAIL")

        except Exception as exc:
            validation.append({
                "case": case,
                "file": str(output.relative_to(run)),
                "validation_exception": str(exc),
                "structural_passed": False
            })
            print("Validation error:", exc)

    if stop:
        break

save(run / "schema-validation.json", validation)

post = subprocess.run(
    ["python3", "-B", "samples/sprint4/verify.py"],
    capture_output=True, text=True
)

save(run / "preservation.json", {
    "fixture_unchanged": post.returncode == 0,
    "fixture_check_stdout": post.stdout,
    "fixture_check_stderr": post.stderr,
    "management_unchanged": sha(plan) == plan_hash
})

save(run / "checksums.json", {
    str(p.relative_to(run)): sha(p)
    for p in sorted(run.rglob("*"))
    if p.is_file() and p.name != "checksums.json"
})

archive = Path("${TMP_ROOT}") / f"{run_id}.tar.gz"

with tarfile.open(archive, "w:gz") as tar:
    tar.add(run, arcname=run_id)

print("\n=== 実行結果 ===")
print("RUN ID:", run_id)
print("実行回数:", len(executions))
print("証跡保存先:", run)
print("添付ファイル:", archive)
print("Archive SHA-256:", sha(archive))
print("Fixed fixture:", post.returncode == 0)
print("Management unchanged:", sha(plan) == plan_hash)
