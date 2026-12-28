#!/usr/bin/env python3
"""固定入力によるTrivy実機試験。raw/失敗/版/コマンド/正解差分を別実行先へ保存する。"""
import argparse
from datetime import datetime, timezone
import hashlib
from importlib.metadata import version
import json
import os
from pathlib import Path
import platform
import shutil
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
INPUT = ROOT / 'samples/sprint2'


def now():
    return datetime.now(timezone.utc).isoformat()


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read(path):
    return json.loads(path.read_text())


def write(path, data):
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n')


def verify_freeze():
    path = INPUT / ('freeze-v2.json' if (INPUT / 'freeze-v2.json').exists() else 'freeze.json')
    frozen = read(path)
    actual={str(p.relative_to(INPUT)) for p in INPUT.rglob('*') if p.is_file()}
    if actual-set(frozen['files'])-{'freeze.json','freeze-v2.json'} or any(p.is_symlink() for p in INPUT.rglob('*')):
        raise ValueError('未固定ファイルまたはシンボリックリンクを入力へ追加できません')
    for name, expected in frozen['files'].items():
        if sha(INPUT / name) != expected:
            raise ValueError('固定入力が変更されました: ' + name)
    for name, expected in frozen['legacy_inputs'].items():
        if sha(ROOT / name) != expected:
            raise ValueError('既存証跡が変更されました: ' + name)
    return path, frozen


def normalized(doc, fmt):
    """全libraryを保持し、不明参照や重複識別を隠さない。"""
    libraries, ids, excluded, errors = {}, {}, [], []
    if fmt == 'cyclonedx':
        nodes = doc.get('components', [])
        def walk(nodes):
            for n in nodes:
                yield n
                yield from walk(n.get('components', []))
        nodes = list(walk(nodes))
        root = doc.get('metadata', {}).get('component', {})
        nodes += [root] if root else []
        for n in nodes:
            ident, name = n.get('bom-ref'), n.get('name')
            islib = n.get('type') == 'library'
            if ident:
                if ident in ids:
                    errors.append('duplicate-id:' + ident)
                ids[ident] = name if islib else None
            if not islib:
                excluded.append({'id': ident, 'type': n.get('type'), 'name': name}); continue
            license_values = []
            for l in n.get('licenses', []):
                value = l.get('license', {}).get('id') or l.get('license', {}).get('name') or l.get('expression')
                if value:
                    license_values.append(value)
            if name in libraries:
                errors.append('duplicate-library:' + name)
            libraries[name] = {'version': n.get('version'), 'purl': n.get('purl'), 'licenses': sorted(license_values), 'raw_license': n.get('licenses', [])}
        relations = [(r['ref'], d, 'DEPENDS_ON') for r in doc.get('dependencies', []) for d in r.get('dependsOn', [])]
        # A dependency list for a leaf is still a reference that must resolve.
        for r in doc.get('dependencies', []):
            if r['ref'] not in ids:
                errors.append('unresolved-dependency-ref:' + r['ref'])
    else:
        ids[doc.get('SPDXID')] = None
        for f in doc.get('files', []):
            ids[f['SPDXID']] = None
        for n in doc.get('packages', []):
            ident, name = n['SPDXID'], n['name']
            purls = [r['referenceLocator'] for r in n.get('externalRefs', []) if r.get('referenceType') == 'purl']
            purl = purls[0] if len(purls) == 1 else None
            islib = n.get('primaryPackagePurpose') == 'LIBRARY' or bool(purl and purl.startswith('pkg:pypi/'))
            if len(purls) > 1:
                errors.append('multiple-purls:' + name)
            if ident in ids:
                errors.append('duplicate-id:' + ident)
            ids[ident] = name if islib else None
            if not islib:
                excluded.append({'id': ident, 'name': name, 'reason': 'root/file wrapper', 'purls': purls})
                if purls or n.get('primaryPackagePurpose') not in ['APPLICATION', 'SOURCE', 'FILE']:
                    errors.append('unclassified-package:' + name)
                continue
            raw = {k: n.get(k) for k in ['licenseDeclared', 'licenseConcluded']}
            licenses = sorted({l for l in raw.values() if l and l not in ['NONE', 'NOASSERTION']})
            if name in libraries:
                errors.append('duplicate-library:' + name)
            libraries[name] = {'version': n.get('versionInfo'), 'purl': purl, 'licenses': licenses, 'raw_license': raw}
        relations = [(r['spdxElementId'], r['relatedSpdxElement'], r['relationshipType']) for r in doc.get('relationships', [])]
    edges, other = set(), []
    for a, b, kind in relations:
        if a not in ids or b not in ids:
            errors.append('unresolved-relationship:' + str((a, b, kind)))
            continue
        if kind == 'DEPENDENCY_OF':
            a, b, kind = b, a, 'DEPENDS_ON'
        if ids[a] and ids[b] and kind == 'DEPENDS_ON':
            edges.add((ids[a], ids[b]))
        else:
            other.append({'from': a, 'to': b, 'kind': kind, 'reason': 'wrapper edge or non-dependency relationship'})
    return {'libraries': libraries, 'edges': sorted(map(list, edges)), 'excluded_nodes': excluded, 'other_relationships': other, 'errors': errors}


