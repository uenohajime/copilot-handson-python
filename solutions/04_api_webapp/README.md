# タスク管理 Web アプリケーション

FastAPI と HTML/JavaScript を使用したシンプルなタスク管理アプリ

## 機能

- タスクの CRUD 操作（作成、読み取り、更新、削除）
- 優先度管理（低、中、高）
- フィルタリング（すべて、未完了、完了済み）
- レスポンシブデザイン

## インストール

```bash
pip install -r requirements.txt
```

## 実行

```bash
cd app
uvicorn main:app --reload
```

ブラウザで http://localhost:8000 を開く

## ファイル構成

- `app/main.py` - FastAPI アプリケーション
- `app/tasks.py` - タスクデータ管理
- `frontend/templates/index.html` - HTML テンプレート
- `frontend/static/css/style.css` - スタイルシート
- `frontend/static/js/app.js` - JavaScript コード
