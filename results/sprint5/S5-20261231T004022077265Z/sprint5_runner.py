#!/usr/bin/env python3
"""Sprint 5: fixed DB, 3 synthetic inputs, no download/install. Run only after plan registration."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import tarfile
from datetime import datetime, timezone

ROOT = Path.cwd()
PLAN = ROOT / "AEGIS_SPRINT5_PLAN.md"
MGMT = ROOT / "management/poc/achernar.json"
DB = ROOT / ".cache/sprint3-db/S3-DB-PREP-20261228T235054.024280Z/download-cache/db"
HASHES = {
    "trivy.db": "36ea95714a583027decfa3a83e43a4e93aee17b8940f11acd0973f6490466431",
    "metadata.json": "54d709b1773c002d5ad803dbf38e3cf04e04c5f88a4fd76056ec474cc56a0f0d",
}
TRIVY = "${TRIVY_EXECUTABLE}"
CASES = {
    "1.26.17": [True, True],
    "1.26.18": [False, True],
    "1.26.19": [False, False],
}
IDS = ["CVE-2023-45803", "CVE-2024-37891"]
ALIASES = {"GHSA-g4mx-q9vg-27p4": IDS[0], "GHSA-34jh-p97f-mpxf": IDS[1]}
SOURCES = {IDS[0]: "https://github.com/urllib3/urllib3/security/advisories/GHSA-g4mx-q9vg-27p4",
           IDS[1]: "https://github.com/urllib3/urllib3/security/advisories/GHSA-34jh-p97f-mpxf"}
ENV = {k: v for k, v in os.environ.items() if not k.startswith("TRIVY_") and k not in ("VIRTUAL_ENV", "CONDA_PREFIX")}
FLAGS = ["--disable-telemetry", "--skip-version-check", "--offline-scan", "--skip-db-update", "--skip-java-db-update"]
FIELDS = ["VulnerabilityID", "PkgName", "PkgIdentifier", "InstalledVersion", "FixedVersion",
          "Severity", "SeveritySource", "DataSource", "CVSS", "VendorSeverity"]

def sha(p):
    h = hashlib.sha256()
    with p.open("rb") as f:
        for block in iter(lambda: f.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()

def now():
    return datetime.now(timezone.utc).isoformat()

def save(p, v):
    p.write_text(json.dumps(v, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

def db_hashes(directory):
    for name in HASHES:
        p = directory / name
        if p.is_symlink() or not p.is_file():
            raise RuntimeError(f"Not a regular DB file: {p}")
    return {name: sha(directory / name) for name in HASHES}

def check():
    if not MGMT.is_file() or not PLAN.is_file():
        raise RuntimeError("Run from project root, with plan file present")
    version = subprocess.check_output([TRIVY, "--version"], text=True, env=ENV)
    if not re.search(r"(?m)^Version:\s*0\.77\.0\s*$", version):
        raise RuntimeError(f"Unexpected Trivy version: {version}")
    for sub, required in [("fs", FLAGS + ["--pkg-types", "--scanners", "--format", "--output", "--ignorefile"]),
                          ("sbom", FLAGS + ["--scanners", "--format", "--output", "--list-all-pkgs", "--ignorefile", "--severity", "--ignore-unfixed", "--exit-code"])]:
        help_text = subprocess.check_output([TRIVY, sub, "--help"], text=True, env=ENV)
        missing = [f for f in required if f not in help_text]
        if missing:
            raise RuntimeError(f"{sub}: unsupported flags {missing}; stop for review")
    actual = db_hashes(DB)
    if actual != HASHES:
        raise RuntimeError(f"DB B mismatch: {actual}")
    print("Trivy 0.77.0 / required flags / DB B SHA-256: PASS", flush=True)
    print(json.dumps(actual, indent=2), flush=True)

def run():
    check()
    rid = datetime.now(timezone.utc).strftime("S5-%Y%m%dT%H%M%S%fZ")
    out = ROOT / "results/sprint5" / rid
    cache = ROOT / ".cache/sprint5-execution" / rid
    out.mkdir(parents=True, exist_ok=False)
    (cache / "db").mkdir(parents=True, exist_ok=False)
    original = db_hashes(DB)
    mgmt_hash = sha(MGMT)
    plan_hash = sha(PLAN)
    shutil.copy2(PLAN, out / PLAN.name)
    shutil.copy2(Path(__file__).resolve(), out / "sprint5_runner.py")
    ignore = out / "empty.trivyignore"
    ignore.write_text("", encoding="utf-8")
    oracle = {"source_checked": "2026-12-31", "sources": SOURCES,
              "source_fulltext_archived": False, "cves": IDS, "aliases": ALIASES,
              "expected": CASES, "fixed_1.26": dict(zip(IDS, ["1.26.18", "1.26.19"]))}
    save(out / "oracle.json", oracle)
    for version in CASES:
        folder = out / version / "input"
        folder.mkdir(parents=True)
        (folder / "requirements.txt").write_text(f"urllib3=={version}\n", encoding="utf-8")
    save(out / "freeze.json", {"db": original, "management": mgmt_hash, "plan": plan_hash,
        "files": {str(p.relative_to(out)): sha(p) for p in sorted(out.rglob("*")) if p.is_file()}})
    executions, observations, case_errors = [], [], []
    summary = {"status": "評価不能", "run_id": rid}
    try:
        for name in HASHES:
            shutil.copy2(DB / name, cache / "db" / name)
        if db_hashes(cache / "db") != HASHES:
            raise RuntimeError("Dedicated cache DB mismatch")
        base = [TRIVY, "--config", "", "--cache-dir", str(cache), "--timeout", "5m"]
        def invoke(version, name, argv):
            folder = out / version
            start = now()
            with (folder / f"{name}.stdout.log").open("wb") as so, (folder / f"{name}.stderr.log").open("wb") as se:
                p = subprocess.run(argv, cwd=folder, env=ENV, stdout=so, stderr=se)
            executions.append({"case": version, "step": name, "argv": argv,
                               "started": start, "finished": now(), "exit_code": p.returncode})
            save(out / "execution.json", executions)
            if p.returncode:
                raise RuntimeError(f"{name} returned {p.returncode}")
        for version, exp in CASES.items():
            folder = out / version
            cdx, result = folder / "sbom.cdx.json", folder / "vulnerabilities.json"
            purl = f"pkg:pypi/urllib3@{version}"
            try:
                invoke(version, "generate", base + ["fs"] + FLAGS +
                       ["--pkg-types", "library", "--scanners", "license", "--ignorefile", str(ignore),
                        "--format", "cyclonedx", "--output", str(cdx), str(folder / "input")])
                doc = json.loads(cdx.read_text())
                if doc.get("bomFormat") != "CycloneDX" or not any(
                    c.get("name") == "urllib3" and c.get("version") == version and c.get("purl") == purl
                    for c in doc.get("components", [])):
                    raise RuntimeError("Target purl/version not confirmed in SBOM")
                cdx_hash = sha(cdx)
                invoke(version, "scan", base + ["sbom"] + FLAGS +
                       ["--scanners", "vuln", "--list-all-pkgs", "--ignorefile", str(ignore),
                        "--severity", "UNKNOWN,LOW,MEDIUM,HIGH,CRITICAL", "--ignore-unfixed=false",
                        "--exit-code", "0", "--format", "json", "--output", str(result), str(cdx)])
                if sha(cdx) != cdx_hash:
                    raise RuntimeError("SBOM changed between generation and scan")
                data = json.loads(result.read_text())
                groups = data.get("Results") or []
                if not any(x.get("Name") == "urllib3" and x.get("Version") == version
                           for g in groups if g.get("Type") == "pip"
                           for x in (g.get("Packages") or [])):
                    raise RuntimeError("Target package not confirmed in pip scan package inventory")
                raw = [v for g in groups for v in (g.get("Vulnerabilities") or [])]
                chosen = {c: [] for c in IDS}
                for g in groups:
                    for v in g.get("Vulnerabilities") or []:
                        vid = ALIASES.get(v.get("VulnerabilityID"), v.get("VulnerabilityID"))
                        if vid not in chosen or v.get("PkgName") != "urllib3":
                            continue
                        if g.get("Type") != "pip" or v.get("InstalledVersion") != version:
                            raise RuntimeError(f"Unexpected target matching attributes for {vid}")
                        ident = v.get("PkgIdentifier") or {}
                        if ident.get("PURL") and ident["PURL"] != purl:
                            raise RuntimeError("Unexpected target vulnerability purl")
                        chosen[vid].append({k: v.get(k) for k in FIELDS})
                for vid, expected in zip(IDS, exp):
                    observed = bool(chosen[vid])
                    cell = ("TP" if expected else "FP") if observed else ("FN" if expected else "TN")
                    observations.append({"version": version, "cve": vid, "expected": expected,
                        "observed": observed, "classification": cell, "records": chosen[vid]})
                print(f"{version}: {[bool(chosen[c]) for c in IDS]} / all findings {len(raw)}", flush=True)
            except Exception as exc:
                case_errors.append({"version": version, "error": str(exc)})
                print(f"{version}: 評価不能 ({exc})", flush=True)
        counts = {k: sum(o["classification"] == k for o in observations) for k in ("TP","TN","FP","FN")}
        passed = not case_errors and len(observations) == 6 and counts == {"TP":3,"TN":3,"FP":0,"FN":0}
        summary.update({"status": "一致" if passed else ("評価不能" if case_errors else "差異あり"),
                        "counts": counts, "observations": observations, "case_errors": case_errors,
                        "scope": "対象2 CVEの版別照合のみ。互換性・対応優先度判断は未評価。正式判定は所有者レビュー後。"})
    except Exception as exc:
        summary["error"] = str(exc)
    finally:
        protections = {}
        for name, operation in [("original_DB", lambda: db_hashes(DB) == original),
             ("dedicated_DB", lambda: db_hashes(cache / "db") == HASHES),
             ("management", lambda: sha(MGMT) == mgmt_hash),
             ("plan", lambda: sha(PLAN) == plan_hash)]:
            try:
                protections[name] = operation()
            except Exception:
                protections[name] = False
        summary["protection"] = protections
        frozen = json.loads((out / "freeze.json").read_text())["files"]
        summary["fixed_files_unchanged"] = all((out / name).is_file() and sha(out / name) == digest
                                               for name, digest in frozen.items())
        if not all(protections.values()) or not summary["fixed_files_unchanged"]:
            summary["status"] = "評価不能"
        save(out / "execution.json", executions)
        save(out / "comparison.json", summary)
        save(out / "checksums.json", {str(p.relative_to(out)): sha(p) for p in sorted(out.rglob("*"))
                                      if p.is_file() and p.name != "checksums.json"})
        archive = Path("${TMP_ROOT}") / f"{rid}.tar.gz"
        if archive.exists():
            raise RuntimeError(f"Archive already exists: {archive}")
        with tarfile.open(archive, "w:gz") as tf:
            tf.add(out, arcname=out.name)
        print(json.dumps({"status": summary["status"], "counts": summary.get("counts"),
            "protection": protections, "fixed_files_unchanged": summary["fixed_files_unchanged"],
            "evidence": str(out), "archive": str(archive), "archive_sha256": sha(archive),
            "errors": summary.get("case_errors", []), "error": summary.get("error")}, ensure_ascii=False, indent=2))
    return 0 if summary["status"] == "一致" else 1

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--check", action="store_true")
    mode.add_argument("--run", action="store_true")
    args = parser.parse_args()
    if args.check:
        check()
    else:
        raise SystemExit(run())
