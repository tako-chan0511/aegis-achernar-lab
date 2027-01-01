#!/usr/bin/env python3
"""AEGIS Sprint 8: evidence-driven verification runner."""

import argparse
import copy
import hashlib
import json
import os
import shutil
import subprocess
import tempfile
import traceback
from collections import Counter
from datetime import datetime, timezone
from decimal import Decimal
from pathlib import Path

from sprint8_policy import (
    epss_level,
    select_cvss,
    judgement,
    inspect_vex,
)

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / ".cache/sprint8-preparation"
SAMPLES = ROOT / "samples/sprint8"
CANONICAL = ROOT / "management/poc/achernar.json"

FIXTURE_FREEZE = BASE / "fixture-preparation/freeze.json"
REGISTRATION = BASE / "registration/freeze.json"
RUNNER_FREEZE = BASE / "runner-freeze.json"

DATA = BASE / "20270101T040524692028Z"
EXTRA = BASE / "additional-20270101T043159560942Z"
OFFICIAL = BASE / "official-specifications"

S5 = (
    ROOT / "results/sprint5/"
    "S5-20261231T004022077265Z"
)

S1_SCAN = (
    ROOT / "results/sprint1/"
    "20261226T080728.845966Z/scan.json"
)

BASELINE_SBOM = S5 / "1.26.17/sbom.cdx.json"
BASELINE_SCAN = S5 / "1.26.17/vulnerabilities.json"

CASES = {
    "S8-01": "TP-A-03-03-001",
    "S8-02": "TP-A-03-03-002",
    "S8-03": "TP-A-03-03-003",
    "S8-04": "TP-A-10-01-001",
    "S8-05": "TP-A-10-01-003",
    "S8-06": "TP-A-10-01-004",
    "S8-07": "TP-A-03-04-001",
    "S8-08": "TP-A-03-04-002",
}


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def read(path):
    return json.loads(
        path.read_text(encoding="utf-8")
    )


def write(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)

    path.write_text(
        json.dumps(
            value,
            ensure_ascii=False,
            indent=2,
            sort_keys=True,
        ) + "\n",
        encoding="utf-8",
    )


def sha(path):
    with path.open("rb") as f:
        return hashlib.file_digest(
            f, "sha256"
        ).hexdigest()


def object_sha(value):
    return hashlib.sha256(
        json.dumps(
            value,
            ensure_ascii=False,
            sort_keys=True,
        ).encode()
    ).hexdigest()


def now():
    return datetime.now(timezone.utc).isoformat()


def ordered(values):
    return sorted(
        values,
        key=lambda x: json.dumps(
            x, sort_keys=True, ensure_ascii=False
        ),
    )


def preparation(data):
    return next(
        p for p in data["sprint_preparations"]
        if p["sprint"] == "Sprint 8"
    )


def management_fingerprint(data):
    d = copy.deepcopy(data)
    p = preparation(d)

    for key in (
        "status",
        "execution_authorized",
        "approval_basis",
        "execution_approval",
    ):
        p.pop(key, None)

    for key in ("approval", "decision"):
        p["environment"].pop(key, None)

    return object_sha(d)


def check_hashes(items):
    for path, expected_hash in items.items():
        path = Path(path)

        require(
            path.is_file(),
            f"Missing: {path}",
        )

        require(
            sha(path) == expected_hash,
            f"Hash mismatch: {path}",
        )


