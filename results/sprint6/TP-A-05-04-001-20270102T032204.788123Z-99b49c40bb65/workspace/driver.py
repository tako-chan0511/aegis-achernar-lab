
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