def compare(actual, oracle):
    expected, found = oracle['libraries'], actual['libraries']
    differences = {field: [] for field in ['components', 'licenses', 'edges', 'references']}
    for name in sorted(set(expected) | set(found)):
        if name not in found or name not in expected:
            differences['components'].append({'name': name, 'expected': expected.get(name), 'actual': found.get(name)})
            if name in expected and expected[name]['licenses']:
                differences['licenses'].append({'name': name, 'reason': 'expected licensed component missing', 'expected': expected[name]['licenses'], 'actual': None})
            continue
        for field in ['version', 'purl']:
            if expected[name][field] != found[name][field]:
                differences['components'].append({'name': name, 'field': field, 'expected': expected[name][field], 'actual': found[name][field]})
        if expected[name]['licenses'] != found[name]['licenses']:
            differences['licenses'].append({'name': name, 'expected': expected[name]['licenses'], 'actual': found[name]['licenses']})
    if oracle['edges'] != actual['edges']:
        differences['edges'].append({'expected': oracle['edges'], 'actual': actual['edges']})
    differences['references'] = actual['errors']
    return {'passed': not any(differences.values()), 'facets': {k: not v for k, v in differences.items()}, 'differences': differences}


def schema_profile():
    from jsonschema import Draft7Validator, FormatChecker, RefResolver
    schemas = {p.name: read(p) for p in (INPUT / 'schemas').glob('*.json')}
    store = {}
    for name, schema in schemas.items():
        Draft7Validator.check_schema(schema)
        for key in [schema.get('$id'), 'http://cyclonedx.org/schema/' + name, 'https://cyclonedx.org/schema/' + name]:
            if key:
                store[key] = schema
    # The main file is cached under a descriptive local filename.
    store['http://cyclonedx.org/schema/bom-1.7.schema.json'] = schemas['cyclonedx-1.7.schema.json']
    formats = set()
    def walk(x):
        if isinstance(x, dict):
            if isinstance(x.get('format'), str):
                formats.add(x['format'])
            for v in x.values(): walk(v)
        elif isinstance(x, list):
            for v in x: walk(v)
    for s in schemas.values(): walk(s)
    checker = FormatChecker()
    missing = sorted(formats - checker.checkers.keys())
    class LocalResolver(RefResolver):
        def resolve_remote(self, uri):
            raise ValueError('Unregistered Schema reference forbidden: ' + uri)
    def errors(doc, name):
        schema = schemas[name]
        resolver = LocalResolver.from_schema(schema, store=store)
        validator = Draft7Validator(schema, resolver=resolver, format_checker=checker)
        return [{'pointer': '/' + '/'.join(map(str, e.absolute_path)) if e.absolute_path else '',
                 'keyword': e.validator, 'message': e.message} for e in validator.iter_errors(doc)]
    return errors, checker, sorted(formats), missing


def validate_artifacts(run):
    oracle = read(INPUT / 'oracle.json')
    errors, checker, formats, missing = schema_profile()
    checks = {'formats': formats, 'missing_formats': missing, 'format_controls': [], 'schema_controls': [], 'artifacts': []}
    for fmt, values in oracle['format_controls'].items():
        if fmt not in checker.checkers:
            checks['format_controls'].append({'format': fmt, 'passed': False, 'reason': 'not registered'}); continue
        valid = checker.conforms(values['valid'], fmt)
        invalid = checker.conforms(values['invalid'], fmt)
        checks['format_controls'].append({'format': fmt, 'valid_accepted': valid, 'invalid_accepted': invalid, 'passed': valid and not invalid})
    for c in oracle['schema_controls']:
        observed = errors(read(INPUT / c['file']), 'cyclonedx-1.7.schema.json')
        matched = not observed if c['valid'] else any(e['pointer'].startswith(c['pointer']) and e['keyword'] == c['keyword'] for e in observed)
        checks['schema_controls'].append({**c, 'errors': observed, 'passed': matched})
    targets = [('legacy.cdx.json', 'cyclonedx-1.7.schema.json')]
    targets += [(str(p.relative_to(run)), 'cyclonedx-1.7.schema.json' if p.name.endswith('.cdx.json') else 'spdx-2.3.schema.json')
                for p in sorted(run.glob('*.json')) if p.name.endswith(('.cdx.json', '.spdx.json')) and p.name != 'legacy.cdx.json']
    for name, schema_name in targets:
        doc = read(run / name)
        observed = errors(doc, schema_name)
        declaration = (doc.get('bomFormat') == 'CycloneDX' and doc.get('specVersion') == '1.7') if 'cyclonedx' in schema_name else (doc.get('spdxVersion') == 'SPDX-2.3' and doc.get('dataLicense') == 'CC0-1.0')
        checks['artifacts'].append({'file': name, 'schema': schema_name, 'declaration_matched': declaration, 'errors': observed, 'structural_passed': not observed and declaration})
    checks['profile_ready'] = not missing and all(c['passed'] for c in checks['format_controls'] + checks['schema_controls'])
    checks['passed'] = checks['profile_ready'] and bool(checks['artifacts']) and all(c['structural_passed'] for c in checks['artifacts'])
    write(run / 'schema-validation.json', checks)
    return checks


