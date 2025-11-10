# 演習4: GitHub Copilot でフルスタック Web アプリケーションを構築

## 目標

- Copilot を使用してバックエンド API とフロントエンドを統合した Web アプリケーションを構築する
- プロンプトの作成技術を習得する
- シンプルなフルスタックアプリケーションを開発する
- フロントエンドとバックエンドの連携を理解する

## 所要時間

45分

## 前提条件

- Python と FastAPI の基礎知識
- HTML/CSS/JavaScript の基本的な理解
- REST API の概念理解

## 演習内容

### タスク1: プロジェクト構造の作成

以下のプロンプトを Copilot に入力：

```
FastAPI と HTML/JavaScript を使用したシンプルなタスク管理 Web アプリケーションを作成してください。

プロジェクト構造：
- app/main.py - メインアプリケーション（API エンドポイント、静的ファイル提供）
- app/tasks.py - タスクデータとビジネスロジック（メモリ内でデータ管理）
- frontend/
  - static/
    - css/style.css - スタイルシート
    - js/app.js - JavaScript コード
  - templates/
    - index.html - メインページ

機能要件：
- タスクの CRUD 操作（メモリ内のリストで管理）
- リアルタイム UI 更新
- レスポンシブデザイン
- エラーハンドリング

注意：
- データベースは使用せず、メモリ内のリスト（Python の list）でデータを管理
- 認証機能は不要
- シンプルな構造を保つ
```

### タスク2: バックエンド API の実装

#### 2.1 タスクデータ構造の定義

Copilot に以下を依頼：

```
app/tasks.py を作成してください。

タスクデータ構造（Python の辞書）：
- id: int - タスクID（自動採番）
- title: str - タスクのタイトル
- description: str - タスクの説明
- completed: bool - 完了フラグ（デフォルト: False）
- priority: str - 優先度（"low", "medium", "high"）
- created_at: str - 作成日時

メモリ内でタスクを管理するグローバル変数：
tasks = []  # タスクのリスト
next_id = 1  # 次のタスクID

ヘルパー関数：
- get_all_tasks() -> list: すべてのタスクを返す
- get_task_by_id(task_id: int) -> dict | None: 指定IDのタスクを返す
- create_task(task_data: dict) -> dict: 新しいタスクを作成
- update_task(task_id: int, task_data: dict) -> dict | None: タスクを更新
- delete_task(task_id: int) -> bool: タスクを削除
```

#### 2.2 API エンドポイントの実装

Copilot に以下のエンドポイントを実装させてください：

```
app/main.py に以下の API エンドポイントを作成してください：

**タスクエンドポイント**:
- GET /api/tasks - すべてのタスクを取得
  - クエリパラメータ: completed (オプション) - true/false でフィルタリング
- GET /api/tasks/{task_id} - 特定のタスクを取得
- POST /api/tasks - 新しいタスクを作成
  - リクエストボディ: {"title": str, "description": str, "priority": str}
- PUT /api/tasks/{task_id} - タスクを更新
  - リクエストボディ: {"title": str, "description": str, "priority": str, "completed": bool}
- DELETE /api/tasks/{task_id} - タスクを削除
- PATCH /api/tasks/{task_id}/complete - タスクの完了状態を切り替え

Pydantic モデル（BaseModel）を使ってリクエスト/レスポンスの型を定義してください。
```

#### 2.3 静的ファイルとテンプレートの提供

Copilot に以下を依頼：

```
app/main.py に以下を追加してください：

1. 静的ファイル（CSS, JavaScript）の提供設定
   app.mount("/static", StaticFiles(directory="frontend/static"), name="static")

2. HTMLテンプレートの設定
   templates = Jinja2Templates(directory="frontend/templates")

3. ルートパス（/）へのアクセスで index.html を返すエンドポイント
   @app.get("/")
   async def read_root(request: Request):
       return templates.TemplateResponse("index.html", {"request": request})
```

### タスク3: フロントエンドの実装

#### 3.1 メインページ（タスク管理画面）の作成

Copilot に以下を依頼：

```
frontend/templates/index.html を作成してください。以下を含めてください：

UI コンポーネント：
- ヘッダー（アプリ名）
- タスク追加フォーム（タイトル、説明、優先度）
- タスクリスト表示エリア
  - 各タスクカード（タイトル、説明、優先度、期限、完了チェックボックス、削除ボタン）
  - フィルター機能（全て、未完了、完了済み）
  - 優先度による色分け表示
- レスポンシブデザイン

デザイン：
- モダンな UI（カードレイアウト）
- 適切な余白とフォント
- ホバーエフェクト
- スムーズなアニメーション
```

#### 3.2 JavaScript ロジックの実装

Copilot に以下を依頼：

