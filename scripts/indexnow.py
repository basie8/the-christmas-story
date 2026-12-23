#!/usr/bin/env python3
"""Tell IndexNow (Bing, Yandex, Seznam, Naver) the page changed. Same approach as aurum-site."""
import json, urllib.request
HOST, KEY = 'the-christmas-story.pages.dev', '6d2223eeca82b22328ad8aa834e40435'
body = json.dumps({'host': HOST, 'key': KEY, 'keyLocation': f'https://{HOST}/{KEY}.txt', 'urlList': [f'https://{HOST}/']}).encode()
req = urllib.request.Request('https://api.indexnow.org/indexnow', body, {'Content-Type': 'application/json; charset=utf-8'})
try:
    print('IndexNow:', urllib.request.urlopen(req, timeout=20).status)
except Exception as e:
    print('IndexNow failed:', e, getattr(e, 'read', lambda: b'')()[:300])
