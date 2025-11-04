from app import app

with app.test_client() as c:
    resp = c.get('/')
    print('Status:', resp.status_code)
    print(resp.data.decode('utf-8'))
