#!/usr/bin/env python3
"""承認済みSprint 2の自作入力・独立正解・対照を実行前に固定する。CLIは実行しない。"""
import copy
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import shutil
import tomllib

ROOT = Path(__file__).resolve().parents[1]


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def dump(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n')


def prepare():
    base = ROOT / 'samples/sprint2'
    if base.exists():
        raise SystemExit('入力の上書きは禁止。既存freezeを使用するか新しい版を作成してください。')
    baseline = ROOT / '.cache/sprint2-execution'
    baseline.mkdir(parents=True, exist_ok=True)
    shutil.copy2(ROOT / 'management/poc/achernar.json', baseline / 'management-before.json')
    dump(baseline / 'preservation-before.json', {
        str(p.relative_to(ROOT)): digest(p)
        for folder in ['results', 'samples'] for p in sorted((ROOT / folder).rglob('*'))
        if p.is_file() and not p.is_symlink()
    })
    lock = base / 'lock'
    lock.mkdir(parents=True)
    (lock / 'pyproject.toml').write_text('''# Own synthetic fixture. No packages are installed or executed.
[tool.poetry]
name = "aegis-fixture"
version = "1.0.0"
description = "Synthetic dependency graph"
authors = []

[tool.poetry.dependencies]
python = ">=3.12"
aegis-alpha = "1.0.0"
''')
    packages = []
    for name, child in [('alpha', 'beta'), ('beta', 'gamma'), ('gamma', None)]:
        text = f'''[[package]]
name = "aegis-{name}"
version = "1.0.0"
description = "Own synthetic fixture"
optional = false
python-versions = ">=3.12"
files = []
'''
        if child:
            text += f'\n[package.dependencies]\naegis-{child} = "1.0.0"\n'
        packages.append(text)
    (lock / 'poetry.lock').write_text(
        '# Handwritten parser fixture; not a Poetry resolver output.\n' + '\n'.join(packages) +
        '\n[metadata]\nlock-version = "2.0"\npython-versions = ">=3.12"\ncontent-hash = "' + '0' * 64 + '"\n')
    for p in lock.iterdir():
        tomllib.loads(p.read_text())
    req = base / 'license/requirements.txt'
    req.parent.mkdir(parents=True)
    licenses = {'aegis-mit': 'MIT', 'aegis-apache': 'Apache-2.0', 'aegis-bsd': 'BSD-3-Clause', 'aegis-unknown': None}
    req.write_text(''.join(n + '==1.0.0\n' for n in licenses))
    for name, license_id in licenses.items():
        p = base / 'license-metadata/lib/python3.12/site-packages' / (name.replace('-', '_') + '-1.0.0.dist-info/METADATA')
        p.parent.mkdir(parents=True)
        p.write_text(f'Metadata-Version: 2.4\nName: {name}\nVersion: 1.0.0\nSummary: Own synthetic metadata only\n' +
                     (f'License-Expression: {license_id}\n' if license_id else '') + '\n')
    schemas = base / 'schemas'
    schemas.mkdir()
    schema_files = ['cyclonedx-1.7.schema.json', 'cryptography-defs.schema.json', 'jsf-0.82.schema.json', 'spdx.schema.json', 'spdx-2.3.schema.json']
    management = json.loads((ROOT / 'management/poc/achernar.json').read_text())
    known = {r.get('sha256') for r in management['references']}
    for name in schema_files:
        source = ROOT / '.cache/sprint2-preparation' / name
        if digest(source) not in known:
            raise ValueError('公式資料の固定ハッシュと不一致: ' + name)
        shutil.copy2(source, schemas / name)
    valid = {'bomFormat': 'CycloneDX', 'specVersion': '1.7', 'version': 1,
             'metadata': {'timestamp': '2026-12-28T00:00:00Z'},
             'components': [{'type': 'library', 'name': 'aegis-mit', 'version': '1.0.0',
                             'bom-ref': 'pkg:pypi/aegis-mit@1.0.0', 'purl': 'pkg:pypi/aegis-mit@1.0.0',
                             'licenses': [{'license': {'id': 'MIT'}}]}]}
    controls = []
    def control(name, document, ok, pointer, keyword):
        dump(base / 'controls' / (name + '.json'), document)
        controls.append({'file': 'controls/' + name + '.json', 'valid': ok, 'pointer': pointer, 'keyword': keyword})
    control('valid', valid, True, '', '')
    bad = copy.deepcopy(valid); del bad['bomFormat']
    control('missing-bom-format', bad, False, '', 'required')
    bad = copy.deepcopy(valid); bad['version'] = '1'
    control('wrong-version-type', bad, False, '/version', 'type')
    bad = copy.deepcopy(valid); bad['metadata']['timestamp'] = '2026-02-30T25:61:00Z'
    control('bad-timestamp', bad, False, '/metadata/timestamp', 'format')
    bad = copy.deepcopy(valid); bad['components'][0]['licenses'][0]['license']['id'] = 'Not-A-License'
    control('bad-license-id', bad, False, '/components/0/licenses', 'oneOf')
    bad = copy.deepcopy(valid); bad['metadata']['supplier'] = {'url': ['http://bad host/%ZZ']}
    control('bad-iri', bad, False, '/metadata/supplier/url/0', 'format')
    oracle = {
        'lock': {'libraries': {f'aegis-{n}': {'version': '1.0.0', 'purl': f'pkg:pypi/aegis-{n}@1.0.0', 'licenses': []} for n in ['alpha', 'beta', 'gamma']},
                 'edges': [['aegis-alpha', 'aegis-beta'], ['aegis-beta', 'aegis-gamma']], 'direct': ['aegis-alpha']},
        'license': {'libraries': {n: {'version': '1.0.0', 'purl': f'pkg:pypi/{n}@1.0.0', 'licenses': [l] if l else []} for n, l in licenses.items()},
                    'edges': [], 'unknown': ['aegis-unknown']},
        'schema_controls': controls,
        'format_controls': {k: {'valid': good, 'invalid': bad} for k, good, bad in [
            ('date-time', '2026-12-28T00:00:00Z', '2026-02-30T25:61:00Z'),
            ('uri', 'https://example.invalid/spec', 'http://bad host/%ZZ'),
            ('iri-reference', 'https://example.invalid/資料', 'http://bad host/%ZZ'),
            ('date', '2026-12-28', '2026-02-30'), ('idn-email', 'fixture@example.invalid', 'invalid-address')]},
        'normalization': {
            'identity': 'library only; name/version/purl exact. All library nodes including unexpected nodes retained.',
            'edges': 'CDX dependsOn; SPDX DEPENDS_ON and reverse DEPENDENCY_OF; endpoints resolved, library-library edges compared. Root/file wrappers and CONTAINS/DESCRIBES recorded separately.',
            'licenses': 'CDX license.id or expression; SPDX licenseDeclared and licenseConcluded separately. Blank/NONE/NOASSERTION never count as an obtained license.',
            'ignored': 'format-specific IDs, UUID, timestamps, namespace and root/file wrapper identities; raw JSON preserved.',
            'unknown_reference': 'Unresolved relationship endpoints are an error; no remote Schema fetching allowed.',
            'schema_vs_completeness': 'Structural validity does not imply node/edge/license completeness.'}}
    dump(base / 'oracle.json', oracle)
    freeze = {'frozen_at': datetime.now(timezone.utc).isoformat(), 'reason': '所有者承認の計画に基づきCLI実行前に固定。正解は自作入力設計から定義。',
              'files': {str(p.relative_to(base)): digest(p) for p in sorted(base.rglob('*')) if p.is_file()},
              'legacy_inputs': {p: digest(ROOT / p) for p in ['samples/python/requirements.txt', 'results/sprint1/20261226T080728.845966Z/sbom.cdx.json']}}
    dump(base / 'freeze.json', freeze)
    print(json.dumps({'frozen_at': freeze['frozen_at'], 'files': len(freeze['files']), 'sha256': digest(base / 'freeze.json')}, ensure_ascii=False))


if __name__ == '__main__':
    prepare()