```
frontend/static/js/app.js を作成してください。以下の機能を実装：

1. タスク操作
   - タスク一覧の取得と表示
   - 新しいタスクの作成
   - タスクの完了/未完了の切り替え
   - タスクの削除
   - タスクのフィルタリング（全て、未完了、完了済み）

3. UI 更新
   - 操作後の自動更新
   - ローディングインジケーター
   - エラーメッセージの表示
   - 成功メッセージの表示

4. ユーティリティ関数
   - fetch API のラッパー関数
   - 日付フォーマット関数
   - DOM 操作のヘルパー関数
```

#### 3.3 スタイルシートの作成

Copilot に以下を依頼：

```
frontend/static/css/style.css を作成してください。以下を含めてください：

1. グローバルスタイル
   - リセット CSS
   - カラーパレット定義（CSS変数）
   - フォント設定

2. レイアウト
   - コンテナ、グリッド、フレックスボックス
   - レスポンシブブレークポイント

3. コンポーネントスタイル
   - ボタン（プライマリ、セカンダリ、危険）
   - フォーム要素
   - タスクカード
   - モーダル
   - アラート/通知

4. アニメーション
   - フェードイン
   - スライドイン
   - ホバーエフェクト

5. ユーティリティクラス
   - マージン、パディング
   - テキスト配置
   - 表示/非表示
```

### タスク4: エラーハンドリングとバリデーション

#### 4.1 バックエンドのエラーハンドリング

Copilot に以下を依頼：

```
app/main.py に以下のエラーハンドリングを実装してください：

- 404 Not Found - タスクが見つからない場合
  HTTPException(status_code=404, detail="Task not found")

- 422 Unprocessable Entity - リクエストのバリデーションエラー
  （Pydantic が自動的に処理）

- 500 Internal Server Error - 予期しないエラー
  try-except でキャッチして適切なエラーレスポンスを返す

JSON 形式で統一されたエラーレスポンス：
{"detail": "エラーメッセージ"}
```

#### 4.2 フロントエンドのエラーハンドリング

```
app.js でエラーハンドリングを実装してください：

- API エラーの捕捉と表示
  - fetch の .catch() でエラーをキャッチ
  - レスポンスの status をチェック
  
- ユーザーフレンドリーなエラーメッセージ
  - 404: 「タスクが見つかりません」
  - 500: 「サーバーエラーが発生しました」
  - ネットワークエラー: 「接続できません」
  
- エラー表示方法
  - アラートまたはトースト通知
  - エラーメッセージ用の div 要素に表示
```

### タスク5: アプリケーションの起動とテスト

#### 5.1 必要なパッケージのインストール

```bash
# requirements.txt を作成（Copilot に依頼）
# 必要なパッケージ:
# - fastapi
# - uvicorn[standard]
# - python-multipart
# - jinja2

# インストール
pip install -r requirements.txt
```

#### 5.2 アプリケーションの起動

```bash
# アプリケーションを起動
uvicorn app.main:app --reload

# ブラウザで開く
# http://localhost:8000
```

#### 5.3 機能テスト

以下の操作を実際に試してください：

1. **タスク管理**
   - 新しいタスクを追加（優先度を選択）
   - タスクリストに表示されることを確認
   - タスクを完了としてマーク
   - タスクを削除

3. **フィルタリング**
   - 「全て」「未完了」「完了済み」でフィルター
   - 各フィルターで正しく表示されることを確認

4. **UI/UX**
   - レスポンシブデザインの確認（ブラウザのサイズを変更）
   - アニメーションの動作確認
   - エラーメッセージの表示確認

### タスク6: 追加機能の実装（オプション）

Copilot に以下の機能追加を依頼してください：

#### 6.1 期限日の追加

```
タスクに期限日（due_date）フィールドを追加してください：
- タスクデータ構造に due_date: str を追加
- タスク追加フォームに日付入力フィールドを追加
- タスクカードに期限日を表示
- 期限が近い（3日以内）タスクを赤色で強調表示
```

#### 6.2 検索機能

```
タスクのタイトルと説明で検索できる機能を追加してください。
- 検索バーを UI に追加
- リアルタイム検索（入力しながらフィルター）
- バックエンドに検索エンドポイントを追加
```

#### 6.2 タスクの並び替え

```
タスクを以下の条件で並び替えられる機能を追加：
- 作成日時
- 期限日
- 優先度
- タイトル（アルファベット順）

ドロップダウンメニューで選択できるようにしてください。
```

#### 6.3 タスクの編集

```
既存のタスクを編集できる機能を追加：
- 編集ボタンをタスクカードに追加
- モーダルダイアログで編集フォームを表示
- PUT エンドポイントで更新
```

#### 6.4 ダークモード

```
ダークモード切り替え機能を追加：
- ヘッダーにトグルスイッチを追加
- CSS でダークモードのスタイルを定義
- localStorage に設定を保存
```

### タスク7: テストの作成

#### 7.1 バックエンドのテスト

Copilot に以下を依頼：

