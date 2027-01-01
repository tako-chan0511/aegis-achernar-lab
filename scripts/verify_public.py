"""Allowlistと生成物の内容を検査する。標準ライブラリのみ。"""
import argparse
import hashlib
import html
import json
from pathlib import Path, PurePosixPath
import re
import sys
import zipfile
import xml.etree.ElementTree as ET
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
BLOCKED_PARTS = {'.git', '.aws', '.ssh', '.codex', '.agents', '.exchange', '.cache', 'private', 'reviews'}
TEXT_EXTENSIONS = {'.md', '.json', '.py', '.mjs', '.js', '.css', '.html', '.txt', '.xml'}
SECRET_PATTERNS = {
    'cloud_access_key': r'\b(?:AKIA|ASIA)[A-Z0-9]{16}\b',
    'repository_token': r'\b(?:gh[pousr]_[A-Za-z0-9_]{20,}|github_pat_[A-Za-z0-9_]{20,})\b',
    'service_key': r'\bsk-(?:proj-|svcacct-)?[A-Za-z0-9_-]{20,}\b',
    'private_key': r'-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----',
    'jwt': r'\beyJ[A-Za-z0-9_-]{8,}\.[A-Za-z0-9_-]{8,}\.[A-Za-z0-9_-]{8,}\b',
    'credential_url': r'https?://[^\s/:<>"\']+:[^\s/@<>"\']+@',
    'machine_path': r'(?:/(?:home|Users)/|/mnt/[a-z]/|[A-Z]:\\(?:Users|Windows)\\)',
    'machine_name': r'\bDESKTOP-[A-Za-z0-9-]+\b',
    'private_ip': r'\b(?:10\.(?:\d{1,3}\.){2}\d{1,3}|192\.168\.\d{1,3}\.\d{1,3})\b',
}


def safe_relative(value):
    if not isinstance(value, str) or not value or '\\' in value or re.match(r'^[A-Za-z]:', value) or any(char in value for char in '*?[]{}'):
        raise ValueError('Invalid relative path')
    path = PurePosixPath(value)
    if path.is_absolute() or any(part in {'', '.', '..'} for part in value.split('/')):
        raise ValueError('Invalid relative path')
    if any(part in BLOCKED_PARTS for part in path.parts):
        raise ValueError('Forbidden path')
    return path


def checked_file(root, relative):
    path = root
    for part in safe_relative(relative).parts:
        path = path / part
        if path.is_symlink():
            raise ValueError('Symbolic link is not permitted')
    if not path.is_file():
        raise ValueError('Missing regular file')
    return path


def normalized_text(text):
    text = re.sub(r'\\u([0-9a-fA-F]{4})', lambda match: chr(int(match[1], 16)), text)
    return html.unescape(unquote(text))


def scan_text(text):
    normalized = normalized_text(text)
    return [name for name, pattern in SECRET_PATTERNS.items() if re.search(pattern, normalized)]


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()



# Owner-approved decorative image only.
# Other binary images remain unsupported.
def scan_achernar_jpeg(path):
    if path.name != 'achernar.jpg':
        raise ValueError('Unapproved JPEG image')

    data = path.read_bytes()

    if not data.startswith(bytes.fromhex('ffd8')):
        raise ValueError('Invalid JPEG header')

    if not data.endswith(bytes.fromhex('ffd9')):
        raise ValueError('Invalid JPEG ending')

    if hashlib.sha256(data).hexdigest() != 'f3a7ad812839b025fd03c41d8f45a5a31ae47db81a25e07353d8f7ad44542b4b':
        raise ValueError('Unapproved JPEG content')

    return []


def scan_file(path):
    if path.suffix.lower() in {'.jpg', '.jpeg'}:
        return scan_achernar_jpeg(path)
    if path.suffix != '.xlsx':
        return scan_text(path.read_text())
    # 圧縮バイト列だけでは判定しない。非表示列を含む全セル・全XMLを検査する。
    expected = {'[Content_Types].xml', '_rels/.rels', 'xl/_rels/workbook.xml.rels',
                'xl/workbook.xml', 'xl/styles.xml',
                *{f'xl/worksheets/sheet{i}.xml' for i in range(1, 4)}}
    findings = []
    with zipfile.ZipFile(path) as archive:
        if set(archive.namelist()) != expected or len(archive.infolist()) != len(expected):
            raise ValueError('Unexpected workbook member or metadata')
        for member in archive.infolist():
            if member.file_size > 10_000_000:
                raise ValueError('Oversized workbook member')
            text = archive.read(member).decode('utf-8')
            findings.extend(scan_text(text))
            for element in ET.fromstring(text).iter():
                if element.tag.rsplit('}', 1)[-1] in {'f', 'externalLink', 'hyperlink'} or element.get('TargetMode') == 'External':
                    raise ValueError('Active or external workbook content')
    return sorted(set(findings))


