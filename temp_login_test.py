import urllib.request
import urllib.parse
import http.cookiejar
import re

cj = http.cookiejar.CookieJar()
opener = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(cj))
opener.addheaders = [('User-Agent', 'Python')]

html = opener.open('http://127.0.0.1:5000/').read().decode()
print('home status ok')
m = re.search(r'name="csrf_token" value="([^"]+)"', html)
print('csrf found', bool(m))
if m:
    token = m.group(1)
else:
    token = ''
    print('csrf token missing')

post_data = urllib.parse.urlencode({
    'username': 'admin',
    'password': 'admin123',
    'role': 'ADMIN',
    'csrf_token': token,
}).encode()
resp = opener.open('http://127.0.0.1:5000/login', data=post_data)
print('login status', resp.getcode())
text = resp.read(2000).decode(errors='ignore')
print('response body start:')
print(text)
