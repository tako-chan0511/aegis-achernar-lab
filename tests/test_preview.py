from http.server import ThreadingHTTPServer
from pathlib import Path
import tempfile
import threading
import unittest
from urllib.error import HTTPError
from urllib.request import urlopen

from scripts.preview_docs import make_handler


class PreviewTests(unittest.TestCase):
    def test_rebuilt_assets_are_available_without_server_restart(self):
        # HTMLの参照先がビルドで変わる、今回の表示崩れの再現条件。
        with tempfile.TemporaryDirectory() as directory:
            site = Path(directory)
            (site / 'assets').mkdir()
            (site / 'assets/old.css').write_text('body{color:red}')
            server = ThreadingHTTPServer(('127.0.0.1', 0), make_handler(site, '/wiki/'))
            worker = threading.Thread(target=server.serve_forever, daemon=True)
            worker.start()
            origin = f'http://127.0.0.1:{server.server_port}'
            try:
                with urlopen(origin + '/wiki/assets/old.css') as response:
                    self.assertEqual(response.headers['Content-Type'], 'text/css')
                    self.assertEqual(response.headers['Cache-Control'], 'no-store')
                (site / 'assets/old.css').unlink()
                (site / 'assets/new.css').write_text('body{color:blue}')
                (site / 'assets/new.js').write_text('export default 1')
                for name, mime in [('new.css', 'text/css'), ('new.js', 'text/javascript')]:
                    with urlopen(origin + '/wiki/assets/' + name) as response:
                        self.assertEqual(response.headers['Content-Type'], mime)
                        self.assertEqual(response.status, 200)
                for path in ['/assets/new.css', '/wiki/assets/old.css', '/wiki/../hidden', '/wiki/']:
                    with self.subTest(path=path), self.assertRaises(HTTPError) as error:
                        urlopen(origin + path)
                    self.assertEqual(error.exception.code, 404)
            finally:
                server.shutdown()
                server.server_close()
                worker.join()
