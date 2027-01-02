#!/usr/bin/env python3
"""インストールせずにTrivyでSBOMと脆弱性検出を検証する。標準ライブラリのみ。"""
import argparse
from collections import Counter
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import platform
import shlex
import shutil
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
CACHE = ROOT / '.cache' / 'trivy'


def read_json(path):
    return json.loads(path.read_text(encoding='utf-8'))


def sha256(path):
    with path.open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()


def inspect(sbom, scan=None):
    """JSON構造・入力の識別・参照整合性を検査。正式スキーマ検証ではない。"""
    if sbom.get('bomFormat') != 'CycloneDX' or not sbom.get('specVersion'):
        raise ValueError('CycloneDX形式またはspecVersionを確認できません')
    components = sbom.get('components', [])
    expected = {('requests', '2.19.1'), ('urllib3', '1.24.1'), ('jinja2', '2.10.1')}
    actual = {(c.get('name', '').lower(), c.get('version')) for c in components}
    if not expected <= actual:
        raise ValueError(f'入力コンポーネントが不足: {expected - actual}')
    refs = [c['bom-ref'] for c in components if 'bom-ref' in c]
    root_ref = sbom.get('metadata', {}).get('component', {}).get('bom-ref')
    if root_ref:
        refs.append(root_ref)
    if len(set(refs)) != len(refs):
        raise ValueError('bom-refが重複しています')
    for dependency in sbom.get('dependencies', []):
        for ref in [dependency['ref'], *dependency.get('dependsOn', [])]:
            if ref not in refs:
                raise ValueError(f'未定義の依存参照: {ref}')
    for c in components:
        if c.get('name', '').lower() in {p[0] for p in expected} and not c.get('purl'):
            raise ValueError('入力ライブラリのpurlがありません')
    findings = [] if scan is None else [
        v for r in scan.get('Results', []) for v in r.get('Vulnerabilities', [])
    ]
    if scan is not None:
        if not findings:
            raise ValueError('脆弱性検出を確認できません（Sprint 1完了条件未達）')
        matched = [v for v in findings if
                   (v.get('PkgName', '').lower(), v.get('InstalledVersion')) in expected]
        if not matched:
            raise ValueError('入力ライブラリに対応する脆弱性検出がありません')
    return {
        'bom_format': sbom['bomFormat'], 'spec_version': sbom['specVersion'],
        'component_count': len(components),
        'components': [{'name': c.get('name'), 'version': c.get('version'),
                        'purl': c.get('purl')} for c in components],
        'sbom_vulnerability_count': len(sbom.get('vulnerabilities', [])),
        'finding_count': len(findings),
        'unique_vulnerability_ids': len({v['VulnerabilityID'] for v in findings}),
        'severity_counts': dict(sorted(Counter(v.get('Severity', 'UNKNOWN') for v in findings).items())),
        'package_counts': dict(sorted(Counter(v['PkgName'] for v in findings).items())),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--mode', choices=['generate', 'online', 'offline'], default='offline',
                        help='generate=SBOMのみ、online=DB取得後スキャン、offline=既存DB使用')
    args = parser.parse_args()
    if not shutil.which('trivy'):
        parser.error('Trivyがありません。追加導入は事前相談が必要です')
    run_id = datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S.%fZ')
    out = ROOT / 'results' / 'sprint1' / run_id
    out.mkdir(parents=True, exist_ok=False)
    commands = []

    def run(label, arguments):
        command = ['trivy', '--config', '', '--cache-dir', str(CACHE), '--timeout', '5m', *arguments]
        record = {'command': shlex.join(command), 'cwd': str(ROOT),
                  'started_at': datetime.now(timezone.utc).isoformat()}
        commands.append(record)
        print(f'[{label}] {record["command"]}', flush=True)
        try:
            result = subprocess.run(command, cwd=ROOT, capture_output=True, text=True, timeout=360)
            record['exit_code'] = result.returncode
            (out / f'{label}.stdout.log').write_text(result.stdout, encoding='utf-8')
            (out / f'{label}.stderr.log').write_text(result.stderr, encoding='utf-8')
        except subprocess.TimeoutExpired:
            record['error'] = 'timeout after 360 seconds'
            raise RuntimeError(f'{label}: タイムアウト') from None
        finally:
            (out / 'commands.json').write_text(json.dumps(commands, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
        if result.returncode:
            raise RuntimeError(f'{label}: 終了コード{result.returncode}。{out}のログを確認してください')
        return result.stdout

    common = ['--disable-telemetry', '--skip-version-check']
    version = run('version', ['--version'])
    shutil.copyfile(ROOT / 'samples/python/requirements.txt', out / 'requirements.input.txt')
    run('generate', ['fs', *common, '--offline-scan', '--skip-db-update',
                     '--skip-java-db-update', '--format', 'cyclonedx',
                     '--output', str(out / 'sbom.cdx.json'), 'samples/python'])
    summary = inspect(read_json(out / 'sbom.cdx.json'))
    if args.mode != 'generate':
        if args.mode == 'online':
            run('download-db', ['fs', *common, '--download-db-only', '--no-progress'])
        run('scan', ['sbom', *common, '--offline-scan', '--skip-db-update',
                     '--skip-java-db-update', '--scanners', 'vuln', '--ignorefile', '',
                     '--exit-code', '0', '--format', 'json', '--output', str(out / 'scan.json'),
                     str(out / 'sbom.cdx.json')])
        summary = inspect(read_json(out / 'sbom.cdx.json'), read_json(out / 'scan.json'))
    summary.update({'run_id': run_id, 'mode': args.mode, 'trivy_version_output': version.strip(),
                    'python': platform.python_version(), 'platform': platform.platform(),
                    'completed_at': datetime.now(timezone.utc).isoformat(),
                    'validation': '構造・入力・参照確認のみ。正式なJSON Schema検証は未実施'})
    if args.mode != 'generate':
        db_metadata = CACHE / 'db' / 'metadata.json'
        shutil.copyfile(db_metadata, out / 'db-metadata.json')
        summary['database'] = {'metadata': read_json(db_metadata),
                               'sha256': sha256(CACHE / 'db' / 'trivy.db')}
    (out / 'summary.json').write_text(json.dumps(summary, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    lines = ['# 自動生成された検証結果', '', f'- 実行ID: `{run_id}`', f'- モード: `{args.mode}`',
             f'- CycloneDX: {summary["spec_version"]}', f'- コンポーネント数: {summary["component_count"]}',
             f'- 脆弱性検出件数: {summary["finding_count"]}（パッケージとIDの組）',
             f'- 一意な脆弱性ID数: {summary["unique_vulnerability_ids"]}',
             '- スキャン終了コード0は安全性の保証ではない（--exit-code 0）。',
             '- 詳細: summary.json、commands.json、scan.json（スキャン実施時）、各ログ。', '']
    (out / 'RESULT.md').write_text('\n'.join(lines), encoding='utf-8')
    # RESULT.mdを含めた最終チェックサムを保存する。
    files = sorted(p for p in out.iterdir() if p.is_file() and p.name != 'sha256sums.txt')
    (out / 'sha256sums.txt').write_text(''.join(f'{sha256(p)}  {p.name}\n' for p in files), encoding='utf-8')
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    print(f'証跡: {out.relative_to(ROOT)}')


if __name__ == '__main__':
    try:
        main()
    except (RuntimeError, ValueError, OSError) as exc:
        print(str(exc), file=sys.stderr)
        sys.exit(1)
