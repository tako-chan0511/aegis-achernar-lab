#!/usr/bin/env python3
"""Sprint 5: isolated loopback compatibility smoke tests."""
import argparse, datetime, hashlib, json, os, pathlib, subprocess, sys, tarfile, tempfile, threading, venv, ssl
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
VERSIONS = ('1.26.17', '1.26.18', '1.26.19')
ROOT = pathlib.Path(__file__).resolve().parent
WHEELS = ROOT / '.cache' / 'sprint5-compat-wheels'

def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

def worker(version):
    import urllib3
    from urllib3.exceptions import ReadTimeoutError
    import time
    class Handler(BaseHTTPRequestHandler):
        def log_message(self, *args): pass
        def do_GET(self):
            if self.path == '/slow': time.sleep(0.5)
            self.send_response(404 if self.path == '/missing' else 200)
            self.send_header('X-Aegis', 'compat')
            self.end_headers()
            try: self.wfile.write(b'aegis-ok')
            except (BrokenPipeError, ConnectionResetError): pass
    server = ThreadingHTTPServer(('127.0.0.1', 0), Handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    base = f'http://{server.server_address[0]}:{server.server_port}'
    pool = urllib3.PoolManager(retries=False, timeout=2.0)
    results = []
    def check(id, fn):
        try:
            actual = fn(); results.append({'id':id,'pass':actual is True,'actual':actual})
        except Exception as e: results.append({'id':id,'pass':False,'error':repr(e)})
    try:
        check('C01', lambda: urllib3.__version__ == version)
        response = pool.request('GET', base+'/ok')
        check('C02', lambda: response.status == 200)
        check('C03', lambda: response.data == b'aegis-ok')
        check('C04', lambda: response.headers.get('X-Aegis') == 'compat')
        check('C05', lambda: pool.request('GET', base+'/missing').status == 404)
        def timeout():
            try: pool.request('GET', base+'/slow', timeout=urllib3.Timeout(connect=1, read=0.1), retries=False)
            except ReadTimeoutError: return True
            return False
        check('C06', timeout)
    finally:
        pool.clear(); server.shutdown(); server.server_close()
    print(json.dumps({'version':version,'actual_version':urllib3.__version__,'python':sys.version,'openssl':ssl.OPENSSL_VERSION,'tests':results}))
    return 0 if all(r['pass'] for r in results) else 1

def main():
    p=argparse.ArgumentParser(); g=p.add_mutually_exclusive_group(required=True); g.add_argument('--prepare',action='store_true'); g.add_argument('--run',action='store_true'); g.add_argument('--worker',choices=VERSIONS); a=p.parse_args()
    if a.worker: return worker(a.worker)
    env={k:v for k,v in os.environ.items() if not k.startswith(('PIP_','PYTHON'))}; env['PIP_CONFIG_FILE']=os.devnull
    if a.prepare:
        WHEELS.mkdir(parents=True,exist_ok=True)
        with tempfile.TemporaryDirectory() as d:
            venv.EnvBuilder(with_pip=True).create(d); py=pathlib.Path(d)/'bin/python'
            for version in VERSIONS:
                subprocess.run([str(py),'-m','pip','--disable-pip-version-check','download','--index-url','https://pypi.org/simple','--no-deps','--only-binary=:all:','--dest',str(WHEELS),f'urllib3=={version}'],check=True,env=env)
        print('Wheel preparation complete:', WHEELS); return 0
    wheels={v:list(WHEELS.glob(f'urllib3-{v}-*.whl')) for v in VERSIONS}
    if any(len(x)!=1 for x in wheels.values()): raise SystemExit('Exactly one wheel per version required; run --prepare first.')
    stamp=datetime.datetime.now(datetime.timezone.utc).strftime('S5-COMPAT-%Y%m%dT%H%M%S%fZ'); out=ROOT/'results'/'sprint5-compat'/stamp; out.mkdir(parents=True)
    import shutil
    shutil.copy2(__file__,out/'sprint5_compat.py')
    records=[]
    for version in VERSIONS:
        wheel=wheels[version][0]; rec={'version':version,'wheel':wheel.name,'sha256':sha(wheel)}
        try:
            with tempfile.TemporaryDirectory() as d:
                venv.EnvBuilder(with_pip=True).create(d); py=pathlib.Path(d)/'bin/python'
                install=subprocess.run([str(py),'-m','pip','--disable-pip-version-check','install','--no-index','--no-deps',str(wheel)],env=env,capture_output=True,text=True,timeout=120)
                (out/f'{version}-install.log').write_text(install.stdout+install.stderr); install.check_returncode()
                run=subprocess.run([str(py),'-I','-B',str(pathlib.Path(__file__).resolve()),'--worker',version],env=env,capture_output=True,text=True,timeout=30)
                (out/f'{version}-stdout.log').write_text(run.stdout); (out/f'{version}-stderr.log').write_text(run.stderr)
                rec.update(json.loads(run.stdout)); rec['exit_code']=run.returncode
        except Exception as e: rec['error']=repr(e)
        records.append(rec)
    passed=sum(t['pass'] for r in records for t in r.get('tests',[])); total=sum(len(r.get('tests',[])) for r in records)
    summary={'passed':passed,'expected':18,'executed':total,'status':'PASS' if passed==total==18 and all(r.get('exit_code')==0 for r in records) else 'NOT_PASS','records':records,'scope':'loopback HTTP smoke tests only; no TLS or application compatibility claim'}
    (out/'summary.json').write_text(json.dumps(summary,indent=2)); (out/'checksums.json').write_text(json.dumps({p.name:sha(p) for p in out.iterdir()},indent=2))
    archive=pathlib.Path('${TMP_ROOT}')/(stamp+'.tar.gz')
    with tarfile.open(archive,'x:gz') as t: t.add(out,arcname=stamp)
    print(json.dumps({'status':summary['status'],'passed':passed,'executed':total,'expected':18,'archive':str(archive),'archive_sha256':sha(archive)},indent=2)); return 0 if summary['status']=='PASS' else 1
if __name__=='__main__': sys.exit(main())