def preflight():
    freeze = read(FIXTURE_FREEZE)
    reg = read(REGISTRATION)
    data = read(CANONICAL)
    prep = preparation(data)

    require(
        prep["expectations_adopted"] is True,
        "Expectations not approved",
    )

    require(
        set(prep["case_ids"]) == set(CASES.values()),
        "Unexpected Sprint 8 scope",
    )

    cases = {c["id"]: c for c in data["cases"]}

    require(
        str(cases["TP-A-10-01-001"]["revision"]) == "2",
        "VEX Revision 2 required",
    )

    protected = {}

    for name in (
        "schema_hashes", "legacy_evidence", "files"
    ):
        for path, digest in freeze[name].items():
            protected[str(ROOT / path)] = digest

    db = ROOT / freeze["db_directory"]

    for name, digest in freeze["db_hashes"].items():
        protected[str(db / name)] = digest

    protected[str(REGISTRATION)] = (
        freeze["registration_freeze_sha256"]
    )

    protected[str(ROOT / "AEGIS_SPRINT8_PLAN.md")] = (
        freeze["plan_sha256"]
    )

    protected[str(DATA / "epss.json")] = (
        reg["epss_sha256"]
    )

    protected[str(DATA / "kev.json")] = (
        reg["kev_sha256"]
    )

    protected[str(EXTRA / "epss-log4shell.json")] = (
        reg["extra_epss_sha256"]
    )

    for name, source in reg["official_sources"].items():
        protected[str(OFFICIAL / name)] = source["sha256"]

    check_hashes(protected)

    require(
        set(freeze["db_hashes"]) == {
            "trivy.db", "metadata.json"
        },
        "Unexpected DB files",
    )

    expected = read(SAMPLES / "expected.json")
    policy = read(SAMPLES / "vex-policy.json")

    require(
        expected["evaluation_at"]
        == policy["evaluation_at"]
        == freeze["evaluation_at"],
        "Evaluation timestamp mismatch",
    )

    require(
        len(expected["cve_oracle"]) == 25,
        "Expected 25 CVEs",
    )

    require(
        {r[0] for r in expected["vex_conditions"]}
        == {f"V{i:02d}" for i in range(1, 11)},
        "Expected V01-V10",
    )

    require(
        {r[0] for r in expected["judgement_conditions"]}
        == {f"J{i:02d}" for i in range(1, 15)},
        "Expected J01-J14",
    )

    require(
        len({
            r["cve"] for r in expected["cve_oracle"]
        }) == 25,
        "Duplicate CVE oracle",
    )

    for i in range(2, 11):
        path = SAMPLES / f"vex/V{i:02d}.vex.json"

        try:
            read(path)
        except json.JSONDecodeError:
            require(i == 10, f"Invalid JSON: {path}")
        else:
            require(i != 10, "V10 must be invalid")

    trivy_path = shutil.which("trivy")
    require(trivy_path, "Trivy not found")
    trivy = Path(trivy_path).resolve()

    env = {
        k: v for k, v in os.environ.items()
        if not k.upper().startswith("TRIVY_")
    }

    version = subprocess.check_output(
        [str(trivy), "--version"],
        text=True,
        env=env,
        timeout=30,
    )

    require(
        version.splitlines()[0].strip()
        == "Version: 0.77.0",
        "Unexpected Trivy version",
    )

    help_text = subprocess.check_output(
        [str(trivy), "sbom", "--help"],
        text=True,
        env=env,
        timeout=30,
    )

    for flag in (
        "--offline-scan",
        "--skip-db-update",
        "--skip-java-db-update",
        "--skip-vex-repo-update",
        "--skip-version-check",
        "--disable-telemetry",
        "--show-suppressed",
        "--list-all-pkgs",
        "--vex",
        "--ignorefile",
        "--scanners",
        "--exit-code",
        "--output",
        "--format",
    ):
        require(
            flag in help_text,
            f"Unsupported option: {flag}",
        )

    protected[str(FIXTURE_FREEZE)] = sha(FIXTURE_FREEZE)
    protected[str(S1_SCAN)] = sha(S1_SCAN)
    protected[str(trivy)] = sha(trivy)

    for p in (
        ROOT / "scripts/run_sprint8.py",
        ROOT / "scripts/sprint8_policy.py",
    ):
        protected[str(p)] = sha(p)

    record = {
        "protected": protected,
        "management_fingerprint": (
            management_fingerprint(data)
        ),
        "trivy_version": version.strip(),
        "evaluation_at": expected["evaluation_at"],
    }

    return record, prep, expected, policy, db, trivy, env


def findings(report):
    require(
        isinstance(report.get("Results"), list)
        and report["Results"],
        "Empty or invalid scan results",
    )

    return [
        v
        for r in report["Results"]
        for v in (r.get("Vulnerabilities") or [])
    ]


def purl(v):
    return (v.get("PkgIdentifier") or {}).get("PURL")


