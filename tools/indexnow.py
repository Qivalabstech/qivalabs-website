"""Tell Bing and the other IndexNow search engines which pages changed in the last commit.

Run by .github/workflows/build-site.yml after a push to main. Google does not
use IndexNow; it reads sitemap.xml instead.
"""
import json, pathlib, subprocess, sys, urllib.request
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from site_urls import changed_urls, key

urls = changed_urls()
if not urls:
    print('No page changes to submit'); sys.exit()
body = {'host': 'www.qivalabs.com', 'key': key(), 'keyLocation': 'https://www.qivalabs.com/%s.txt' % key(), 'urlList': urls}
req = urllib.request.Request('https://api.indexnow.org/indexnow', json.dumps(body).encode(), {'Content-Type': 'application/json; charset=utf-8'})
try:
    print('Submitted', len(urls), 'pages, status', urllib.request.urlopen(req, timeout=30).status)
except Exception as e:  # never fail the build because a search engine was unavailable
    print('IndexNow submission failed:', e)
