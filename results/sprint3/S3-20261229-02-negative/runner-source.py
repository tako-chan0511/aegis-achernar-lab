"""確定済み異常系5ケースを独立コピーで実行。期待不一致で停止し、再試行しない。"""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import shutil
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent
RUN_ID = OUT.name
WORK = ROOT / '.cache/sprint3-db/validation' / RUN_ID
NORMAL = ROOT / 'results/sprint3/S3-20261229-01-normal'
SBOM = ROOT / 'results/sprint1/20261226T080728.845966Z/sbom.cdx.json'
SBOM_SHA = 'fa670b08f3a4393b52c17af21f5d78f2fb6864699c9396319efb64d31a30ffad'
ORDER = ['db-missing', 'metadata-missing', 'metadata-invalid-json', 'schema-mismatch', 'db-corrupted']
GATE_SOURCE = '''from pathlib import Path
import hashlib,json,sys
p=Path(sys.argv[1]);expected=sys.argv[2]
with p.open('rb') as f:actual=hashlib.file_digest(f,'sha256').hexdigest()
result={'path':str(p),'expected_sha256':expected,'actual_sha256':actual,'match':actual==expected}
print(json.dumps(result,ensure_ascii=False))
if actual!=expected:print('SHA-256 mismatch: expected='+expected+' actual='+actual,file=sys.stderr)
sys.exit(0 if actual==expected else 1)
'''

def now():
    return datetime.now(timezone.utc).isoformat()

def sha(path):
    with Path(path).open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()

