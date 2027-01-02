"""Sprint 6 CLI結合試験。所有者が実行し、失敗時もresults/sprint6へ証跡を残す。

実Trivy試験にはTrivy 0.77.0とstrace 6.8が必要。導入・DB取得は行わない。
模擬CLI試験は実Trivyのタイムアウト・JSON出力品質の評価ではない。
"""
from contextlib import contextmanager
from datetime import datetime, timezone
import hashlib
import ipaddress
import json
import os
from pathlib import Path
import platform
import re
import shlex
import shutil
import subprocess
import sys
import unittest
import uuid


ROOT = Path(__file__).resolve().parents[1]


def stamp():
    return datetime.now(timezone.utc).isoformat()


def save(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')


def digest(path):
    with path.open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()


# コピーした既存スクリプトを__main__として実行する。製品コードは書き換えない。
DRIVER = r"""
import json, os, runpy, socket, subprocess, sys
from pathlib import Path
from unittest.mock import patch
script = Path(__file__).parent / 'scripts/run_sprint1.py'
event = Path(__file__).parent / 'exception-observed.json'
scenario = os.environ['S6_SCENARIO']
if scenario == 'database':
    # straceが実際にネットワークsyscallを記録できるか確認するローカル対照。
    # UDP connectのみで送信しない。物理遮断・外部通信の対照ではない。
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as control:
        control.connect(('127.0.0.1', 9))
if scenario == 'timeout':
    real_run = subprocess.run
    def limited_run(*args, **kwargs):
        command = args[0] if args else kwargs['args']
        if command[0] == 'trivy' and 'fs' in command:
            original_timeout = kwargs.get('timeout')
            kwargs['timeout'] = 1.0
            try:
                return real_run(*args, **kwargs)
            except subprocess.TimeoutExpired as exc:
                def text(value):
                    return value.decode('utf-8', errors='replace') if isinstance(value, bytes) else value
                event.write_text(json.dumps({
                    'exception': type(exc).__name__, 'configured_timeout': original_timeout,
                    'test_timeout': exc.timeout, 'stdout': text(exc.stdout),
                    'stderr': text(exc.stderr), 'cli_exit_code': None,
                    'note': 'テスト側で観測した例外情報。既存CLIログへ保存された情報ではない。'
                }, ensure_ascii=False, indent=2), encoding='utf-8')
                raise
        return real_run(*args, **kwargs)
    with patch('subprocess.run', side_effect=limited_run):
        runpy.run_path(str(script), run_name='__main__')
else:
    if scenario == 'malformed':
        def observe(frame, kind, arg):
            if (kind == 'exception' and frame.f_code.co_name == 'read_json'
                    and Path(frame.f_code.co_filename) == script
                    and isinstance(arg[1], json.JSONDecodeError)):
                exc = arg[1]
                event.write_text(json.dumps({
                    'exception': type(exc).__name__, 'function': frame.f_code.co_name,
                    'file': frame.f_code.co_filename, 'message': str(exc),
                    'line': exc.lineno, 'column': exc.colno
                }, ensure_ascii=False, indent=2), encoding='utf-8')
            return observe
        sys.settrace(observe)
    runpy.run_path(str(script), run_name='__main__')
"""

MOCK_CLI = r"""
import os, sys, time
from pathlib import Path
if '--version' in sys.argv:
    print('Version: MOCK (not Trivy)')
    raise SystemExit(0)
if 'fs' not in sys.argv:
    raise SystemExit('Unexpected mock command')
if os.environ['S6_SCENARIO'] == 'timeout':
    print('mock partial stdout', flush=True)
    print('mock partial stderr', file=sys.stderr, flush=True)
    time.sleep(30)
else:
    Path(sys.argv[sys.argv.index('--output') + 1]).write_text('{not-json', encoding='utf-8')
    print('mock wrote malformed SBOM', flush=True)
    print('mock CLI stderr retained', file=sys.stderr, flush=True)
"""


class Sprint6CLITests(unittest.TestCase):
    @contextmanager
    def case(self, case_id, scenario):
        parent = ROOT / 'results/sprint6'
        for path in (ROOT / 'results', parent):
            if path.is_symlink():
                self.fail('証跡保存先のシンボリックリンクは使用しません')
        run = parent / (case_id + '-' + datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S.%fZ')
                        + '-' + uuid.uuid4().hex[:12])
        run.mkdir(parents=True, exist_ok=False)
        work = run / 'workspace'
        record = {'case_id': case_id, 'scenario': scenario, 'started_at': stamp(),
                  'python': sys.version, 'platform': platform.platform(), 'commands': [],
                  'formal_judgement': '所有者レビュー待ち',
                  'limitations': ['物理遮断の検証ではない。既存管理正本へ判定を登録しない。',
                                  '原本保全ハッシュは既存実装・入力・管理正本・既定DBの対象ファイルに限定。']}
        protected = [ROOT / 'scripts/run_sprint1.py', ROOT / 'samples/python/requirements.txt',
                     ROOT / 'management/poc/achernar.json',
                     ROOT / '.cache/trivy/db/trivy.db', ROOT / '.cache/trivy/db/metadata.json']
        def snapshot():
            return {str(p.relative_to(ROOT)): digest(p) if p.is_file() else None for p in protected}
        before = snapshot()
        ctx = {'run': run, 'work': work, 'record': record}
        try:
            (work / 'scripts').mkdir(parents=True)
            (work / 'samples/python').mkdir(parents=True)
            shutil.copyfile(ROOT / 'scripts/run_sprint1.py', work / 'scripts/run_sprint1.py')
            shutil.copyfile(ROOT / 'samples/python/requirements.txt', work / 'samples/python/requirements.txt')
            shutil.copyfile(__file__, run / 'test_sprint6_cli.py')
            shutil.copyfile(ROOT / 'AEGIS_SPRINT6_PLAN.md', run / 'AEGIS_SPRINT6_PLAN.md')
            for name in ['.cache/trivy', 'home', 'tmp', 'config', 'bin']:
                (work / name).mkdir(parents=True, exist_ok=True)
            (work / 'driver.py').write_text(DRIVER, encoding='utf-8')
            env = {k: v for k, v in os.environ.items()
                   if not k.upper().startswith('TRIVY_') and k.upper() not in {
                       'VIRTUAL_ENV', 'CONDA_PREFIX', 'HTTP_PROXY', 'HTTPS_PROXY', 'ALL_PROXY', 'NO_PROXY'}}
            env.update(HOME=str(work / 'home'), XDG_CACHE_HOME=str(work / '.cache'),
                       XDG_CONFIG_HOME=str(work / 'config'), TMPDIR=str(work / 'tmp'),
                       S6_SCENARIO=scenario, PYTHONDONTWRITEBYTECODE='1')
            ctx['env'] = env
            yield ctx
            self.assertEqual(digest(work / 'scripts/run_sprint1.py'), before['scripts/run_sprint1.py'])
            self.assertEqual(snapshot(), before, '保護した既存ファイルが変化しました')
            record['test_outcome'] = 'passed'
        except BaseException as exc:
            record.update(test_outcome='failed', failure_type=type(exc).__name__, failure=str(exc))
            raise
        finally:
            record['finished_at'] = stamp()
            record['protected_before'] = before
            record['protected_after'] = snapshot()
            record['protected_unchanged'] = record['protected_before'] == record['protected_after']
            save(run / 'test-result.json', record)
            files = sorted(p for p in run.rglob('*') if p.is_file() and p.name != 'sha256sums.txt')
            (run / 'sha256sums.txt').write_text(''.join(
                f'{digest(p)}  {p.relative_to(run).as_posix()}\n' for p in files), encoding='utf-8')
            print(f'{case_id} 証跡: {run}', flush=True)

    def execute(self, ctx, label, command):
        entry = {'label': label, 'argv': command, 'command': shlex.join(command),
                 'cwd': str(ctx['work']), 'started_at': stamp()}
        ctx['record']['commands'].append(entry)
        try:
            result = subprocess.run(command, cwd=ctx['work'], env=ctx['env'],
                                    capture_output=True, text=True, timeout=1200)
            entry.update(exit_code=result.returncode, finished_at=stamp())
            (ctx['run'] / (label + '.stdout.log')).write_text(result.stdout, encoding='utf-8')
            (ctx['run'] / (label + '.stderr.log')).write_text(result.stderr, encoding='utf-8')
            return result
        except subprocess.TimeoutExpired as exc:
            entry.update(error='test harness timeout', finished_at=stamp())
            for name, value in [('stdout', exc.stdout), ('stderr', exc.stderr)]:
                if isinstance(value, bytes):
                    value = value.decode('utf-8', errors='replace')
                (ctx['run'] / (label + '.' + name + '.log')).write_text(value or '', encoding='utf-8')
            self.fail('結合試験ハーネスがタイムアウトしました（製品側の期待タイムアウトとは別）')

    def failure_outputs(self, ctx, result, count):
        self.assertEqual(result.returncode, 1, '上位終了コード')
        outputs = list((ctx['work'] / 'results/sprint1').glob('*'))
        self.assertEqual(len(outputs), 1)
        out = outputs[0]
        self.assertFalse((out / 'summary.json').exists())
        self.assertTrue((out / 'commands.json').is_file())
        commands = json.loads((out / 'commands.json').read_text(encoding='utf-8'))
        self.assertEqual(len(commands), count)
        ctx['record']['product_output'] = str(out.relative_to(ctx['run']))
        return out, commands

    def mock(self, ctx):
        cli = ctx['work'] / 'bin/trivy'
        cli.write_text('#!' + sys.executable + '\n' + MOCK_CLI, encoding='utf-8')
        cli.chmod(0o700)
        ctx['env']['PATH'] = str(cli.parent) + os.pathsep + ctx['env'].get('PATH', '')

    def test_tp_a_05_04_001_empty_database(self):
        with self.case('TP-A-05-04-001', 'database') as ctx:
            ctx['record']['network_observation'] = {'status': '未確認'}
            trivy, strace = shutil.which('trivy'), shutil.which('strace')
            self.assertIsNotNone(trivy, '実Trivyがありません。導入しません')
            self.assertIsNotNone(strace, '通信観測不能：straceがありません。抑止成功にしません')
            ctx['env']['PATH'] = str(Path(trivy).parent) + os.pathsep + ctx['env'].get('PATH', '')
            cache = ctx['work'] / '.cache/trivy'
            self.assertEqual(list(cache.iterdir()), [])
            version = self.execute(ctx, 'trivy-version',
                                   [trivy, '--config', '', '--cache-dir', str(cache), '--version'])
            self.assertEqual(version.returncode, 0)
            self.assertRegex(version.stdout, r'(?m)^Version:\s*0\.77\.0\s*$')
            observer = self.execute(ctx, 'strace-version', [strace, '--version'])
            self.assertEqual(observer.returncode, 0)
            self.assertRegex(observer.stdout + observer.stderr, r'(?i)version\s+6\.8(?:\s|$)')
            self.assertEqual(list(cache.iterdir()), [], '事前確認後も空キャッシュであること')
            trace = ctx['run'] / 'network.strace'
            result = self.execute(ctx, 'offline', [strace, '-f', '-e', 'trace=network', '-s', '1024',
                                  '-o', str(trace), sys.executable, str(ctx['work'] / 'driver.py'),
                                  '--mode', 'offline'])
            self.assertTrue(trace.is_file(), '通信観測不能：ログがありません')
            observation = {'status': '未確認', 'local': [], 'external_attempts': [], 'unclassified': []}
            for line in trace.read_text(encoding='utf-8', errors='replace').splitlines():
                if not re.search(r'\b(?:connect|sendto|sendmsg|sendmmsg)\(', line):
                    continue
                addresses = re.findall(r'inet_addr\("([^"]+)"\)', line)
                addresses += re.findall(r'inet_pton\(AF_INET6,\s*"([^"]+)"', line)
                if addresses:
                    try:
                        local = all(ipaddress.ip_address(a).is_loopback for a in addresses)
                    except ValueError:
                        observation['unclassified'].append(line)
                        continue
                    observation['local' if local else 'external_attempts'].append(line)
                elif any(family in line for family in ['AF_UNIX', 'AF_NETLINK', 'AF_UNSPEC']):
                    observation['local'].append(line)
                else:
                    observation['unclassified'].append(line)
            control = any('127.0.0.1' in line and 'htons(9)' in line for line in observation['local'])
            observable = control and not observation['unclassified'] and not re.search(
                r'(?i)strace:|ptrace|operation not permitted|detached', result.stderr)
            observation.update(status='観測可能' if observable else '観測不能・判定保留',
                               local_control_observed=control,
                               limitation='未対応の宛先表現は判定保留。AF_UNSPECは切断、AF_UNIX/NETLINKはローカル。物理遮断ではない。')
            ctx['record']['network_observation'] = observation
            save(ctx['run'] / 'network-observation.json', observation)
            self.assertTrue(observable, '通信観測不能を自動取得抑止成功として扱いません')
            out, commands = self.failure_outputs(ctx, result, 3)
            self.assertEqual(commands[-1]['exit_code'], 1)
            self.assertTrue(all(c['exit_code'] == 0 for c in commands[:-1]))
            self.assertIn('sbom', shlex.split(commands[-1]['command']))
            self.assertRegex((out / 'scan.stderr.log').read_text(encoding='utf-8'),
                             r'(?is)(?:first\s+run|database|\bdb\b).*(?:skip|download|missing|not\s+exist|error|unable)')
            for command in commands[1:]:
                argv = shlex.split(command['command'])
                for flag in ['--offline-scan', '--skip-db-update', '--skip-java-db-update']:
                    self.assertIn(flag, argv)
            self.assertFalse((cache / 'db/trivy.db').exists())
            self.assertFalse(observation['external_attempts'], '失敗した接続も外部通信試行として扱います')
            ctx['record']['limitations'].append('既定DBのハッシュ確認は読取りのみ。他キャッシュ全体の不変・物理遮断・一般的な通信抑止は保証しない。')

    def test_tp_a_05_04_002_timeout(self):
        with self.case('TP-A-05-04-002', 'timeout') as ctx:
            self.mock(ctx)
            result = self.execute(ctx, 'timeout', [sys.executable, str(ctx['work'] / 'driver.py'),
                                                 '--mode', 'offline'])
            out, commands = self.failure_outputs(ctx, result, 2)
            event = json.loads((ctx['work'] / 'exception-observed.json').read_text(encoding='utf-8'))
            self.assertEqual(event['exception'], 'TimeoutExpired')
            self.assertEqual(event['configured_timeout'], 360)
            self.assertEqual(event['test_timeout'], 1.0)
            self.assertEqual(commands[-1]['error'], 'timeout after 360 seconds')
            self.assertNotIn('exit_code', commands[-1])
            self.assertIn('タイムアウト', result.stderr)
            argv = shlex.split(commands[-1]['command'])
            self.assertEqual(argv[argv.index('--timeout') + 1], '5m')
            self.assertFalse((out / 'generate.stdout.log').exists())
            self.assertFalse((out / 'generate.stderr.log').exists())
            ctx['record']['limitations'].append(
                '模擬CLI・テスト時1秒。実Trivyの5分試験ではない。製品errorの360秒表記は既存値。'
                'TimeoutExpiredではgenerateのstdout/stderrログとCLI終了コードが保存されない。'
                '例外の部分出力はテスト側sidecarに保存し、製品による保存と区別する。')

    def test_tp_a_05_04_003_malformed_json(self):
        with self.case('TP-A-05-04-003', 'malformed') as ctx:
            self.mock(ctx)
            result = self.execute(ctx, 'malformed', [sys.executable, str(ctx['work'] / 'driver.py'),
                                                   '--mode', 'offline'])
            out, commands = self.failure_outputs(ctx, result, 2)
            event = json.loads((ctx['work'] / 'exception-observed.json').read_text(encoding='utf-8'))
            self.assertEqual(event['exception'], 'JSONDecodeError')
            self.assertEqual(event['function'], 'read_json')
            self.assertEqual(Path(event['file']), ctx['work'] / 'scripts/run_sprint1.py')
            self.assertIn(event['message'], result.stderr)
            self.assertEqual((out / 'sbom.cdx.json').read_text(encoding='utf-8'), '{not-json')
            self.assertTrue(all(c['exit_code'] == 0 and 'error' not in c for c in commands))
            self.assertIn('mock wrote malformed SBOM', (out / 'generate.stdout.log').read_text(encoding='utf-8'))
            self.assertIn('mock CLI stderr retained', (out / 'generate.stderr.log').read_text(encoding='utf-8'))
            self.assertTrue((out / 'version.stdout.log').is_file())
            self.assertTrue((out / 'version.stderr.log').is_file())
            ctx['record']['limitations'].append(
                'JSONDecodeErrorは既存read_jsonの例外イベントを観測。パーサーを置き換えていない。'
                'commands.jsonのerrorには解析失敗が保存されず、上位stderrとテスト側sidecarが根拠となる。')


if __name__ == '__main__':
    unittest.main()
