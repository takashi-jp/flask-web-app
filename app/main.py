import os
from flask import Flask, jsonify, request


app = Flask(__name__)


@app.get("/")
def index():
    client_ip = request.headers.get("X-Forwarded-For", request.remote_addr)
    service = os.environ.get("K_SERVICE", "local")
    revision = os.environ.get("K_REVISION", "dev")
    project = os.environ.get("GOOGLE_CLOUD_PROJECT", "local")

    html = f"""
    <!doctype html>
    <html lang="ja">
    <head>
        <meta charset="utf-8">
        <meta name="viewport" content="width=device-width, initial-scale=1">
        <title>Flask on Cloud Run</title>
        <style>
            body {{ font-family: system-ui, -apple-system, Segoe UI, Roboto, Helvetica, Arial, sans-serif; margin: 40px; color: #222; }}
            .card {{ max-width: 720px; padding: 24px; border: 1px solid #e5e7eb; border-radius: 12px; box-shadow: 0 2px 10px rgba(0,0,0,0.04); }}
            h1 {{ margin-top: 0; font-size: 28px; }}
            code {{ background: #f3f4f6; padding: 2px 6px; border-radius: 6px; }}
            .meta {{ margin-top: 16px; color: #555; font-size: 14px; }}
            .meta div {{ margin: 4px 0; }}
            .links a {{ display: inline-block; margin-right: 12px; }}
        </style>
    </head>
    <body>
        <div class="card">
            <h1>✅ Flask アプリが動作しています</h1>
            <p>このアプリは Docker でコンテナ化され、Cloud Run での実行に対応しています。</p>
            <div class="links">
                <a href="/healthz">/healthz</a>
                <a href="/api/ping">/api/ping</a>
            </div>
            <div class="meta">
                <div><strong>Project:</strong> <code>{project}</code></div>
                <div><strong>Service:</strong> <code>{service}</code></div>
                <div><strong>Revision:</strong> <code>{revision}</code></div>
                <div><strong>Client IP:</strong> <code>{client_ip}</code></div>
            </div>
        </div>
    </body>
    </html>
    """
    return html, 200, {"Content-Type": "text/html; charset=utf-8"}


@app.get("/healthz")
def healthz():
    return jsonify({"status": "ok"})


@app.get("/api/ping")
def api_ping():
    return jsonify({"message": "pong"})


if __name__ == "__main__":
    # Local development only. Cloud Run will invoke gunicorn via Dockerfile CMD.
    port = int(os.environ.get("PORT", 8080))
    app.run(host="0.0.0.0", port=port, debug=True)