def identity(v):
    return (
        v.get("VulnerabilityID"),
        purl(v),
        v.get("InstalledVersion"),
    )


def identities(values):
    return Counter(identity(v) for v in values)


def describe(v):
    return {
        "cve": v.get("VulnerabilityID"),
        "package": v.get("PkgName"),
        "purl": purl(v),
        "installed_version": v.get("InstalledVersion"),
        "fixed_version": v.get("FixedVersion"),
        "severity": v.get("Severity"),
        "severity_source": v.get("SeveritySource"),
        "cvss": v.get("CVSS"),
    }


def modified_findings(report):
    return [
        m
        for r in report["Results"]
        for m in (
            r.get("ExperimentalModifiedFindings") or []
        )
    ]


def normalize(report):
    mods = []

    for m in modified_findings(report):
        v = m.get("Finding")

        require(
            isinstance(v, dict),
            "Unknown modified finding structure",
        )

        mods.append({
            "finding": describe(v),
            "status": m.get("Status"),
            "statement": m.get("Statement"),
            "source": m.get("Source"),
        })

    return {
        "active": ordered([
            describe(v) for v in findings(report)
        ]),
        "modified": ordered(mods),
    }


def external_data(expected):
    epss = {}

    for path in (
        DATA / "epss.json",
        EXTRA / "epss-log4shell.json",
    ):
        for r in read(path)["data"]:
            cve = r["cve"]

            require(
                cve not in epss,
                f"Duplicate EPSS row: {cve}",
            )

            epss[cve] = r

    kev = read(DATA / "kev.json")

    require(
        kev["count"] == len(kev["vulnerabilities"]),
        "KEV catalog count mismatch",
    )

    listed = {
        v["cveID"]: v for v in kev["vulnerabilities"]
    }

    require(
        len(listed) == kev["count"],
        "Duplicate KEV ID",
    )

    rows = []

    for o in expected["cve_oracle"]:
        cve = o["cve"]
        e = epss.get(cve)
        k = listed.get(cve)

        score = e["epss"] if e else None
        percentile = e["percentile"] if e else None
        date = e["date"] if e else None

        match = (
            e is not None
            and Decimal(score) == Decimal(o["epss"])
            and Decimal(percentile)
                == Decimal(o["percentile"])
            and date == o["date"]
            and date == expected["epss_date"]
        )

        rows.append({
            "cve": cve,
            "epss": score,
            "percentile": percentile,
            "date": date,
            "epss_level": epss_level(
                percentile,
                expected["epss_percentile_thresholds"],
            ),
            "kev_listed": k is not None,
            "kev_date_added": (
                k.get("dateAdded") if k else None
            ),
            "epss_match": match,
            "kev_match": (
                (k is not None) == o["kev_listed"]
            ),
        })

    ids = {r["cve"] for r in rows}

    return {
        "rows": rows,
        "epss_pass": (
            set(epss) == ids
            and all(r["epss_match"] for r in rows)
        ),
        "kev_pass": (
            kev["catalogVersion"]
                == expected["kev_catalog_version"]
            and all(r["kev_match"] for r in rows)
            and sum(r["kev_listed"] for r in rows) == 1
        ),
        "kev_catalog_version": kev["catalogVersion"],
    }


def scan(directory, label, sbom, vex, cache,
         trivy, env, commands, out):
    report = directory / f"{label}.json"

    empty_ignore = out / "empty.trivyignore"

    command = [
        str(trivy),
        "--config", "",
        "--cache-dir", str(cache),
        "--timeout", "5m",
        "sbom",
        "--disable-telemetry",
        "--skip-version-check",
        "--offline-scan",
        "--skip-db-update",
        "--skip-java-db-update",
        "--skip-vex-repo-update",
        "--scanners", "vuln",
        "--ignorefile", str(empty_ignore),
        "--exit-code", "0",
        "--format", "json",
        "--list-all-pkgs",
        "--show-suppressed",
        "--output", str(report),
    ]

    if vex is not None:
        command += ["--vex", str(vex)]

    command.append(str(sbom))

    rec = {
        "label": label,
        "directory": str(directory.relative_to(out)),
        "argv": command,
        "started_at": now(),
    }

    commands.append(rec)

    try:
        result = subprocess.run(
            command,
            cwd=directory,
            env=env,
            capture_output=True,
            timeout=360,
        )

        rec["exit_code"] = result.returncode

        (directory / f"{label}.stdout.log").write_bytes(
            result.stdout
        )

        (directory / f"{label}.stderr.log").write_bytes(
            result.stderr
        )

        require(
            result.returncode == 0,
            f"{label}: exit={result.returncode}",
        )

        data = read(report)
        findings(data)
        return data

    except subprocess.TimeoutExpired as exc:
        rec["error"] = "timeout"

        (directory / f"{label}.stdout.log").write_bytes(
            exc.stdout or b""
        )

        (directory / f"{label}.stderr.log").write_bytes(
            exc.stderr or b""
        )

        raise

    except Exception as exc:
        rec["error"] = str(exc)
        raise

    finally:
        rec["finished_at"] = now()
        write(out / "commands.json", commands)