def execute(run):
    freeze_path, frozen = verify_freeze()
    run.mkdir(parents=True, exist_ok=False)
    shutil.copy2(freeze_path, run / 'input-freeze.json')
    shutil.copy2(INPUT / 'oracle.json', run / 'oracle.json')
    shutil.copy2(ROOT / 'results/sprint1/20261226T080728.845966Z/sbom.cdx.json', run / 'legacy.cdx.json')
    script = Path(__file__).resolve()
    shutil.copy2(script, run / 'runner-source.py')
    management = ROOT / 'management/poc/achernar.json'
    shutil.copy2(management, run / 'management-at-start.json')
    trivy = shutil.which('trivy')
    if not trivy:
        raise RuntimeError('Trivy not found')
    v = subprocess.run([trivy, '--version'], capture_output=True, text=True, check=True)
    (run / 'version.stdout.log').write_text(v.stdout)
    if 'Version: 0.77.0' not in v.stdout:
        raise ValueError('Approved Trivy version mismatch')
    metadata = {'run_id': run.name, 'started_at': now(), 'freeze_sha256': sha(freeze_path), 'freeze_at': frozen['frozen_at'],
                'runner_sha256': sha(script), 'management_sha256': sha(management), 'python': platform.python_version(),
                'python_executable': sys.executable, 'trivy': trivy, 'trivy_sha256': sha(Path(trivy)),
                'db': 'Not used or updated: license scanner only, offline flags; no physical network isolation claim.',
                'packages': {n: version(n) for n in ['jsonschema', 'attrs', 'pyrsistent', 'six']}, 'commands': []}
    cache = ROOT / '.cache/sprint2-execution/trivy' / run.name
    oracle = read(INPUT / 'oracle.json')
    comparisons = []
    for target in ['lock', 'license']:
        for fmt, suffix in [('cyclonedx', 'cdx'), ('spdx-json', 'spdx')]:
            name = target + '.' + suffix
            out = run / (name + '.json')
            args = [trivy, '--config', '', '--cache-dir', str(cache), '--timeout', '5m', 'fs', '--disable-telemetry',
                    '--skip-version-check', '--offline-scan', '--skip-db-update', '--skip-java-db-update', '--pkg-types', 'library',
                    '--scanners', 'license', '--format', fmt, '--output', str(out), str(INPUT / target)]
            env = os.environ.copy()
            for k in list(env):
                if k.startswith('TRIVY_') or k in ['VIRTUAL_ENV', 'CONDA_PREFIX']:
                    env.pop(k)
            if target == 'license':
                env['VIRTUAL_ENV'] = str(INPUT / 'license-metadata')
            started = now()
            proc = subprocess.run(args, cwd=ROOT, env=env, capture_output=True, text=True, timeout=330)
            (run / (name + '.stdout.log')).write_text(proc.stdout)
            (run / (name + '.stderr.log')).write_text(proc.stderr)
            metadata['commands'].append({'argv': args, 'started_at': started, 'finished_at': now(), 'exit_code': proc.returncode,
                                         'virtual_env_override': env.get('VIRTUAL_ENV'), 'stdout': name + '.stdout.log', 'stderr': name + '.stderr.log'})
            write(run / 'execution.json', metadata)
            if proc.returncode == 0 and out.exists():
                norm = normalized(read(out), fmt)
                write(run / (name + '.normalized.json'), norm)
                comparisons.append({'input': target, 'format': fmt, 'file': out.name, **compare(norm, oracle[target])})
            else:
                comparisons.append({'input': target, 'format': fmt, 'passed': False, 'reason': 'CLI failure or missing artifact'})
    write(run / 'comparison.json', comparisons)
    schema = validate_artifacts(run)
    metadata.update({'finished_at': now(), 'exit_code': 0 if all(c['passed'] for c in comparisons) and schema['passed'] else 1})
    write(run / 'execution.json', metadata)
    write(run / 'checksums.json', {str(p.relative_to(run)): sha(p) for p in sorted(run.rglob('*')) if p.is_file() and p.name != 'checksums.json'})
    print(json.dumps({'run_id': run.name, 'comparisons': [{'input': c['input'], 'format': c['format'], 'passed': c['passed'], 'facets': c.get('facets')} for c in comparisons],
                      'schema_profile_ready': schema['profile_ready'], 'schema_passed': schema['passed'], 'exit_code': metadata['exit_code']}, ensure_ascii=False))
    return metadata['exit_code']


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--run-id', required=True)
    args = parser.parse_args()
    if not args.run_id.replace('-', '').replace('_', '').isalnum():
        parser.error('run-id must be alphanumeric with - or _')
    raise SystemExit(execute(ROOT / 'results/sprint2' / args.run_id))
