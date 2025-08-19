## Flask on Docker (Cloud Run ready)

このリポジトリは、Flask アプリを Docker コンテナとして実行し、Google Cloud Run でデプロイできる最小構成のサンプルです。

### ローカル実行 (Python)

前提: Python 3.12+

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
export PORT=8080
python app/main.py
# http://localhost:8080 を開く
```

### ローカル実行 (Docker)

前提: Docker Desktop

```bash
docker build -t flask-cloudrun-sample:latest .
docker run --rm -p 8080:8080 -e PORT=8080 flask-cloudrun-sample:latest
# http://localhost:8080 を開く
```

### 提供エンドポイント

- `/` HTML レスポンス
- `/healthz` ヘルスチェック用 JSON
- `/api/ping` シンプルな JSON API

### Cloud Run へのデプロイ

前提: `gcloud` CLI がセットアップ済み、プロジェクト選択済み、Artifact Registry/Cloud Run 有効化済み。

```bash
PROJECT_ID="<YOUR_GCP_PROJECT_ID>"
REGION="asia-northeast1"      # 任意リージョン
SERVICE_NAME="flask-cloudrun-sample"
IMAGE="${REGION}-docker.pkg.dev/${PROJECT_ID}/cloud-run-source-deploy/${SERVICE_NAME}:latest"

# Artifact Registry に push 可能なリポジトリを作成（初回のみ）
gcloud artifacts repositories create cloud-run-source-deploy \
  --repository-format=docker \
  --location=${REGION} \
  --description="Cloud Run sample repo" || true

# ビルド & プッシュ
gcloud builds submit --tag ${IMAGE}

# デプロイ（未認証アクセス許可を付与する例）
gcloud run deploy ${SERVICE_NAME} \
  --image ${IMAGE} \
  --platform managed \
  --region ${REGION} \
  --allow-unauthenticated \
  --port 8080

# 公開URLの取得
gcloud run services describe ${SERVICE_NAME} --region ${REGION} --format 'value(status.url)'
```

Cloud Run ではコンテナは `$PORT` で待ち受ける必要があります。本リポジトリの `Dockerfile` はシェル形式の CMD を使い、`$PORT` を解決して Gunicorn を起動します。


