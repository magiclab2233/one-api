import requests

url = 'http://127.0.0.1:5001/v1/chat/completions'
headers = {
    'Authorization': 'Bearer test',
    'Content-Type': 'application/json'
}
body = '{"model":"kimi-for-coding","messages":[{"role":"user","content":"hi"}]}'
resp = requests.post(url, headers=headers, data=body, timeout=10)
print('Status:', resp.status_code)
print('Body:', resp.text[:200])