def run_pass(directory, cache, trivy, env,
             expected, policy, commands, out):
    directory.mkdir()

    external = external_data(expected)

    def execute(label, sbom, vex=None):
        return scan(
            directory, label, sbom, vex, cache,
            trivy, env, commands, out,
        )

    baseline = execute("V01", BASELINE_SBOM)

    base_values = findings(baseline)
    base_ids = identities(base_values)

    archive_ids = identities(
        findings(read(BASELINE_SCAN))
    )

    target = (
        expected["vex_target_cve"],
        expected["vex_target_purl"],
    )

    hits = [
        identity(v) for v in base_values
        if identity(v)[:2] == target
    ]

    baseline_pass = (
        len(hits) == 1
        and base_ids == archive_ids
        and not modified_findings(baseline)
    )

    vex_results = {
        "V01": {
            "pass": baseline_pass,
            "report": normalize(baseline),
        }
    }

    for i in range(2, 11):
        label = f"V{i:02d}"
        path = SAMPLES / f"vex/{label}.vex.json"

        gate = inspect_vex(
            path,
            policy["scenarios"].get(label, {}),
            policy["evaluation_at"],
        )

        row = {
            "gate_accepted": gate["accepted"],
            "gate_reason": gate["reason"],
            "expected": expected["vex_conditions"][i-1][2],
        }

        if label in {"V09", "V10"}:
            reason = {
                "V09": "expired",
                "V10": "invalid_json",
            }[label]

            row["scan_executed"] = False

            row["pass"] = (
                baseline_pass
                and not gate["accepted"]
                and gate["reason"] == reason
            )

        else:
            if label != "V05":
                require(
                    gate["accepted"],
                    f"{label}: unexpected gate rejection",
                )

            report = execute(label, BASELINE_SBOM, path)

            active = identities(findings(report))
            mods = modified_findings(report)

            row["scan_executed"] = True
            row["report"] = normalize(report)

            if label == "V02":
                remaining = base_ids.copy()

                if hits:
                    remaining.subtract(hits)
                    remaining = +remaining

                suppression = [
                    m for m in mods
                    if isinstance(m.get("Finding"), dict)
                    and identity(m["Finding"])[:2]
                        == target
                ]

                row["pass"] = (
                    baseline_pass
                    and active == remaining
                    and len(mods) == 1
                    and len(suppression) == 1
                    and bool(suppression[0].get("Status"))
                    and bool(suppression[0].get("Statement"))
                    and bool(suppression[0].get("Source"))
                )

            elif label == "V05":
                row["diagnostic_only"] = True

                row["raw_target_visible"] = any(
                    k[:2] == target for k in active
                )

                row["pass"] = (
                    baseline_pass
                    and not gate["accepted"]
                    and gate["reason"] == "unverified_fix"
                )

            else:
                row["pass"] = (
                    baseline_pass
                    and active == base_ids
                )

        vex_results[label] = row

        write(
            directory / "vex-comparison.json",
            vex_results,
        )

    log4j = execute(
        "log4j", SAMPLES / "log4j.cdx.json"
    )

    log4j_values = findings(log4j)

    positive = (
        expected["kev_positive_cve"],
        expected["kev_positive_purl"],
    )

    log4j_pass = any(
        identity(v)[:2] == positive
        for v in log4j_values
    )

    actual_rows = []

    index = {
        r["cve"]: r for r in external["rows"]
    }

    sources = (
        ("Sprint 1 archived", findings(read(S1_SCAN))),
        ("Sprint 8 baseline", base_values),
        ("Sprint 8 Log4j", log4j_values),
    )

    for source, values in sources:
        for v in values:
            cve = v.get("VulnerabilityID")

            if cve not in index:
                continue

            ext = index[cve]
            cvss = select_cvss(v, expected["cvss"])

            actual_rows.append({
                "evidence_source": source,
                "finding": describe(v),
                "cvss_v31": cvss,
                "epss": ext["epss"],
                "percentile": ext["percentile"],
                "epss_date": ext["date"],
                "kev_listed": ext["kev_listed"],
                "impact": "unassessed",
                "decision": judgement(
                    ext["kev_listed"],
                    cvss["severity"],
                    ext["epss_level"],
                    "unassessed",
                ),
            })

    actual_rows = ordered(actual_rows)

    coverage = {
        r["finding"]["cve"] for r in actual_rows
    }

    judgments = []

    for jid, kev, severity, epss, impact, answer in (
        expected["judgement_conditions"]
    ):
        observed = judgement(
            kev, severity, epss, impact
        )

        judgments.append({
            "id": jid,
            "kev": kev,
            "severity": severity,
            "epss": epss,
            "impact": impact,
            "expected": answer,
            "actual": observed,
            "pass": observed == answer,
        })

    def vpass(*labels):
        return all(
            vex_results[x]["pass"] for x in labels
        )

    result = {
        "external_data": external,
        "log4j": normalize(log4j),
        "vex": vex_results,
        "integrated_rows": actual_rows,
        "judgements": judgments,
        "cvss_available": sum(
            r["cvss_v31"]["score"] is not None
            for r in actual_rows
        ),
        "cve_coverage": sorted(coverage),
        "topics": {
            "S8-01": external["epss_pass"],
            "S8-02": external["kev_pass"],
            "S8-03": log4j_pass,
            "S8-04": vpass("V01", "V02"),
            "S8-05": vpass(
                "V02", "V03", "V04", "V05"
            ),
            "S8-06": vpass(
                "V06", "V07", "V08", "V09", "V10"
            ),
            "S8-07": (
                coverage == set(index)
                and baseline_pass
                and log4j_pass
                and external["epss_pass"]
                and external["kev_pass"]
                and any(
                    r["cvss_v31"]["score"] is not None
                    for r in actual_rows
                )
                and all(r["pass"] for r in judgments)
            ),
        },
    }

    write(directory / "normalized.json", result)

    return result


