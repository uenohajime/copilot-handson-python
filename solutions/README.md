# GitHub Copilot 上級ハンズオンラボ - サンプル回答集

このディレクトリには、各演習のサンプル回答が含まれています。

## 📚 演習別サンプル回答

### [演習01: Code Completion を使った Python 関数の作成](./01_getting_started/)
**ファイル**: `calculator.py`

基本的な四則演算関数を実装したサンプルです。
- 型ヒント付き
- docstring 付き
- エラーハンドリング（ゼロ除算）

### [演習02: Copilot Edits でのリファクタリング](./02_copilot_edits/)
**ファイル**: `refactored_code.py`, `test_calculator.py`

レガシーコードをリファクタリングしたサンプルです。
- PEP 8 準拠
- 包括的なエラーハンドリング
- pytest によるユニットテスト

### [演習03: Agent モードで TODO アプリ作成](./03_agent_mode/)
**ファイル**: `main.py`, `todo_app/models.py`, `todo_app/storage.py`, `todo_app/cli.py`

複数ファイルにまたがる TODO 管理アプリケーションです。
- データモデル（Priority 付き）
- JSON ストレージ
- CLI インターフェース

### [演習04: フルスタック Web アプリケーション](./04_api_webapp/)
**ファイル**: `app/main.py`, `app/tasks.py`, `frontend/`

FastAPI と HTML/JavaScript を使用したタスク管理アプリです。
- REST API（CRUD 操作）
- レスポンシブな UI
- フィルタリング機能

### [演習05: Infrastructure as Code](./05_infrastructure_as_code/)
**ファイル**: `terraform/`, `bicep/`

Azure リソースをデプロイする IaC スクリプトです。
- Terraform による VM とネットワーク構築
- Bicep による App Service 環境構築

### [演習06: Playwright MCP サーバー統合](./06_mcp_integration/)
**ファイル**: `app.py`

Playwright MCP サーバーのテスト用 Web アプリケーションです。
- FastAPI による簡単な Web ページ
- スクリーンショット取得のデモ

### [演習07: GitHub Web での Copilot 使用](./07_github_web/)
**ファイル**: `buggy_calculator.py`, `README.md`

PR レビューの練習用サンプルコードです。
- 意図的なバグを含むコード
- Copilot によるレビュー練習

### [演習08: カスタムモデルの設定](./08_custom_models/)
**ファイル**: `cost_calculator.py`, `team-copilot-config.json`

モデル選択とコスト管理のツールです。
- モデル別コスト計算
- チーム設定のサンプル

### [演習09: Advanced Agent Mode](./09_advanced_agent_mode/)
**ファイル**: `ARCHITECTURE.md`, `README.md`

エンタープライズアプリケーション開発のガイドです。
- クリーンアーキテクチャ
- マルチテナント設計
- セキュリティとパフォーマンス

### [演習10: Copilot Plan の活用](./10_copilot_plan/)
**ファイル**: `plan_examples.md`, `README.md`

計画駆動開発のサンプルです。
- Plan 作成の例
- ステップ管理のコマンド
- ベストプラクティス

### [演習11: Copilot Instructions](./11_copilot_instructions/)
**ファイル**: `copilot-instructions-example.md`, `README.md`

カスタム指示のサンプルです。
- コーディング規約
- セキュリティ要件
- Good/Bad のコード例

### [演習12: GitHub MCP Server](./12_github_mcp_server/)
**ファイル**: `usage_examples.md`, `README.md`

Issue 管理の自動化サンプルです。
- Issue 作成のプロンプト例
- 検索とフィルタリング
- ラベル管理

## 🚀 使い方

各演習のサンプル回答は、対応する演習ディレクトリの README.md から参照できます。

```
exercises/XX_exercise_name/README.md
└── 解答例: ../../solutions/XX_exercise_name/
```

## 📝 注意事項

- サンプル回答は学習の参考用です
- 独自の実装を試すことで、より深い学習ができます
- Copilot を使用して、これらのサンプルをベースに改善することもできます

## 🧪 テスト方法

### 演習01: 計算機

```bash
cd solutions/01_getting_started
python calculator.py
```

### 演習03: TODO アプリ

```bash
cd solutions/03_agent_mode
python main.py add "タスク1" high
python main.py list
```

### 演習04: Web アプリ

```bash
cd solutions/04_api_webapp
pip install -r requirements.txt
cd app
uvicorn main:app --reload
# ブラウザで http://localhost:8000 を開く
```

### 演習06: MCP 統合

```bash
cd solutions/06_mcp_integration
pip install fastapi uvicorn
python app.py
# ブラウザで http://localhost:8000 を開く
```

## 💡 ヒント

これらのサンプル回答を参照しながら、以下の点に注目してください：

1. **コードの構造**: ファイルの分割、モジュール化の方法
2. **エラーハンドリング**: 適切な例外処理の実装
3. **ドキュメント**: docstring、コメント、README の書き方
4. **テスト**: ユニットテストの書き方
5. **ベストプラクティス**: 型ヒント、命名規則、セキュリティ

## 🎯 次のステップ

サンプル回答を確認したら：

1. 自分で実装してみる
2. Copilot を使って改善する
3. 追加機能を実装する
4. テストを追加する
5. ドキュメントを充実させる

Happy Coding with GitHub Copilot! 🚀
