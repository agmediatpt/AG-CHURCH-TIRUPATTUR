from app import app
import re

with app.test_client() as client:
    r = client.get('/')
    print('GET /', r.status_code)
    m = re.search(r'name="csrf_token" value="([^"]+)"', r.data.decode())
    print('csrf', bool(m))
    token = m.group(1) if m else None
    data = {'username': 'admin', 'password': 'admin123', 'csrf_token': token}
    r2 = client.post('/login', data=data, follow_redirects=False)
    print('POST /login', r2.status_code, r2.headers.get('Location'))
    print(r2.data.decode()[:1000])
