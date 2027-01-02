#!/usr/bin/env python3
"""WSL上のビルド結果を既存Windows Chromeで検査する（追加依存なし）。"""
import argparse
import functools
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
import html
import json
from pathlib import Path
import re
import subprocess
import threading

ROOT = Path(__file__).resolve().parents[1]
HARNESS = r'''<!doctype html><meta charset="utf-8">
<style>html,body{margin:0;width:100%;height:100%;overflow:hidden}iframe{border:0;width:100%;height:100%}</style>
<iframe id="site"></iframe><pre id="result" hidden>pending</pre>
<script>
const frame=document.querySelector('iframe');
const page=new URL(location.href).searchParams.get('page') || '/';
const width=Number(new URL(location.href).searchParams.get('width'));
frame.style.width=width+'px';
const results={page,checks:{},errors:[]};
const waitFor=async(fn,label)=>{for(let i=0;i<250;i++){if(fn())return;await new Promise(r=>setTimeout(r,40))}throw Error('timeout: '+label)};
frame.addEventListener('load', async()=>{
 try{
  await waitFor(()=>frame.contentDocument.querySelector('#app')?.__vue_app__,'Vue hydration');
  const doc=frame.contentDocument;
  results.checks.viewportApplied=frame.clientWidth===width;
  results.actualFrameWidth=frame.clientWidth;
  results.checks.hydrated=true;
  results.checks.noPageOverflow=doc.documentElement.scrollWidth<=frame.clientWidth+1;
  results.checks.pageContent=Boolean(doc.querySelector('h1'));
  results.checks.searchButton=Boolean(doc.querySelector('button.DocSearch'));
  if(page.includes('sprint1-trivy')){
   results.checks.tables=doc.querySelectorAll('.vp-doc table').length>0;
   results.checks.codeBlocks=doc.querySelectorAll('.vp-doc pre').length>0;
  }
  if(frame.clientWidth<768){
   const menu=doc.querySelector('.VPLocalNav button.menu');
   if(menu){menu.click();await waitFor(()=>doc.querySelector('.VPSidebar.open'),'mobile sidebar');results.checks.mobileMenu=true;menu.click();}
   else if(page!=='/aegis-achernar-lab/')throw Error('mobile menu missing');
  } else if(page!=='/aegis-achernar-lab/')results.checks.sidebar=Boolean(doc.querySelector('.VPSidebar'));
  doc.querySelector('button.DocSearch').click();
  await waitFor(()=>doc.querySelector('#localsearch-input'),'search dialog');
  const input=doc.querySelector('#localsearch-input');
  results.search={};
  for(const term of ['SBOM','脆弱性']){
   input.value='';input.dispatchEvent(new frame.contentWindow.Event('input',{bubbles:true}));
   await new Promise(r=>setTimeout(r,250));
   input.value=term;input.dispatchEvent(new frame.contentWindow.Event('input',{bubbles:true}));
   await waitFor(()=>doc.querySelectorAll('.VPLocalSearchBox a.result').length>0,'search '+term);
   await new Promise(r=>setTimeout(r,300));
   results.search[term]=Array.from(doc.querySelectorAll('.VPLocalSearchBox a.result')).map(a=>a.getAttribute('href'));
  }
  const first=doc.querySelector('.VPLocalSearchBox a.result');
  const target=new URL(first.href);
  first.click();
  await waitFor(()=>frame.contentWindow.location.pathname===target.pathname && !doc.querySelector('#localsearch-input'),'search navigation');
  results.checks.searchNavigation=true;
  // スクリーンショットには検査対象ページを残す。
  await new Promise(resolve=>{frame.addEventListener('load',resolve,{once:true});frame.src=page;});
  await waitFor(()=>frame.contentDocument.querySelector('#app')?.__vue_app__,'final hydration');
 }catch(error){results.errors.push(String(error));}
 results.ok=results.errors.length===0 && Object.values(results.checks).every(Boolean);
 document.querySelector('#result').textContent=JSON.stringify(results);
}, {once:true});
frame.src=page;
</script>'''


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--browser', default='CHROME_EXECUTABLE')
    parser.add_argument('--port', type=int, default=4180)
    args = parser.parse_args()
    out = ROOT / 'results/docs-site'
    images = ROOT / '.cache/docs-ui'
    out.mkdir(parents=True, exist_ok=True)
    images.mkdir(parents=True, exist_ok=True)
    if not Path(args.browser).is_file():
        parser.error('既存Windows Chromeがありません。ブラウザーの導入は事前相談してください。')
    if not (ROOT / 'site/index.html').is_file():
        parser.error('先にnpm run docs:buildを実行してください。')

    class Handler(SimpleHTTPRequestHandler):
        def do_GET(self):
            if self.path.startswith('/__docs_check__'):
                body = HARNESS.encode()
                self.send_response(200)
                self.send_header('Content-Type', 'text/html; charset=utf-8')
                self.send_header('Content-Length', str(len(body)))
                self.end_headers()
                self.wfile.write(body)
            else:
                if not self.path.startswith('/aegis-achernar-lab/'):
                    self.send_error(404)
                    return
                self.path=self.path[len('/aegis-achernar-lab'):]
                super().do_GET()

        def log_message(self, *args):
            pass

    server = ThreadingHTTPServer(('127.0.0.1', args.port), functools.partial(Handler, directory=str(ROOT / 'site')))
    threading.Thread(target=server.serve_forever, daemon=True).start()
    cases = [('desktop-home', '/aegis-achernar-lab/', 1440, 1000),
             ('desktop-verification', '/aegis-achernar-lab/docs/verification/sprint1-trivy.html', 1440, 1000),
             ('mobile-verification', '/aegis-achernar-lab/docs/verification/sprint1-trivy.html', 390, 844)]
    report = []
    try:
        for name, page, width, height in cases:
            profile = images / f'profile-{name}'
            profile.mkdir(exist_ok=True)
            windows = lambda path: subprocess.check_output(['wslpath', '-w', str(path)], text=True).strip()
            command = [args.browser, '--headless=new', '--disable-gpu', '--no-first-run',
                       '--no-default-browser-check', '--disable-background-networking',
                       '--disable-extensions', '--disable-sync', '--hide-scrollbars', '--force-device-scale-factor=1',
                       f'--user-data-dir={windows(profile)}', '--virtual-time-budget=30000',
                       f'--window-size={width},{height}', f'--screenshot={windows(images / (name + ".png"))}',
                       '--dump-dom', f'http://{server.server_address[0]}:{args.port}/__docs_check__?page={page}&width={width}']
            result = subprocess.run(command, capture_output=True, text=True, errors='replace', timeout=90)
            (images / f'{name}.stderr.log').write_text(result.stderr)
            (images / f'{name}.dom.html').write_text(result.stdout)
            match = re.search(r'<pre id="result"[^>]*>(.*?)</pre>', result.stdout, re.S)
            try:
                data = json.loads(html.unescape(match[1])) if match else {'ok': False, 'errors': ['result missing']}
            except json.JSONDecodeError:
                data = {'ok': False, 'errors': ['browser check did not complete']}
            data.update(case=name, exit_code=result.returncode, viewport=[width, height],
                        screenshot=str((images / f'{name}.png').relative_to(ROOT)))
            report.append(data)
            print(json.dumps(data, ensure_ascii=False), flush=True)
    finally:
        server.shutdown()
        (out / 'browser-check.json').write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n')
    if not all(case['ok'] and case['exit_code'] == 0 for case in report):
        raise SystemExit(1)


if __name__ == '__main__':
    main()
