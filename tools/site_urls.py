"""Which live URLs a commit range changed. Usage: BASE_SHA in the environment, else the previous commit."""
import os, pathlib, re, subprocess

ROOT = pathlib.Path(__file__).resolve().parent.parent

def key():
    return re.search(r"INDEXNOW_KEY = '([0-9a-f]+)'", (ROOT / 'tools' / 'site.py').read_text()).group(1)

def changed_urls():
    base = os.environ.get('BASE_SHA') or 'HEAD^'
    files = subprocess.run(['git', 'diff', '--name-only', base, 'HEAD', '--', '*.html'], cwd=ROOT, capture_output=True, text=True).stdout.split()
    live = set(re.findall(r'<loc>(.*?)</loc>', (ROOT / 'sitemap.xml').read_text()))
    urls = []
    for f in files:
        u = 'https://www.qivalabs.com/' + re.sub(r'(^|/)index$', '', f[:-5])
        if u in live: urls.append(u)
    return urls