```
pytest と httpx を使用して、API の統合テストを作成してください。
すべてのエンドポイントをテストし、正常系と異常系の両方をカバーしてください。

tests/
  - test_auth.py - 認証のテスト
  - test_tasks.py - タスク操作のテスト
  - conftest.py - テスト設定とフィクスチャ
```

#### 7.2 フロントエンドのテスト（オプション）

```
Playwright を使用してE2Eテストを作成してください：
- ログインフロー
- タスクの作成、完了、削除
- フィルタリング機能
```

## チェックリスト

演習を完了するために、以下を確認してください：

### バックエンド
- [ ] プロジェクト構造が適切に作成されている
- [ ] タスクデータ構造が定義されている（メモリ内のリスト）
- [ ] すべての API エンドポイントが実装されている
- [ ] エラーハンドリングが適切に実装されている
- [ ] 静的ファイルとテンプレートが提供されている

### フロントエンド
- [ ] メインページ（タスク管理画面）が実装されている
- [ ] タスクの CRUD 操作が UI から実行できる
- [ ] レスポンシブデザインが実装されている
- [ ] エラーメッセージが適切に表示される
- [ ] UI/UX が使いやすい

### 統合
- [ ] フロントエンドとバックエンドが正しく連携している
- [ ] すべての機能がブラウザから実行できる
- [ ] ページのリロード後もデータが保持される（メモリ内）

## ヒント

### プロンプトの書き方
- **段階的に依頼**: バックエンド → フロントエンド → 統合の順で進める
- **具体的に指定**: UI のレイアウトやデザインを詳細に説明
- **シンプルに保つ**: 複雑な機能は避け、基本的な CRUD 操作に集中

### 開発のコツ
- **API を先に完成**: バックエンドを先に実装してテスト
- **段階的な UI 構築**: 基本的な HTML → スタイル → JavaScript の順
- **ブラウザの開発者ツール**: ネットワークタブでAPI通信を確認
- **シンプルなデータ構造**: 最初はメモリ内のリストで十分

### デバッグ
- **バックエンド**: FastAPI の自動ドキュメント (`/docs`) で API をテスト
- **フロントエンド**: ブラウザのコンソールでエラーを確認
- **データ確認**: `/api/tasks` にアクセスして現在のタスクを確認

## 拡張アイデア

さらに学習を深めたい場合は、以下の機能を追加してみてください：

### レベル1（初級）
- [ ] タスクに色を設定する機能
- [ ] タスクの統計情報を表示（完了率、合計数など）
- [ ] ローカルストレージへのデータ保存（ページリロード後も保持）

### レベル2（中級）
- [ ] タスクのドラッグ&ドロップで並び替え
- [ ] タスクのカテゴリ分類
- [ ] フィルタリング機能の拡張（優先度別、日付範囲）
- [ ] タスクのエクスポート/インポート機能（JSON形式）

### レベル3（上級）
- [ ] データベース統合（SQLite または PostgreSQL）
- [ ] ユーザー認証機能の追加
- [ ] タスクの共有機能
- [ ] WebSocket によるリアルタイム更新
- [ ] プログレッシブ Web アプリ（PWA）化

## 参考資料

### ドキュメント
- [FastAPI 公式ドキュメント](https://fastapi.tiangolo.com/)
- [Pydantic ドキュメント](https://docs.pydantic.dev/)
- [MDN Web Docs](https://developer.mozilla.org/)
- [Fetch API](https://developer.mozilla.org/ja/docs/Web/API/Fetch_API)

### 参考リンク
- 参考ドキュメント: [Develop API WebApp using Copilot](https://markharrison.io/lab-github-copilot/dev-api)
- 解答例: `../../solutions/04_api_webapp/`

### CSS フレームワーク（オプション）
- [Tailwind CSS](https://tailwindcss.com/)
- [Bootstrap](https://getbootstrap.com/)
- [Material Design](https://material.io/)

## トラブルシューティング

### CORS エラーが発生する

**問題**: フロントエンドから API にアクセスできない

**解決策**: FastAPI に CORS ミドルウェアを追加

```python
from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # 本番環境では具体的なオリジンを指定
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
```

### 静的ファイルが読み込まれない

**問題**: CSS や JavaScript が 404 エラー

**解決策**: FastAPI の静的ファイル設定を確認

```python
from fastapi.staticfiles import StaticFiles

app.mount("/static", StaticFiles(directory="frontend/static"), name="static")
```

### タスクデータが保持されない

**問題**: サーバー再起動後にタスクが消える

**理由**: メモリ内のリストでデータを管理しているため（設計通り）

**解決策**（オプション）: ローカルストレージに保存するか、データベースを導入

## 次のステップ

この演習を完了したら、以下に進んでください：

1. **演習5**: Infrastructure as Code - アプリケーションのデプロイ
2. **データベース統合**: SQLite や PostgreSQL でデータを永続化
3. **認証機能の追加**: ユーザー管理と JWT 認証の実装
4. **演習6**: MCP 統合 - 追加機能の実装