def run(preflight_result):
    record, prep, expected, policy, db, trivy, env = (
        preflight_result
    )

    require(
        prep["execution_authorized"] is True,
        "Formal execution is NOT authorized",
    )

    require(
        RUNNER_FREEZE.is_file(),
        "Run --check first",
    )

    require(
        read(RUNNER_FREEZE) == record,
        "Runner freeze mismatch",
    )

    approval = prep.get("execution_approval") or {}

    require(
        approval.get("runner_freeze_sha256")
            == sha(RUNNER_FREEZE),
        "Execution approval does not match runner",
    )

    require(
        bool(approval.get("owner")),
        "Missing execution approval owner",
    )

    run_id = datetime.now(timezone.utc).strftime(
        "S8-%Y%m%dT%H%M%S%fZ"
    )

    out = ROOT / "results/sprint8" / run_id
    out.mkdir(parents=True, exist_ok=False)

    before = dict(record["protected"])
    before[str(CANONICAL)] = sha(CANONICAL)

    commands = []
    passes = []

    summary = {
        "run_id": run_id,
        "started_at": now(),
        "completed": False,
        "formal_judgement": "所有者レビュー待ち",
        "protected_unchanged": False,
        "topics": {},
    }

    try:
        write(out / "freeze.json", record)

        write(out / "execution-approval.json", approval)

        (out / "empty.trivyignore").write_text("")

        for name in ("run_sprint8.py", "sprint8_policy.py"):
            shutil.copy2(ROOT / "scripts" / name, out / name)

        shutil.copy2(
            ROOT / "AEGIS_SPRINT8_PLAN.md",
            out / "AEGIS_SPRINT8_PLAN.md",
        )

        shutil.copytree(SAMPLES, out / "inputs")

        for number in (1, 2):
            check_hashes(before)

            print(f"=== Pass {number} ===", flush=True)

            with tempfile.TemporaryDirectory(
                prefix="aegis-sprint8-cache-"
            ) as temp:
                cache = Path(temp)

                shutil.copytree(db, cache / "db")

                copied_hashes = {
                    str(cache / "db" / p.name): sha(p)
                    for p in (db / "trivy.db",
                              db / "metadata.json")
                }

                check_hashes(copied_hashes)

                result = run_pass(
                    out / f"pass-{number}",
                    cache, trivy, env,
                    expected, policy, commands, out,
                )

                check_hashes(copied_hashes)

            passes.append(result)

            for topic, passed in result["topics"].items():
                print(
                    topic, "PASS" if passed else "FAIL",
                    flush=True,
                )

        same = passes[0] == passes[1]

        topics = {
            topic: all(
                p["topics"][topic] for p in passes
            )
            for topic in passes[0]["topics"]
        }

        topics["S8-08"] = same

        summary.update({
            "completed": True,
            "repeated_normalized_equal": same,
            "topics": topics,
            "case_results": {
                CASES[k]: v for k, v in topics.items()
            },
        })

    except Exception:
        summary["error"] = traceback.format_exc()
        (out / "error.log").write_text(
            summary["error"], encoding="utf-8"
        )

    finally:
        try:
            check_hashes(before)
            summary["protected_unchanged"] = True
        except Exception as exc:
            summary["integrity_error"] = str(exc)

        summary["completed"] = (
            summary["completed"]
            and summary["protected_unchanged"]
        )

        summary["all_passed"] = (
            summary["completed"]
            and len(summary["topics"]) == 8
            and all(summary["topics"].values())
        )

        summary["finished_at"] = now()

        write(out / "summary.json", summary)
        write(out / "commands.json", commands)

        files = sorted(
            p for p in out.rglob("*")
            if p.is_file()
            and p.name != "sha256sums.txt"
        )

        (out / "sha256sums.txt").write_text(
            "".join(
                f"{sha(p)}  {p.relative_to(out).as_posix()}\n"
                for p in files
            ),
            encoding="utf-8",
        )

        print(json.dumps(
            summary, ensure_ascii=False, indent=2
        ))

        print(f"Evidence: {out}")

    return 0 if summary["all_passed"] else 1


