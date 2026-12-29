"""承認済み正常系A1→B→A2のみ。初回の期待不一致で停止し、改善・再試行しない。"""
from pathlib import Path
from datetime import datetime, timezone
from collections import Counter, defaultdict
import copy
import hashlib
import json
import platform
import shutil
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent
RUN_ID = OUT.name
WORK = ROOT / '.cache/sprint3-db/validation' / RUN_ID
ACTIVE = WORK / 'active-cache'
SBOM_SOURCE = ROOT / 'results/sprint1/20261226T080728.845966Z/sbom.cdx.json'
SBOM_SHA = 'fa670b08f3a4393b52c17af21f5d78f2fb6864699c9396319efb64d31a30ffad'
FIELDS = ['VulnerabilityID', 'PkgName', 'InstalledVersion', 'FixedVersion', 'Status', 'Severity', 'SeveritySource', 'CVSS', 'VendorSeverity']
IDENTITY = ['VulnerabilityID', 'PkgName', 'InstalledVersion']
SCOPE = ['Target', 'Class', 'Type']

def now():
    return datetime.now(timezone.utc).isoformat()

def canonical(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(',', ':'))

def sha(path):
    with Path(path).open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()

def write(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n')

def require(condition, message):
    if not condition:
        raise RuntimeError(message)

def field(obj, key):
    return {'present': key in obj, **({'value': obj[key]} if key in obj else {})}

def selected(report):
    require(isinstance(report.get('Results'), list), 'Resultsが配列でないため正規化不可')
    rows = []
    for result in report['Results']:
        entry = {key: field(result, key) for key in SCOPE}
        if 'Vulnerabilities' not in result:
            entry['Vulnerabilities'] = {'present': False}
        elif result['Vulnerabilities'] is None:
            entry['Vulnerabilities'] = {'present': True, 'value': None}
        else:
            require(isinstance(result['Vulnerabilities'], list), 'Vulnerabilitiesが配列でない')
            findings = [{key: field(v, key) for key in FIELDS} for v in result['Vulnerabilities']]
            findings.sort(key=lambda v: (canonical([v[k] for k in IDENTITY]), canonical(v)))
            entry['Vulnerabilities'] = {'present': True, 'value': findings}
        rows.append(entry)
    rows.sort(key=lambda r: (canonical([r[k] for k in SCOPE]), canonical(r)))
    return {'Results': rows}

def side_fields(report):
    result = copy.deepcopy(report)
    for row in result.get('Results', []):
        if isinstance(row.get('Vulnerabilities'), list):
            for v in row['Vulnerabilities']:
                for key in FIELDS:
                    v.pop(key, None)
    return result

def difference(old, new, path=''):
    changes = []
    if type(old) is not type(new):
        return [{'path': path or '/', 'before': old, 'after': new}]
    if isinstance(old, dict):
        for key in sorted(set(old) | set(new)):
            child = path + '/' + key.replace('~', '~0').replace('/', '~1')
            if key not in old or key not in new:
                changes.append({'path': child, 'before': field(old, key), 'after': field(new, key)})
            else:
                changes.extend(difference(old[key], new[key], child))
    elif isinstance(old, list):
        if len(old) != len(new):
            changes.append({'path': path, 'before': old, 'after': new})
        else:
            for index, (a, b) in enumerate(zip(old, new)):
                changes.extend(difference(a, b, path + '/' + str(index)))
    elif old != new:
        changes.append({'path': path or '/', 'before': old, 'after': new})
    return changes

def finding_groups(normalized):
    groups = defaultdict(list)
    for row in normalized['Results']:
        values = row['Vulnerabilities'].get('value')
        for finding in values or []:
            key = canonical([row[k] for k in SCOPE] + [finding[k] for k in IDENTITY])
            groups[key].append(finding)
    return groups

def detection_diff(a, b):
    old, new = finding_groups(a), finding_groups(b)
    added = [{'identity': json.loads(k), 'records': new[k]} for k in sorted(set(new) - set(old))]
    removed = [{'identity': json.loads(k), 'records': old[k]} for k in sorted(set(old) - set(new))]
    changed = [{'identity': json.loads(k), 'before': old[k], 'after': new[k]} for k in sorted(set(old) & set(new)) if old[k] != new[k]]
    return {'normalized_equal': a == b, 'added_count': sum(len(x['records']) for x in added), 'removed_count': sum(len(x['records']) for x in removed), 'changed_identity_count': len(changed), 'added': added, 'removed': removed, 'changed': changed, 'all_selected_field_changes': difference(a, b)}

def db_inventory(directory):
    require(directory.is_dir() and not directory.is_symlink(), 'DBディレクトリ不正')
    files = {}
    for path in sorted(directory.iterdir()):
        require(path.is_file() and not path.is_symlink(), 'DB資材に不明なディレクトリまたはリンク')
        files[path.name] = {'sha256': sha(path), 'bytes': path.stat().st_size}
    require(set(files) == {'trivy.db', 'metadata.json'}, 'DB資材一式が確定条件と異なる')
    return files

def expected_inventory(asset):
    return {'trivy.db': {'sha256': asset['db_sha256'], 'bytes': asset['db_bytes']}, 'metadata.json': {'sha256': asset['metadata_sha256'], 'bytes': (ROOT / asset['metadata_path']).stat().st_size}}

def record_integrity(paths):
    return {p.relative_to(ROOT).as_posix(): {'sha256': sha(p), 'bytes': p.stat().st_size} for p in paths}

def main():
    require(not (OUT / 'execution.json').exists(), '既存実行の上書きは禁止')
    require(not WORK.exists(), '既存作業キャッシュの再利用は禁止')
    raw = (ROOT / 'management/poc/achernar.json').read_bytes()
    management = json.loads(raw)
    plan = next(p for p in management['sprint_preparations'] if p['sprint'] == 'Sprint 3')
    require([s['phase'] for s in plan['comparison_sequence']] == ['A1', 'B', 'A2'], '正常系の順序不一致')
    assets = {a['id']: a for a in plan['database_assets']}
    require(assets['A']['db_sha256'] != assets['B']['db_sha256'], '新旧DB本体が同一')
    require(assets['A']['metadata']['UpdatedAt'] != assets['B']['metadata']['UpdatedAt'], '新旧DB更新世代が同一')
    write(OUT / 'plan-snapshot.json', plan)
    policy = {'comparison_fields': FIELDS, 'scope_fields': SCOPE, 'sort_fields': IDENTITY, 'missing_null_empty_distinct': True, 'duplicates_preserved': True,
              'excluded_runtime_paths': ['/CreatedAt', '/Metadata/Timestamp'],
              'uncompared_fields': '全生JSONを保全し、選択比較フィールド以外はuncompared-fields.jsonと差分へ保存する。',
              'known_uncompared_runtime_identity': '/ReportIDは既存Sprint 1の保存出力でも実行ごとに異なる識別子。正規化対象に含めず、値と差分を明示保存する。日時以外の未知な対象外フィールド差はA1/A2で自動無視せず停止する。',
              'db_metadata': '全フィールドを別途記録し、A2はDB本体とmetadataのバイトハッシュがA1と一致すること。',
              'normal_cases_only': True, 'stop_on_first_mismatch': True, 'retries': 0}
    write(OUT / 'comparison-policy.json', policy)
    state = {'run_id': RUN_ID, 'started_at': now(), 'status': '実行中', 'authorization': '所有者が正常系3ケースA→B→Aの実行を承認。期待不一致時停止。異常系・追加改善・公開は対象外。', 'management_sha256': hashlib.sha256(raw).hexdigest(), 'runner_sha256': sha(Path(__file__)), 'python_version': platform.python_version(), 'comparison_policy_sha256': sha(OUT / 'comparison-policy.json'), 'working_cache': str(ACTIVE), 'stages': [], 'commands': [], 'negative_cases_executed': False, 'retries': 0}
    write(OUT / 'execution.json', state)
    sources = [SBOM_SOURCE, ROOT / '.cache/trivy/db/trivy.db', ROOT / '.cache/trivy/db/metadata.json']
    sources += [ROOT / a[k] for a in assets.values() for k in ['db_path', 'metadata_path']]
    before = None
    stage = None
    exit_code = 1
    try:
        before = record_integrity(sources)
        write(OUT / 'source-integrity-before.json', before)
        require(before[SBOM_SOURCE.relative_to(ROOT).as_posix()]['sha256'] == SBOM_SHA, '固定SBOMのハッシュ不一致')
        for asset in assets.values():
            require(db_inventory((ROOT / asset['db_path']).parent) == expected_inventory(asset), '基準DB資材のハッシュ不一致: ' + asset['id'])
            require(json.loads((ROOT / asset['metadata_path']).read_text()) == asset['metadata'], '基準metadata内容不一致')
        require(before['.cache/trivy/db/trivy.db']['sha256'] == assets['A']['db_sha256'], '既存キャッシュの旧DBハッシュ不一致')
        version_argv = ['trivy', '--version']
        version = subprocess.run(version_argv, cwd=ROOT, capture_output=True, text=True, timeout=30)
        (OUT / 'version.stdout.log').write_text(version.stdout)
        (OUT / 'version.stderr.log').write_text(version.stderr)
        state['commands'].append({'kind': 'version', 'argv': version_argv, 'exit_code': version.returncode})
        write(OUT / 'execution.json', state)
        require(version.returncode == 0 and 'Version: 0.77.0' in version.stdout.splitlines(), 'Trivy版または版確認終了コード不一致')
        require(shutil.disk_usage(ROOT).free > 6 * 1024**3, '専用作業領域の容量不足')
        (OUT / 'inputs').mkdir()
        fixed_sbom = OUT / 'inputs/sbom.cdx.json'
        shutil.copy2(SBOM_SOURCE, fixed_sbom)
        require(sha(fixed_sbom) == SBOM_SHA, 'SBOMコピー不一致')
        freeze = {'frozen_at': now(), 'run_id': RUN_ID, 'source_files': before, 'plan_sha256': sha(OUT / 'plan-snapshot.json'), 'runner_sha256': state['runner_sha256'], 'comparison_policy_sha256': state['comparison_policy_sha256'], 'sbom_sha256': SBOM_SHA, 'expected_stages': plan['comparison_sequence']}
        write(OUT / 'freeze.json', freeze)
        ACTIVE.mkdir(parents=True)
        normalized = {}
        raw_reports = {}
        inventories = {}
        for definition in plan['comparison_sequence']:
            phase = definition['phase']
            asset = assets[definition['db_asset_id']]
            folder = OUT / phase
            folder.mkdir()
            stage = {'phase': phase, 'case_ids': definition['case_ids'], 'asset': asset['id'], 'status': '実行中', 'started_at': now(), 'expected': definition['acceptance']}
            state['stages'].append(stage)
            write(OUT / 'execution.json', state)
            print(phase + ': DB配置・ハッシュ確認', flush=True)
            require(db_inventory((ROOT / asset['db_path']).parent) == expected_inventory(asset), '切替前の基準DB不一致')
            if (ACTIVE / 'db').exists():
                shutil.rmtree(ACTIVE / 'db')
            (ACTIVE / 'db').mkdir()
            for name, source_key in [('trivy.db', 'db_path'), ('metadata.json', 'metadata_path')]:
                source = ROOT / asset[source_key]
                shutil.copy2(source, ACTIVE / 'db' / name)
                require(source.stat().st_ino != (ACTIVE / 'db' / name).stat().st_ino, '基準資材と作業資材が同一inode')
            prior = db_inventory(ACTIVE / 'db')
            require(prior == expected_inventory(asset), '搬入したDB一式のハッシュ不一致')
            require(sha(fixed_sbom) == SBOM_SHA, '実行前SBOMハッシュ不一致')
            shutil.copy2(ACTIVE / 'db/metadata.json', folder / 'db-metadata.json')
            write(folder / 'db-before.json', prior)
            argv = ['trivy', '--config', '', '--cache-dir', str(ACTIVE), '--timeout', '5m', 'sbom', '--disable-telemetry', '--skip-version-check', '--offline-scan', '--skip-db-update', '--skip-java-db-update', '--scanners', 'vuln', '--ignorefile', '', '--exit-code', '0', '--format', 'json', '--output', str(folder / 'scan.json'), str(fixed_sbom)]
            command = {'phase': phase, 'argv': argv, 'cwd': str(ROOT), 'environment_overrides': {}, 'started_at': now()}
            state['commands'].append(command)
            write(folder / 'command.json', command)
            write(OUT / 'execution.json', state)
            with (folder / 'scan.stdout.log').open('w') as out, (folder / 'scan.stderr.log').open('w') as err:
                try:
                    result = subprocess.run(argv, cwd=ROOT, stdout=out, stderr=err, timeout=330)
                    command['exit_code'] = result.returncode
                except subprocess.TimeoutExpired:
                    command['exit_code'] = None
                    command['error'] = '330秒の実行監視上限に到達'
                    raise RuntimeError('照合コマンドのタイムアウト') from None
                finally:
                    command['completed_at'] = now()
                    write(folder / 'command.json', command)
                    write(OUT / 'execution.json', state)
            require(result.returncode == 0, phase + ': CLI終了コード非0')
            require((folder / 'scan.json').is_file(), 'CLI終了0だがJSON未生成')
            require(sha(fixed_sbom) == SBOM_SHA, '照合後SBOMハッシュ不一致')
            after = db_inventory(ACTIVE / 'db')
            write(folder / 'db-after.json', after)
            require(after == prior, '照合でDB本体またはmetadataが変更された')
            raw_report = json.loads((folder / 'scan.json').read_text())
            require(raw_report.get('Trivy', {}).get('Version') == '0.77.0', '出力Trivy版不一致')
            normalized[phase] = selected(raw_report)
            raw_reports[phase] = raw_report
            inventories[phase] = after
            write(folder / 'normalized.json', normalized[phase])
            write(folder / 'uncompared-fields.json', side_fields(raw_report))
            write(folder / 'excluded-runtime-values.json', {'CreatedAt': field(raw_report, 'CreatedAt'), 'Metadata.Timestamp': field(raw_report.get('Metadata') or {}, 'Timestamp')})
            findings = [v for row in raw_report.get('Results', []) for v in row.get('Vulnerabilities', []) or []]
            stage.update(cli_exit_code=0, finding_count=len(findings), unique_vulnerability_ids=len({v.get('VulnerabilityID') for v in findings}), severity_counts=dict(Counter(v.get('Severity') for v in findings)), db_sha256=after['trivy.db']['sha256'], metadata_sha256=after['metadata.json']['sha256'], sbom_sha256=SBOM_SHA, normalized_sha256=sha(folder / 'normalized.json'), scan_sha256=sha(folder / 'scan.json'))
            if phase == 'B':
                diff = detection_diff(normalized['A1'], normalized['B'])
                write(OUT / 'A1-to-B-diff.json', diff)
                write(OUT / 'A1-to-B-uncompared-diff.json', difference(side_fields(raw_reports['A1']), side_fields(raw_report)))
                write(OUT / 'A1-to-B-db-metadata-diff.json', difference(assets['A']['metadata'], asset['metadata']))
                state['update_difference'] = {k: diff[k] for k in ['normalized_equal', 'added_count', 'removed_count', 'changed_identity_count']}
            if phase == 'A2':
                diff = detection_diff(normalized['A1'], normalized['A2'])
                write(OUT / 'A1-to-A2-diff.json', diff)
                side_diff = difference(side_fields(raw_reports['A1']), side_fields(raw_report))
                write(OUT / 'A1-to-A2-uncompared-diff.json', side_diff)
                unexpected = [v for v in side_diff if v['path'] not in ['/CreatedAt', '/Metadata/Timestamp', '/ReportID']]
                write(OUT / 'A1-to-A2-unmapped-differences.json', unexpected)
                require(inventories['A1'] == inventories['A2'], '復元したDB一式がA1と不一致')
                require(diff['normalized_equal'] and sha(OUT / 'A1/normalized.json') == stage['normalized_sha256'], 'A1/A2の正規化照合結果が不一致')
                require(not unexpected, '対象外フィールドに未定義の差異を検出')
                state['restoration'] = {'db_and_metadata_hashes_equal': True, 'normalized_results_equal': True, 'normalized_sha256_equal': True, 'unmapped_difference_count': 0, 'raw_reports_byte_equal': sha(OUT / 'A1/scan.json') == sha(folder / 'scan.json'), 'raw_difference_notes': '生JSONの日時・実行識別子は各値と差分を保存。正規化対象と分離。'}
            stage.update(status='正常系の期待条件を充足', completed_at=now())
            write(folder / 'result.json', stage)
            write(OUT / 'execution.json', state)
            print(phase + ': 正常系成功 / findings=' + str(len(findings)), flush=True)
        state['status'] = '正常系3ケースの期待条件を充足'
        exit_code = 0
    except Exception as error:
        state.update(status='期待条件不一致または実行エラーにより停止', error=str(error))
        if stage and stage.get('status') == '実行中':
            stage.update(status='停止（期待条件を未充足）', error=str(error), completed_at=now())
            write(OUT / stage['phase'] / 'result.json', stage)
        print('STOP: ' + str(error), flush=True)
    finally:
        if before is not None:
            try:
                after = record_integrity(sources)
                write(OUT / 'source-integrity-after.json', after)
                state['source_integrity_unchanged'] = before == after
                if before != after:
                    state.update(status='原本・基準資材の不一致により停止', error='原本・基準資材のハッシュが変化')
                    exit_code = 1
            except Exception as error:
                state.update(status='保全確認エラーにより停止', integrity_error=str(error))
                exit_code = 1
        state.update(exit_code=exit_code, completed_at=now())
        write(OUT / 'execution.json', state)
        lines = ['# Sprint 3：正常系3ケースの実行結果', '', '実行ID: ' + RUN_ID, '', '状態: ' + state['status'], '', '| ケース | テストID | 状態 | 検出件数 |', '| --- | --- | --- | --- |']
        for item in state['stages']:
            lines.append('| ' + item['phase'] + ' | ' + ' / '.join(item['case_ids']) + ' | ' + item['status'] + ' | ' + str(item.get('finding_count', '未確定')) + ' |')
        if state.get('error'):
            lines += ['', '停止理由: ' + state['error']]
        lines += ['', '異常系5ケースは未実行。TP-A-04-03-001全体、Sprint Goal、G4全体の完了承認とは区別する。公式版固定仕様への全面適合・物理遮断の証明ではない。', '', '生JSON・コマンド・開始終了日時・終了コード・DB metadata・入出力ハッシュ・正規化結果・全差分は同じ実行ディレクトリに保存。正本・Wiki・Excel・公開環境は今回変更しない。']
        (OUT / 'RESULT.md').write_text('\n'.join(lines) + '\n')
        files = sorted(p for p in OUT.rglob('*') if p.is_file() and p.name != 'sha256sums.txt')
        (OUT / 'sha256sums.txt').write_text(''.join(sha(p) + '  ' + p.relative_to(OUT).as_posix() + '\n' for p in files))
    print(json.dumps(state, ensure_ascii=False, indent=2), flush=True)
    return exit_code

if __name__ == '__main__':
    raise SystemExit(main())