def source_inventory(root):
    text = checked_file(root, 'PUBLIC_FILES.json').read_text()
    if scan_text(text):
        raise ValueError('Sensitive text in inventory')
    data = json.loads(text)
    expected = {'PUBLIC_FILES.json'}
    for entry in data['files']:
        name = entry['path']
        if name in expected:
            raise ValueError('Duplicate allowlist path')
        expected.add(name)
        file = checked_file(root, name)
        if digest(file) != entry['sha256']:
            raise ValueError('Allowlist content mismatch')
        if scan_file(file):
            raise ValueError('Sensitive text found in source')
    actual = set()
    for file in root.rglob('*'):
        name = file.relative_to(root).as_posix()
        # これらはローカル実行時だけの依存関係・ビルド出力。輸出処理は一切コピーしない。
        if name.startswith(('.git/', 'node_modules/', 'site/', 'docs/.vitepress/cache/', 'docs/.vitepress/.temp/')):
            continue
        if name == 'node_modules':
            continue
        if file.is_symlink():
            raise ValueError('Unexpected symbolic link')
        if file.is_file():
            actual.add(name)
    if actual != expected:
        raise ValueError('Unlisted or missing source files')
    return data


def verify_site(root, inventory):
    site = root / 'site'
    if not site.is_dir():
        raise ValueError('Build the site first')
    static = {entry['site_path']: entry['sha256'] for entry in inventory['files'] if entry.get('site_path')}
    pages = {'404.html'}
    for entry in inventory['files']:
        name = entry['path']
        if name.endswith('.md') and not name.startswith(('docs/.', 'results/sprint1/')) and name not in {'results/sprint4/official/trivy-0.77.0/python.md', 'results/sprint4/official/trivy-0.77.0/nodejs.md'}:
            pages.add(name.removesuffix('.md') + '.html')
    count = 0
    hashes = {}
    for file in site.rglob('*'):
        if file.is_symlink():
            raise ValueError('Symbolic link in site')
        if not file.is_file():
            continue
        name = file.relative_to(site).as_posix()
        safe_relative(name)
        allowed = name in pages or name in {'hashmap.json', 'vp-icons.css'} or name in static
        allowed |= name.startswith('assets/') and file.suffix in {'.js', '.css'}
        if not allowed:
            raise ValueError('Unexpected site asset')
        if name in static and digest(file) != static[name]:
            raise ValueError('Static asset differs from approved source')
        if scan_file(file):
            raise ValueError('Sensitive text found in built asset')
        hashes['site/' + name] = digest(file)
        count += 1
    if not all((site / name).is_file() for name in pages | set(static)):
        raise ValueError('Required site asset missing')
    if 'site_files' in inventory:
        expected = {entry['path']: entry['sha256'] for entry in inventory['site_files']}
        if expected != hashes:
            raise ValueError('Sealed site inventory mismatch')
    return count


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--seal-site', action='store_true', help='検査に成功した当該ビルドの資産ハッシュを記録する')
    parser.add_argument('--require-approval', action='store_true', help='所有者の公開承認も必須条件にする')
    args = parser.parse_args()
    inventory = source_inventory(ROOT)
    if args.require_approval and inventory.get('publication_approved') is not True:
        raise ValueError('Owner approval for this public inventory is required')
    if args.seal_site:
        # ソースの固定ハッシュは緩和しない。今回のビルド出力を全件検査してから資産一覧だけを更新する。
        unsealed = {key: value for key, value in inventory.items() if key != 'site_files'}
        verify_site(ROOT, unsealed)
        inventory['site_files'] = [{'path': 'site/' + file.relative_to(ROOT / 'site').as_posix(),
                                    'sha256': digest(file)}
                                   for file in sorted((ROOT / 'site').rglob('*')) if file.is_file()]
        (ROOT / 'PUBLIC_FILES.json').write_text(json.dumps(inventory, ensure_ascii=False, indent=2) + '\n')
    count = verify_site(ROOT, inventory)
    print(f'Public checks OK: {len(inventory["files"])} allowlisted source files; {count} site assets')


if __name__ == '__main__':
    try:
        main()
    except (ValueError, KeyError, OSError) as error:
        print(f'Public checks FAILED: {error}', file=sys.stderr)
        sys.exit(1)