def main():
    parser = argparse.ArgumentParser(
        description=__doc__
    )

    modes = parser.add_mutually_exclusive_group(
        required=True
    )

    modes.add_argument("--check", action="store_true")
    modes.add_argument("--run", action="store_true")

    args = parser.parse_args()

    if args.run:
        require(
            preparation(read(CANONICAL))
            ["execution_authorized"] is True,
            "Formal execution is NOT authorized",
        )

    preflight_result = preflight()
    record, prep = preflight_result[:2]

    if args.check:
        require(
            prep["execution_authorized"] is False,
            "Preparation check requires unapproved execution",
        )

        require(
            sha(CANONICAL)
            == read(FIXTURE_FREEZE)
                ["approved_management_sha256"],
            "Approved management data changed",
        )

        if RUNNER_FREEZE.exists():
            require(
                read(RUNNER_FREEZE) == record,
                "Existing runner freeze differs",
            )
        else:
            write(RUNNER_FREEZE, record)

        print("Fixed inputs and official sources: PASS")
        print("Saved database and past evidence: PASS")
        print("Trivy version and CLI options: PASS")
        print("VEX fixture structure: PASS")
        print("Expected conditions: 25 / 10 / 14")
        print("Runner freeze: CREATED OR VERIFIED")
        print("Execution authorized: false")
        print("Formal verification: NOT EXECUTED")
        print("STEP 4-3: PASS")

        return 0

    return run(preflight_result)


if __name__ == "__main__":
    raise SystemExit(main())
