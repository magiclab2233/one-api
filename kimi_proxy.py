from flask import Flask, request, jsonify
import requests

app = Flask(__name__)
TARGET = "https://api.kimi.com/coding"

@app.route('/<path:path>', methods=['GET', 'POST', 'PUT', 'DELETE', 'OPTIONS'])
def proxy(path):
    url = f"{TARGET}/{path}"
    headers = {'User-Agent': 'Claude Code/0.1.0'}
    for k, v in request.headers:
        if k.lower() not in ['host', 'content-length', 'connection', 'user-agent']:
            headers[k] = v

    resp = requests.request(
        method=request.method,
        url=url,
        headers=headers,
        data=request.get_data(),
        timeout=30
    )

    try:
        body = resp.json()
    except:
        body = {"_raw": resp.text}

    body["_proxy_debug"] = {"url": url, "status": resp.status_code, "req_headers": dict(headers)}
    return jsonify(body), resp.status_code

if __name__ == '__main__':
    print("代理已启动: http://127.0.0.1:5001 ->", TARGET)
    app.run(host='127.0.0.1', port=5001, threaded=True)
