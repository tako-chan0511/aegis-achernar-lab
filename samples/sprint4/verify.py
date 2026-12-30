#!/usr/bin/env python3
"""自作入力と独立正解の静的検査。標準ライブラリ・読取り専用。"""
import argparse
from email.parser import Parser
import hashlib
import json
from pathlib import Path
import tomllib

BASE = Path(__file__).resolve().parent
CASES = ("poetry", "npm-prod", "npm-dev", "requirements-direct",
         "requirements-metadata", "cycle", "conditional")
VERSIONS = dict(zip("ABCDEF", ("1.0.0", "2.0.0", "3.0.0", "1.2.0", "1.1.0", "1.0.0")))
EXPRESSIONS = dict(zip("ABCDEF", ("MIT", "Apache-2.0", "BSD-3-Clause", "MIT OR Apache-2.0", None, "MIT")))
EDGES = {(a, b) for a, b in (("A", "C"), ("B", "C"), ("B", "E"), ("C", "D"))}


def require(ok, message):
    if not ok:
        raise ValueError(message)


def name(symbol):
    return "aegis-" + symbol.lower()


def edge_names(edges):
    return {(name(a), name(b)) for a, b in edges}


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def load(path):
    return json.loads(path.read_text(encoding="utf-8"))


def files(folder):
    paths = list(folder.rglob("*"))
    require(not any(p.is_symlink() for p in paths), f"symlink forbidden: {folder}")
    return {p.relative_to(folder).as_posix(): digest(p) for p in sorted(paths) if p.is_file()}


def check_libraries(libraries, symbols, ecosystem, with_license):
    require(set(libraries) == {name(k) for k in symbols}, "library set mismatch")
    for k in symbols:
        item = libraries[name(k)]
        require(item["symbol"] == k and item["version"] == VERSIONS[k], f"identity: {k}")
        require(item["purl"] == f"pkg:{ecosystem}/{name(k)}@{VERSIONS[k]}", f"purl: {k}")
        if with_license:
            require(item["license"] == {
                "kind": "missing" if k == "E" else ("compound" if k == "D" else "single"),
                "expression": EXPRESSIONS[k]}, f"oracle license: {k}")
        else:
            require("license" not in item, "detection identity must not imply license extraction")


