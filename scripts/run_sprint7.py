#!/usr/bin/env python3
"""Sprint 7: 固定条件での性能・資源測定。"""

import csv
import hashlib
import json
import os
import platform
import shutil
import statistics
import subprocess
import time
from datetime import datetime, timezone
from pathlib import Path

from run_sprint1 import inspect

ROOT = Path(__file__).resolve().parents[1]
CACHE = ROOT / ".cache/trivy"
INPUT = ROOT / "samples/python"

PROTECTED = [
    "scripts/run_sprint1.py",
    "samples/python/requirements.txt",
    "management/poc/achernar.json",
    ".cache/trivy/db/trivy.db",
    ".cache/trivy/db/metadata.json",
]

REPEAT = 5
PARALLEL = 1


def sha256(path):
    with path.open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()


def snapshot():
    return {p: sha256(ROOT / p) for p in PROTECTED}


def save_json(path, data):
    path.write_text(
        json.dumps(data, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def utc_now():
    return datetime.now(timezone.utc).isoformat()


def background():
    return {
        "recorded_at": utc_now(),
        "load_average": os.getloadavg(),
        "meminfo": Path("/proc/meminfo").read_text(),
        "proc_stat": Path("/proc/stat").read_text(),
    }


def summarize(values):
    return {
        "min": min(values),
        "max": max(values),
        "mean": statistics.mean(values),
        "median": statistics.median(values),
        "stdev": statistics.stdev(values),
    }


def main():
    trivy = shutil.which("trivy")
    assert trivy, "Trivy not found"

    version = subprocess.check_output(
        [trivy, "--version"], text=True
    ).strip()

    assert version.splitlines()[0] == "Version: 0.77.0"

    run_id = datetime.now(timezone.utc).strftime(
        "%Y%m%dT%H%M%S.%fZ"
    )

    out = ROOT / "results/sprint7" / run_id
    out.mkdir(parents=True, exist_ok=False)

    before = snapshot()
    commands = []
    rows = []

    # 保存済みDBを作業用キャッシュへコピーする。
    cache = out / ".work-cache"
    shutil.copytree(CACHE, cache)

    shutil.copy2(__file__, out / "run_sprint7.py")
    shutil.copy2(
        ROOT / "AEGIS_SPRINT7_PLAN.md",
        out / "AEGIS_SPRINT7_PLAN.md",
    )

    input_hashes = {
        p.relative_to(INPUT).as_posix(): sha256(p)
        for p in sorted(INPUT.rglob("*"))
        if p.is_file()
    }

    environment = {
        "platform": platform.platform(),
        "python": platform.python_version(),
        "cpu_count": os.cpu_count(),
        "trivy": version,
        "gnu_time": subprocess.check_output(
            ["/usr/bin/time", "--version"], text=True
        ),
        "before": background(),
    }

    save_json(out / "environment.json", environment)

    conditions = {
        "run_id": run_id,
        "warmup": 1,
        "repeat": REPEAT,
        "parallel": {"generate": PARALLEL, "scan": "Trivy default"},
        "input_hashes": input_hashes,
        "protected_before": before,
        "cache": "保存キャッシュの作業用コピー",
        "db_download": False,
        "db_update": False,
        "clock": "perf_counter_ns",
        "rss_unit": "KiB",
        "throughput_unit": "SBOM components/sec",
        "performance_threshold": None,
    }

    save_json(out / "conditions.json", conditions)

    common = [
        trivy,
        "--config", "",
        "--cache-dir", str(cache),
        "--timeout", "5m",
    ]

    flags = [
        "--disable-telemetry",
        "--skip-version-check",
        "--offline-scan",
        "--skip-db-update",
        "--skip-java-db-update",
    ]

    env = {
        k: v for k, v in os.environ.items()
        if not k.startswith("TRIVY_")
    }
    env["LC_ALL"] = "C"

    def measure(label, args, folder, index):
        resource = folder / f"{label}.time.txt"

        command = [
            "/usr/bin/time",
            "-f", "%e,%U,%S,%P,%M",
            "-o", str(resource),
            *common, *args,
        ]

        record = {
            "iteration": index,
            "phase": label,
            "command": command,
            "started_at": utc_now(),
        }
        commands.append(record)

        start = time.perf_counter_ns()

        try:
            with (
                (folder / f"{label}.stdout.log").open("w") as stdout,
                (folder / f"{label}.stderr.log").open("w") as stderr,
            ):
                result = subprocess.run(
                    command,
                    cwd=ROOT,
                    env=env,
                    stdout=stdout,
                    stderr=stderr,
                    timeout=360,
                )

            elapsed = (time.perf_counter_ns() - start) / 1e9
            record["exit_code"] = result.returncode

            if result.returncode:
                raise RuntimeError(
                    f"{label}: exit={result.returncode}"
                )

            wall, user, system, cpu, rss = (
                resource.read_text().strip().split(",")
            )

            return {
                "iteration": index,
                "phase": label,
                "elapsed_seconds": elapsed,
                "gnu_elapsed_seconds": float(wall),
                "user_cpu_seconds": float(user),
                "system_cpu_seconds": float(system),
                "cpu_percent": float(cpu.rstrip("%")),
                "max_rss_kib": int(rss),
            }

        except Exception as exc:
            record["error"] = str(exc)
            raise

        finally:
            record["finished_at"] = utc_now()
            save_json(out / "commands.json", commands)

    success = False

    try:
        for index in range(REPEAT + 1):
            folder = out / f"run-{index:02d}"
            folder.mkdir()

            sbom = folder / "sbom.cdx.json"
            scan = folder / "scan.json"

            save_json(folder / "background-before.json", background())

            generate = measure(
                "generate",
                [
                    "fs", *flags, "--parallel", str(PARALLEL),
                    "--format", "cyclonedx",
                    "--output", str(sbom),
                    "samples/python",
                ],
                folder, index,
            )

            sbom_data = read_json(sbom)
            inspect(sbom_data)

            scanning = measure(
                "scan",
                [
                    "sbom", *flags,
                    "--scanners", "vuln",
                    "--ignorefile", "",
                    "--exit-code", "0",
                    "--format", "json",
                    "--output", str(scan),
                    str(sbom),
                ],
                folder, index,
            )

            checked = inspect(sbom_data, read_json(scan))
            save_json(folder / "validation.json", checked)

            count = checked["component_count"]

            for row in (generate, scanning):
                row["component_count"] = count
                row["components_per_second"] = (
                    count / row["elapsed_seconds"]
                )
                row["warmup"] = index == 0
                rows.append(row)

            save_json(folder / "background-after.json", background())

            print(
                f"{'Warmup' if index == 0 else index}: "
                f"generate={generate['elapsed_seconds']:.3f}s, "
                f"scan={scanning['elapsed_seconds']:.3f}s",
                flush=True,
            )

        success = True

    finally:
        environment["after"] = background()
        save_json(out / "environment.json", environment)

        after = snapshot()
        conditions["protected_after"] = after
        conditions["protected_unchanged"] = before == after

        conditions["working_db_unchanged"] = all(
            sha256(cache / name) == sha256(CACHE / name)
            for name in ("db/trivy.db", "db/metadata.json")
        )

        conditions["input_unchanged"] = input_hashes == {
            p.relative_to(INPUT).as_posix(): sha256(p)
            for p in sorted(INPUT.rglob("*"))
            if p.is_file()
        }

        save_json(out / "conditions.json", conditions)

        if rows:
            with (out / "measurements.csv").open(
                "w", newline="", encoding="utf-8"
            ) as f:
                writer = csv.DictWriter(f, fieldnames=list(rows[0]))
                writer.writeheader()
                writer.writerows(rows)

        summary = {
            "run_id": run_id,
            "completed": success,
            "formal_judgement": "所有者レビュー待ち",
            "protected_unchanged": before == after,
            "working_db_unchanged": conditions["working_db_unchanged"],
            "input_unchanged": conditions["input_unchanged"],
            "statistics": {},
        }

        for phase in ("generate", "scan"):
            selected = [
                r for r in rows
                if r["phase"] == phase and not r["warmup"]
            ]

            if len(selected) >= 2:
                summary["statistics"][phase] = {
                    "samples": len(selected),
                    **{
                        key: summarize([r[key] for r in selected])
                        for key in (
                            "elapsed_seconds",
                            "gnu_elapsed_seconds",
                            "user_cpu_seconds",
                            "system_cpu_seconds",
                            "cpu_percent",
                            "max_rss_kib",
                            "components_per_second",
                        )
                    },
                }

        save_json(out / "summary.json", summary)

        (out / "RESULT.md").write_text(
            "# Sprint 7 測定結果\n\n"
            f"- 実行ID: {run_id}\n"
            f"- 測定完了: {success}\n"
            f"- 保護対象不変: {before == after}\n"
            "- 正式判定: 所有者レビュー待ち\n"
            "- 性能受入閾値: 未設定\n"
            "- DB取得・更新性能: 対象外\n"
            "- 詳細: measurements.csv、summary.json\n",
            encoding="utf-8",
        )

        # 作業用DBは公開証跡に含めない。
        shutil.rmtree(cache)

        files = sorted(
            p for p in out.rglob("*")
            if p.is_file() and p.name != "sha256sums.txt"
        )

        (out / "sha256sums.txt").write_text(
            "".join(
                f"{sha256(p)}  {p.relative_to(out).as_posix()}\n"
                for p in files
            ),
            encoding="utf-8",
        )

        print(f"Evidence: {out}")

        assert before == after, "Protected files changed"
        assert conditions["working_db_unchanged"]
        assert conditions["input_unchanged"]

    assert success
    assert len(rows) == 12

    print("Measurement completed")
    print("Formal judgement: owner review required")


if __name__ == "__main__":
    main()