def write(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n')

def require(condition, message):
    if not condition:
        raise RuntimeError(message)

def inventory(directory):
    result = {}
    require(directory.is_dir() and not directory.is_symlink(), 'DBコピーのディレクトリ不正')
    for name in ['trivy.db', 'metadata.json']:
        path = directory / name
        result[name] = {'exists': path.is_file()}
        if path.is_file():
            require(not path.is_symlink(), 'DB資材のシンボリックリンクは禁止')
            result[name].update(sha256=sha(path), bytes=path.stat().st_size)
    result['other_entries'] = sorted(p.name for p in directory.iterdir() if p.name not in result)
    return result

def normal_copy_matches(inv, asset):
    return inv['trivy.db'].get('sha256') == asset['db_sha256'] and inv['metadata.json'].get('sha256') == asset['metadata_sha256'] and not inv['other_entries']

def integrity(paths):
    return {p.relative_to(ROOT).as_posix(): {'sha256': sha(p), 'bytes': p.stat().st_size} for p in paths}

def fixture_check(key, inv, asset, directory):
    db, meta = inv['trivy.db'], inv['metadata.json']
    if key == 'db-missing':
        return not db['exists'] and meta.get('sha256') == asset['metadata_sha256']
    if key == 'metadata-missing':
        return db.get('sha256') == asset['db_sha256'] and not meta['exists']
    if key == 'metadata-invalid-json':
        return db.get('sha256') == asset['db_sha256'] and (directory / 'metadata.json').read_bytes() == b'{'
    if key == 'schema-mismatch':
        changed = dict(asset['metadata'], Version=1)
        return db.get('sha256') == asset['db_sha256'] and json.loads((directory / 'metadata.json').read_text()) == changed
    if key == 'db-corrupted':
        return db['exists'] and db.get('sha256') != asset['db_sha256'] and db.get('bytes') == asset['db_bytes'] and meta.get('sha256') == asset['metadata_sha256']
    return False

def main():
    require(not (OUT / 'execution.json').exists() and not WORK.exists(), '既存実行・既存キャッシュの再利用は禁止')
    raw = (ROOT / 'management/poc/achernar.json').read_bytes()
    plan = next(p for p in json.loads(raw)['sprint_preparations'] if p['sprint'] == 'Sprint 3')
    definitions = plan['negative_cases']
    require([n['scenario'] for n in definitions] == ORDER, '確定済み5ケースの順序が不一致')
    require(all(n['case_id'] == 'TP-A-04-03-001' for n in definitions), '対象ID不一致')
    assets = {a['id']: a for a in plan['database_assets']}
    normal = json.loads((NORMAL / 'execution.json').read_text())
    require(normal['exit_code'] == 0, '正常系の保存結果が成功でない')
    write(OUT / 'plan-snapshot.json', plan)
    (OUT / 'sha256-gate.py').write_text(GATE_SOURCE)
    normal_diff_path = NORMAL / 'A1-to-B-diff.json'
    changes = json.loads(normal_diff_path.read_text())['changed']
    require(len(changes) == 1, '正常系の属性変更件数が保存報告と不一致')
    old, new = changes[0]['before'][0], changes[0]['after'][0]
    require(old['VulnerabilityID'] == new['VulnerabilityID'] and old['PkgName'] == new['PkgName'], '属性変更対象の識別不一致')
    changed_keys = [k for k in old['VendorSeverity']['value'] if old['VendorSeverity']['value'][k] != new['VendorSeverity']['value'].get(k)]
    require(changed_keys == ['alma'], '属性変更内容が既存証跡と不一致')
    change_record = {'source': normal_diff_path.relative_to(ROOT).as_posix(), 'source_sha256': sha(normal_diff_path), 'vulnerability_id': old['VulnerabilityID']['value'], 'package': old['PkgName']['value'], 'installed_version': old['InstalledVersion']['value'], 'attribute': 'VendorSeverity.alma', 'before': old['VendorSeverity']['value']['alma'], 'after': new['VendorSeverity']['value']['alma'], 'overall_severity_before': old['Severity']['value'], 'overall_severity_after': new['Severity']['value'], 'basis': '保存済み正常系差分のみ。追加調査なし。'}
    write(OUT / 'normal-attribute-change.json', change_record)
    normal_argv = next(c['argv'] for c in normal['commands'] if c.get('phase') == 'A1')
    require('--skip-db-update' in normal_argv and '--skip-java-db-update' in normal_argv and '--offline-scan' in normal_argv and '--download-db-only' not in normal_argv, '照合条件の更新禁止フラグ不一致')
    state = {'run_id': RUN_ID, 'started_at': now(), 'status': '実行中', 'case_id': 'TP-A-04-03-001', 'authorization': '所有者が異常系5ケースの実行を承認。期待不一致で停止。原本・新旧DB・既存キャッシュは不変。追加調査・改善・公開・Sprint完了判定なし。', 'management_sha256': hashlib.sha256(raw).hexdigest(), 'runner_sha256': sha(Path(__file__)), 'gate_source_sha256': sha(OUT / 'sha256-gate.py'), 'cases': [], 'commands': [], 'retries': 0, 'attribute_change': change_record}
    write(OUT / 'execution.json', state)
    protected = [SBOM, ROOT / '.cache/trivy/db/trivy.db', ROOT / '.cache/trivy/db/metadata.json']
    protected += [ROOT / a[k] for a in assets.values() for k in ['db_path', 'metadata_path']]
    normal_cache = Path(normal['working_cache']) / 'db'
    protected += [normal_cache / 'trivy.db', normal_cache / 'metadata.json']
    protected += sorted(p for p in NORMAL.rglob('*') if p.is_file())
    before = None
    record = None
    completed_copies = {}
    exit_code = 1
    try:
        before = integrity(protected)
        write(OUT / 'protected-integrity-before.json', before)
        require(before[SBOM.relative_to(ROOT).as_posix()]['sha256'] == SBOM_SHA, '固定SBOMハッシュ不一致')
        for asset in assets.values():
            require(before[asset['db_path']]['sha256'] == asset['db_sha256'] and before[asset['metadata_path']]['sha256'] == asset['metadata_sha256'], '基準DBまたはmetadataハッシュ不一致')
        require(before['.cache/trivy/db/trivy.db']['sha256'] == assets['A']['db_sha256'], '既存キャッシュDB不一致')
        require(before[(normal_cache / 'trivy.db').relative_to(ROOT).as_posix()]['sha256'] == assets['A']['db_sha256'], '正常系の復元済みキャッシュ不一致')
        version_record = {'kind': 'version', 'argv': ['trivy', '--version'], 'started_at': now()}
        version = subprocess.run(version_record['argv'], cwd=ROOT, capture_output=True, text=True, timeout=30)
        version_record.update(exit_code=version.returncode, completed_at=now())
        state['commands'].append(version_record)
        (OUT / 'version.stdout.log').write_text(version.stdout)
        (OUT / 'version.stderr.log').write_text(version.stderr)
        require(version.returncode == 0 and 'Version: 0.77.0' in version.stdout.splitlines(), 'Trivy版確認不一致')
        require(shutil.disk_usage(ROOT).free > 15 * 1024**3, '異常系専用コピー用の空き容量不足')
        (OUT / 'inputs').mkdir()
        fixed_sbom = OUT / 'inputs/sbom.cdx.json'
        shutil.copy2(SBOM, fixed_sbom)
        require(sha(fixed_sbom) == SBOM_SHA, 'SBOMコピー不一致')
        write(OUT / 'freeze.json', {'frozen_at': now(), 'run_id': RUN_ID, 'plan_sha256': sha(OUT / 'plan-snapshot.json'), 'runner_sha256': state['runner_sha256'], 'gate_source_sha256': state['gate_source_sha256'], 'protected_files': before, 'cases': definitions, 'base_argv': normal_argv, 'policy': '4ケースはTrivy CLI非ゼロのDBエラー、破損DBだけはSHA-256検査非ゼロ・Trivy未起動。独立専用コピー、DB自動更新・取得・フォールバック・再試行は禁止。期待不一致で次ケースへ進まない。'})
        for definition in definitions:
            key = definition['scenario']
            folder = OUT / key
            folder.mkdir()
            cache = ROOT / definition['cache_path'].replace('<RUN_ID>', RUN_ID)
            require(cache.is_relative_to(WORK) and not cache.exists(), '専用コピー先不正または既存')
            asset = assets[definition['db_asset_id']]
            record = {'scenario': key, 'title': definition['title'], 'case_id': definition['case_id'], 'expected_rejection_layer': definition['rejection_layer'], 'expected': definition['acceptance'], 'cache_path': str(cache), 'started_at': now(), 'status': '実行中', 'trivy_invoked': False}
            state['cases'].append(record)
            write(OUT / 'execution.json', state)
            print(key + ': 独立コピーの作成・ハッシュ確認', flush=True)
            require(sha(ROOT / asset['db_path']) == asset['db_sha256'] and sha(ROOT / asset['metadata_path']) == asset['metadata_sha256'], 'コピー直前の基準資材不一致')
            directory = cache / 'db'
            directory.mkdir(parents=True)
            for name, field in [('trivy.db', 'db_path'), ('metadata.json', 'metadata_path')]:
                source = ROOT / asset[field]
                shutil.copy2(source, directory / name)
                require(source.stat().st_ino != (directory / name).stat().st_ino, '基準資材と専用コピーが同一inode')
            initial = inventory(directory)
            write(folder / 'copy-before-mutation.json', initial)
            require(normal_copy_matches(initial, asset), '正常コピーが基準ハッシュと不一致')
            mutation = {'description': definition['mutation'], 'started_at': now()}
            if key == 'db-missing':
                (directory / 'trivy.db').unlink()
            elif key == 'metadata-missing':
                (directory / 'metadata.json').unlink()
            elif key == 'metadata-invalid-json':
                (directory / 'metadata.json').write_bytes(b'{')
            elif key == 'schema-mismatch':
                changed = dict(asset['metadata'], Version=1)
                write(directory / 'metadata.json', changed)
            elif key == 'db-corrupted':
                with (directory / 'trivy.db').open('r+b') as stream:
                    first = stream.read(1)
                    require(len(first) == 1, 'DB先頭バイトなし')
                    stream.seek(0)
                    altered = bytes([first[0] ^ 1])
                    stream.write(altered)
                    mutation.update(offset=0, original_byte=first.hex(), altered_byte=altered.hex())
            mutation['completed_at'] = now()
            write(folder / 'mutation.json', mutation)
            prepared = inventory(directory)
            write(folder / 'fixture-before-execution.json', prepared)
            require(fixture_check(key, prepared, asset, directory), '指定した異常資材の条件と不一致')
            hash_results = {'expected_db_sha256': asset['db_sha256'], 'expected_metadata_sha256': asset['metadata_sha256'], 'copied_files_match_before_mutation': True, 'prepared_fixture': prepared, 'intentional_fault_matches_plan': True, 'normal_db_hash_matches_after_mutation': prepared['trivy.db'].get('sha256') == asset['db_sha256'], 'normal_metadata_hash_matches_after_mutation': prepared['metadata.json'].get('sha256') == asset['metadata_sha256'], 'note': '最初の4ケースのハッシュ観測は資材確認。Trivy拒否の代用ゲートにはしない。'}
            write(folder / 'sha256-check.json', hash_results)
            require(sha(fixed_sbom) == SBOM_SHA, '実行前SBOMハッシュ不一致')
            if definition['trivy_invoked_in_plan']:
                argv = normal_argv.copy()
                argv[argv.index('--cache-dir') + 1] = str(cache)
                argv[argv.index('--output') + 1] = str(folder / 'scan.json')
                argv[-1] = str(fixed_sbom)
                record['trivy_invoked'] = True
                kind = 'Trivy'
            else:
                argv = [sys.executable, '-B', str(OUT / 'sha256-gate.py'), str(directory / 'trivy.db'), asset['db_sha256']]
                kind = 'SHA-256検査'
            command = {'scenario': key, 'kind': kind, 'argv': argv, 'cwd': str(ROOT), 'environment_overrides': {}, 'started_at': now()}
            state['commands'].append(command)
            write(folder / 'command.json', command)
            write(OUT / 'execution.json', state)
            with (folder / 'stdout.log').open('w') as out, (folder / 'stderr.log').open('w') as err:
                try:
                    result = subprocess.run(argv, cwd=ROOT, stdout=out, stderr=err, timeout=330)
                    command['exit_code'] = result.returncode
                except subprocess.TimeoutExpired:
                    command.update(exit_code=None, error='実行監視330秒でタイムアウト')
                    raise RuntimeError(key + ': タイムアウトは期待する拒否の確認としない') from None
                finally:
                    command['completed_at'] = now()
                    write(folder / 'command.json', command)
                    write(OUT / 'execution.json', state)
            stderr = (folder / 'stderr.log').read_text()
            record.update(observed_exit_code=result.returncode, observed_rejection_layer=kind, error_content=stderr.strip())
            after = inventory(directory)
            write(folder / 'fixture-after-execution.json', after)
            completed_copies[key] = {'directory': str(directory), 'inventory': after}
            require(result.returncode != 0, key + ': 期待は拒否だが終了コード0')
            if definition['trivy_invoked_in_plan']:
                download_events = [line for line in stderr.splitlines() if 'INFO' in line and any(t in line for t in ['Downloading vulnerability DB', 'Downloading artifact', 'Artifact successfully downloaded', 'Updating vulnerability DB'])]
                write(folder / 'db-auto-update-observation.json', {'update_disabled_flags': ['--offline-scan', '--skip-db-update', '--skip-java-db-update'], 'observed_download_events': download_events, 'physical_network_isolation_tested': False, 'files_before': prepared, 'files_after': after})
                require(not download_events, key + ': DB取得・更新イベントを検出')
                require('FATAL' in stderr and ('DB' in stderr or 'database' in stderr.lower()), key + ': 非ゼロだがDB由来エラーとして確認できない')
                require(not (folder / 'scan.json').exists(), key + ': 拒否のはずが照合JSONを生成')
                if key != 'db-missing':
                    require(after['trivy.db'].get('sha256') == asset['db_sha256'], key + ': 正常だったDB本体が変化')
            else:
                gate = json.loads((folder / 'stdout.log').read_text())
                write(folder / 'gate-result.json', gate)
                require(gate['match'] is False and gate['expected_sha256'] == asset['db_sha256'] and gate['actual_sha256'] == prepared['trivy.db']['sha256'], 'SHA-256拒否の期待値・観測値不一致')
                require(after == prepared and not record['trivy_invoked'], 'SHA-256ゲートで資材変化またはTrivy起動')
            require(sha(fixed_sbom) == SBOM_SHA, '実行後SBOMハッシュ不一致')
            record.update(status='期待する異常拒否を確認', completed_at=now(), sha256_check='sha256-check.json', fixture_changed_during_execution=prepared != after)
            write(folder / 'result.json', record)
            write(OUT / 'execution.json', state)
            print(key + ': 期待する拒否を確認 / exit=' + str(result.returncode), flush=True)
        state['status'] = '異常系5ケースの期待条件を充足'
        exit_code = 0
    except Exception as error:
        state.update(status='期待不一致または実行エラーにより停止', error=str(error))
        if record and record.get('status') == '実行中':
            record.update(status='停止（期待条件を未充足）', stop_reason=str(error), completed_at=now())
            write(OUT / record['scenario'] / 'result.json', record)
        print('STOP: ' + str(error), flush=True)
    finally:
        if before is not None:
            try:
                after_protected = integrity(protected)
                write(OUT / 'protected-integrity-after.json', after_protected)
                state['protected_files_unchanged'] = before == after_protected
                if before != after_protected:
                    state.update(status='保護対象ファイルの変化を検出し停止', error='原本・基準DB・既存／正常系キャッシュ・正常系証跡の不変条件不一致')
                    exit_code = 1
                copy_checks = {}
                for key, value in completed_copies.items():
                    actual = inventory(Path(value['directory']))
                    copy_checks[key] = {'unchanged_after_case': actual == value['inventory'], 'inventory': actual}
                    if actual != value['inventory']:
                        state.update(status='先行ケースの専用コピー変化を検出し停止', error=key + ': ケース終了後に資材が変化')
                        exit_code = 1
                write(OUT / 'case-copies-final-integrity.json', copy_checks)
                state['completed_case_copies_unchanged'] = all(c['unchanged_after_case'] for c in copy_checks.values())
            except Exception as error:
                state.update(status='保全確認エラーにより停止', integrity_error=str(error))
                exit_code = 1
        state.update(exit_code=exit_code, completed_at=now())
        write(OUT / 'execution.json', state)
        lines = ['# Sprint 3：異常系5ケースの検証結果', '', '実行ID: ' + RUN_ID, '', '状態: ' + state['status'], '', '| ケース | 拒否層 | 終了コード | 結果 |', '| --- | --- | --- | --- |']
        for definition in definitions:
            item = next((c for c in state['cases'] if c['scenario'] == definition['scenario']), None)
            lines.append('| ' + definition['title'] + ' | ' + definition['rejection_layer'] + ' | ' + str(item.get('observed_exit_code', '未確定') if item else '未実行') + ' | ' + (item['status'] if item else '未実行') + ' |')
        if state.get('error'):
            lines += ['', '停止理由: ' + state['error']]
        lines += ['', '## 正常系の属性変更（保存済み差分から）', '', '- 脆弱性ID: ' + change_record['vulnerability_id'], '- 対象: ' + change_record['package'] + ' ' + change_record['installed_version'], '- 属性: ' + change_record['attribute'], '- 変更: ' + str(change_record['before']) + ' → ' + str(change_record['after']), '- 総合Severityは ' + change_record['overall_severity_before'] + ' → ' + change_record['overall_severity_after'] + '。', '', '個別の終了コード・stderr全文・SHA-256観測値・入力改変・実行前後の資材一覧は各ケース配下へ保存。', '', '正本・Wiki・Excel・公開環境は今回変更しない。追加調査・改善・再試行・Sprint 3完了判定は行わない。']
        (OUT / 'RESULT.md').write_text('\n'.join(lines) + '\n')
    print(json.dumps({'status': state['status'], 'exit_code': exit_code, 'cases': state['cases'], 'protected_files_unchanged': state.get('protected_files_unchanged'), 'attribute_change': change_record}, ensure_ascii=False, indent=2), flush=True)
    return exit_code

if __name__ == '__main__':
    raise SystemExit(main())
