"""ビルド済みWikiをループバック限定で配信する。資産一覧はキャッシュしない。"""
import argparse
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
import json
from pathlib import Path
from urllib.parse import unquote, urlsplit


def make_handler(site, base):
    site = Path(site).resolve()
    if not base.startswith('/') or not base.endswith('/') or '..' in base:
        raise ValueError('Invalid site base')

    class Handler(SimpleHTTPRequestHandler):
        extensions_map = {**SimpleHTTPRequestHandler.extensions_map,
                          '.js': 'text/javascript', '.mjs': 'text/javascript',
                          '.py': 'text/plain', '.log': 'text/plain', '.toml': 'text/plain', '.lock': 'text/plain'}

        def guess_type(self, path):
            return 'text/plain' if Path(path).name == 'METADATA' else super().guess_type(path)

        def send_head(self):
            pathname = unquote(urlsplit(self.path).path)
            if not pathname.startswith(base):
                self.send_error(404)
                return None
            relative = pathname[len(base):]
            if any(part in {'.', '..'} for part in relative.split('/')) or '\\' in relative:
                self.send_error(404)
                return None
            target = site / relative
            if pathname.endswith('/'):
                target = target / 'index.html'
            elif not target.suffix and not target.is_file():
                target = target.with_suffix('.html')
            if not target.resolve().is_relative_to(site) or not target.is_file():
                self.send_error(404)
                return None
            self.path = '/' + target.relative_to(site).as_posix()
            return super().send_head()

        def end_headers(self):
            # ローカル再生成直後も古いHTML・資産を使わない。公開生成物の設定は変えない。
            self.send_header('Cache-Control', 'no-store')
            self.send_header('X-Content-Type-Options', 'nosniff')
            super().end_headers()

    return partial(Handler, directory=str(site))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--port', type=int, default=4173)
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[1]
    base = json.loads((root / 'PUBLIC_FILES.json').read_text())['base']
    if not (root / 'site/index.html').is_file():
        parser.error('先にnpm run docs:buildを実行してください。')
    with ThreadingHTTPServer(('127.0.0.1', args.port), make_handler(root / 'site', base)) as server:
        print(f'Local Wiki: http://{server.server_address[0]}:{args.port}{base}', flush=True)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass


if __name__ == '__main__':
    main()