def check(content_only=False):
    oracle = load(BASE / "oracle.json")
    check_libraries(oracle["model"]["libraries"], "ABCDE", "pypi", True)
    require(set(map(tuple, oracle["model"]["edges"])) == edge_names(EDGES), "base oracle edges")
    require(oracle["model"]["direct"] == [name(k) for k in "AB"], "base direct")
    summaries = []
    for case in CASES:
        folder = BASE / case
        expected = load(folder / "expected.json")
        require(expected["fixture_id"] == case, "case identity")
        require(expected["issue_id"] == "ISS-11" and expected["target_test_ids"] == [
            "TP-A-02-02-002", "TP-A-06-03-001"], "scope")
        require(expected["level"] == ("探索" if case in ("cycle", "conditional") else "必須"), "case level")
        actual_files = files(folder)
        del actual_files["expected.json"]
        require(actual_files == expected["input"]["files_sha256"], f"{case}: input hashes/inventory")
        require(expected["execution"] == {"status": "未実行", "test_verdict": "未検証",
                "run_id": None, "observed_at": None, "exit_code": None, "actual_result": None}, "execution claim")
        is_npm = case.startswith("npm-")
        is_req = case.startswith("requirements-")
        ecosystem = "npm" if is_npm else "pypi"
        domain = "ABCDEF" if case == "npm-dev" else "ABCDE"
        detected = "AB" if case == "requirements-direct" else domain
        graph = EDGES | ({("D", "A")} if case == "cycle" else set())
        detection_graph = set() if is_req else graph
        for section, keys, graph_value in (("domain_oracle", domain, graph),
                                          ("expected_detection", detected, detection_graph)):
            value = expected[section]
            check_libraries(value["libraries"], keys, ecosystem, section == "domain_oracle")
            require(len(value["edges"]) == len(graph_value) and set(map(tuple, value["edges"])) == edge_names(graph_value),
                    f"{case}: {section} edges")
            require(value["counts"] == {"libraries": len(keys), "library_edges": len(graph_value)}, "counts")
        direct = [name(k) for k in ("ABF" if case == "npm-dev" else "AB")]
        require(expected["domain_oracle"]["direct"] == direct, "domain direct")
        require(expected["expected_detection"]["direct"] == (None if is_req else direct), "detected direct")
        require(expected["runtime_profile"]["include_dev_deps"] == (case == "npm-dev"), "dev profile")
        require(expected["runtime_profile"]["virtual_env"] == (
            "metadata" if case == "requirements-metadata" else ("metadata-empty" if is_req else None)), "metadata profile")
        for k in domain:
            item = expected["expected_detection"]["licenses"][name(k)]
            available = ("input_absent" if case == "requirements-direct" else
                         ("officially_unsupported" if not is_npm and not is_req else
                          ("missing" if k == "E" else "available")))
            require(item["oracle_expression"] == EXPRESSIONS[k], "license oracle expression")
            require(item["oracle_kind"] == ("missing" if k == "E" else ("compound" if k == "D" else "single")), "license kind")
            require(item["availability"] == available, "license availability")
            require(item["expected_expression"] == (EXPRESSIONS[k] if available == "available" else None), "license expectation")
            require(item["component_in_detection_scope"] == (k in detected), "license scope")
        if is_npm:
            manifest = load(folder / "input/package.json")
            lock = load(folder / "input/package-lock.json")
            require(lock["lockfileVersion"] == 3, "lock version")
            packages = lock["packages"]
            require(set(packages) == {""} | {"node_modules/" + name(k) for k in "ABCDEF"}, "npm input nodes")
            require(manifest["dependencies"] == {name(k): VERSIONS[k] for k in "AB"}, "npm direct")
            require(manifest["devDependencies"] == {name("F"): VERSIONS["F"]}, "npm dev")
            require(packages[""] == {k: manifest[k] for k in ("name", "version", "dependencies", "devDependencies")}, "npm root consistency")
            actual_graph = set()
            for k in "ABCDEF":
                package = packages["node_modules/" + name(k)]
                require(package["version"] == VERSIONS[k] and package.get("license") == EXPRESSIONS[k], "npm metadata")
                require(("license" in package) == (k != "E"), "npm missing E")
                require(package.get("dev", False) == (k == "F"), "npm dev flag")
                for child, version in package.get("dependencies", {}).items():
                    child_symbol = child.removeprefix("aegis-").upper()
                    require(version == VERSIONS[child_symbol], "npm dependency version")
                    actual_graph.add((k, child_symbol))
            require(actual_graph == EDGES, "npm input edges")
            require(not (folder / "input/node_modules").exists(), "installed dependencies forbidden")
        elif is_req:
            lines = (folder / "input/requirements.txt").read_text().splitlines()
            pins = dict(line.split("==") for line in lines if line and not line.startswith("#"))
            require(pins == {name(k): VERSIONS[k] for k in detected}, "requirements pins")
            metadata = list(folder.rglob("METADATA"))
            require(len(metadata) == (5 if case == "requirements-metadata" else 0), "metadata count")
            found = set()
            for path in metadata:
                message = Parser().parsestr(path.read_text())
                k = message["Name"].removeprefix("aegis-").upper()
                require(k not in found and k in "ABCDE", "metadata identity")
                found.add(k)
                require(message["Version"] == VERSIONS[k] and message["Metadata-Version"] == "2.4", "metadata version")
                require(path.parent.name == f"{name(k).replace('-', '_')}-{VERSIONS[k]}.dist-info", "metadata location")
                require(message["License-Expression"] == EXPRESSIONS[k], "metadata license")
                require(message["License"] is None and not message.get_all("Classifier") and not message.get_all("Requires-Dist"), "metadata fallback/graph forbidden")
        else:
            lock = tomllib.loads((folder / "input/poetry.lock").read_text())
            project = tomllib.loads((folder / "input/pyproject.toml").read_text())
            require(project["tool"]["poetry"]["dependencies"] == {"python": ">=3.12", **{name(k): VERSIONS[k] for k in "AB"}}, "Poetry direct")
            require(lock["metadata"]["lock-version"] == "2.0", "Poetry lock version")
            require(len(lock["package"]) == 5 and {p["name"] for p in lock["package"]} == {name(k) for k in "ABCDE"}, "Poetry nodes")
            actual_graph = set()
            for package in lock["package"]:
                k = package["name"].removeprefix("aegis-").upper()
                require(package["version"] == VERSIONS[k] and "license" not in package, "Poetry metadata")
                for child, constraint in package.get("dependencies", {}).items():
                    child_symbol = child.removeprefix("aegis-").upper()
                    if case == "conditional" and (k, child_symbol) == ("B", "E"):
                        require(constraint == {"version": "1.1.0", "markers": "sys_platform == 'win32'"}, "conditional marker")
                    else:
                        require(constraint == VERSIONS[child_symbol], "Poetry constraint")
                    actual_graph.add((k, child_symbol))
            require(actual_graph == graph, "Poetry input edges")
        if case == "conditional":
            exploration = expected["exploration"]
            require(expected["expected_detection"]["mode"] == "exploratory", "conditional is not a verified tool expectation")
            for platform, keys, env_graph in (("linux", "ABCD", EDGES - {("B", "E")}), ("win32", "ABCDE", EDGES)):
                projection = exploration["target_environment_projections"][platform]
                require(projection["libraries"] == [name(k) for k in keys] and
                        set(map(tuple, projection["edges"])) == edge_names(env_graph) and
                        projection["counts"] == {"libraries": len(keys), "library_edges": len(env_graph)}, "conditional projection")
        summaries.append({"case": case, "libraries": len(detected), "library_edges": len(detection_graph), "input_files": len(actual_files)})
    for filename in ("package.json", "package-lock.json"):
        require((BASE / "npm-prod/input" / filename).read_bytes() == (BASE / "npm-dev/input" / filename).read_bytes(), "npm control inputs must be byte-identical")
    if not content_only:
        freeze = load(BASE / "freeze.json")
        actual = files(BASE)
        del actual["freeze.json"]
        require(freeze["files"] == actual, "freeze hashes/inventory")
        require(freeze["input_sha256_by_case"] == {case: load(BASE / case / "expected.json")["input"]["files_sha256"] for case in CASES}, "per-case freeze")
    return {"status": "静的確認成功", "case_count": len(CASES), "cases": summaries,
            "freeze_checked": not content_only, "trivy_executed": False}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--content-only", action="store_true", help="freeze作成前の資材内容確認")
    args = parser.parse_args()
    print(json.dumps(check(args.content_only), ensure_ascii=False, indent=2))
