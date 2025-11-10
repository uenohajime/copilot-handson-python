# GitHub Copilot 上級ハンズオンラボ

このハンズオンラボは、開発者がソフトウェア開発ライフサイクル（SDLC）全体を通じて、AI 搭載アシスタントとして GitHub Copilot を実践的に体験できるように設計されています。参加者は、Copilot が機能計画やプロトタイピングから実装、コードレビュー、修復に至るまで、開発者の生産性、コード品質、セキュリティをどのように向上させるかを探求します。

一連の実践的な演習を通じて、参加者は以下を学習します：

- SDLC のすべてのフェーズにおける Copilot の役割を理解する
- Copilot を使用して新機能を計画し、成功基準を定義する
- IDE 内で AI 搭載のコード補完を使用する
- Ask、Edit、Agent モードで Copilot Chat を活用する
- Copilot コーディングエージェントにタスクを委任して開発効率を向上させる
- Copilot コードレビューを使用して大規模なコードレビューを実施する
- Copilot Autofix を使用してセキュリティ脆弱性を検出・修正する
- Model Context Protocol (MCP) サーバーで Copilot の機能を拡張する
- カスタム指示とプロンプトファイルを使用して Copilot のパフォーマンスを最適化する

## ワークショップの詳細

- **所要時間**: 4時間
- **前提条件**: GitHub の基本的な理解
- **対象者**: AI エンジニア、ソフトウェア開発者、ソリューションアーキテクト
- **使用サービス**: GitHub Copilot、VS Code

## 目次

- [事前準備](#事前準備)
- [演習1: GitHub Copilot の Code Completion を使った Python 関数の作成（20分）](#演習1-github-copilot-の-code-completion-を使った-python-関数の作成20分)
- [演習2: リファクタリングと機能強化のための GitHub Copilot Edits の使用（30分）](#演習2-リファクタリングと機能強化のための-github-copilot-edits-の使用30分)
- [演習3: GitHub Copilot Agent モードの基本的な使い方（30分）](#演習3-github-copilot-agent-モードの基本的な使い方30分)
- [演習4: GitHub Copilot で API WebApp を構築（45分）](#演習4-github-copilot-で-api-webapp-を構築45分)
- [演習5: Copilot を使用した Web アプリケーションのコンテナ化（30分）](#演習5-copilot-を使用した-web-アプリケーションのコンテナ化30分)
- [演習6: Playwright MCP サーバーを使った Web スクリーンショット取得（30分）](#演習6-playwright-mcp-サーバーを使った-web-スクリーンショット取得30分)
- [演習7: GitHub Web での GitHub Copilot と Agent モードの使用（30分）](#演習7-github-web-での-github-copilot-と-agent-モードの使用30分)
- [演習8: GitHub Models とカスタムモデルの設定（30分）](#演習8-github-models-とカスタムモデルの設定30分)
- [演習9: Advanced Agent Mode - エンタープライズアプリケーション開発（90分）](#演習9-advanced-agent-mode---エンタープライズアプリケーション開発90分)
- [演習10: GitHub Copilot Plan - 計画駆動開発（60分）](#演習10-github-copilot-plan---計画駆動開発60分)
- [演習11: GitHub Copilot Instructions - カスタム指示による動作制御（45分）](#演習11-github-copilot-instructions---カスタム指示による動作制御45分)
- [演習12: GitHub MCP Server - Issue 管理の自動化（50分）](#演習12-github-mcp-server---issue-管理の自動化50分)


## 事前準備

### 必要なもの

1. **GitHub Copilot のサブスクリプション**
   - GitHub Copilot Individual、Business、または Enterprise
   - [GitHub Copilot の価格プラン](https://github.com/features/copilot#pricing)

2. **Visual Studio Code**
   - [VS Code ダウンロード](https://code.visualstudio.com/)
   - 最新バージョンを推奨

3. **GitHub Copilot 拡張機能**
   - VS Code で Extensions を開く（Ctrl+Shift+X / Cmd+Shift+X）
   - "GitHub Copilot" を検索してインストール
   - "GitHub Copilot Chat" もインストール
   - GitHub アカウントでサインイン

4. **Python 環境**
   - Python 3.8 以上
   - pip パッケージマネージャー

5. **Git**
   - Git クライアント（最新バージョン推奨）

6. **オプション（演習5用）**
   - Azure アカウント（Infrastructure as Code 演習用）
   - Terraform または Azure CLI

### セットアップ

```bash
# リポジトリをクローン
git clone https://github.com/hanemio/copilot-handson-python.git
cd copilot-handson-python

# Python 仮想環境を作成（推奨）
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# 依存パッケージをインストール
pip install -r requirements.txt
```

---

## 演習1: GitHub Copilot の Code Completion を使った Python 関数の作成（20分）

### 学習目標

- GitHub Copilot の Code Completion 機能を理解する
- インラインでのコード補完を体験する
- コメントから関数を生成する方法を学ぶ
- Python で四則演算の関数を作成する

### 演習内容

#### 1.1 Code Completion とは

GitHub Copilot の Code Completion は、コードを書きながらリアルタイムで提案を受ける機能です：

- **インライン補完**: コードを書きながら次の行を提案
- **コメントからの生成**: 日本語コメントからコードを生成
- **コンテキスト認識**: 周囲のコードを理解して適切な提案
- **複数の提案**: 複数の実装オプションから選択

#### 1.2 基本的な使い方

1. **新しい Python ファイルを作成**
   ```bash
   mkdir copilot-calculator
   cd copilot-calculator
   code calculator.py
   ```

2. **コメントから関数を生成**
   - コメントを書く：`# 2つの数値を加算する関数`
   - Enter キーを押す
   - Tab キーで提案を受け入れる

3. **複数の提案を確認**
   - `Alt+]`: 次の提案
   - `Alt+[`: 前の提案
   - `Tab`: 提案を受け入れる
   - `Esc`: 提案を拒否

#### 1.3 実践演習

`exercises/01_getting_started/` ディレクトリで以下を実践：

1. **四則演算関数の作成**
   - 加算、減算、乗算、除算の関数
   - コメントを書いて Copilot に生成させる
   - 型ヒントを含める

2. **メイン処理の追加**
   - `if __name__ == "__main__":` ブロック
   - 各関数のテスト実行

3. **実行と確認**
   ```bash
   python calculator.py
   ```

**参考資料**:
- 演習ファイル: `exercises/01_getting_started/README.md`
- 解答例: `solutions/01_getting_started/calculator.py`

---

## 演習2: リファクタリングと機能強化のための GitHub Copilot Edits の使用（30分）

### 学習目標

- Copilot Edits とは何か、いつ使用するかを理解する
- 複数行およびコンテキストに応じたコードリファクタリングを実行する
- VS Code 内で Copilot Edits を使用して既存のコードベースをリファクタリングする

### 演習内容

#### 2.1 Copilot Edits とは

Copilot Edits は、複数のファイルやコードブロックにまたがる大規模な編集を行うための機能です：

- **複数ファイル編集**: 一度に複数のファイルを変更
- **コンテキスト保持**: 変更の一貫性を保つ
- **インタラクティブなプレビュー**: 変更を確認してから適用

#### 2.2 Copilot Edits の使用方法

1. VS Code で Copilot Chat を開く
2. 編集モードを有効化
3. リファクタリングの指示を与える
4. 提案された変更をレビュー
5. 変更を適用

#### 2.3 リファクタリングシナリオ

**シナリオ1: コードの重複除去**

レガシーコードから重複を削除し、関数を抽出します。

```python
# リファクタリング前のコード例
# exercises/02_copilot_edits/legacy_calculator.py を参照
```

**シナリオ2: 命名規則の統一**

プロジェクト全体で一貫した命名規則を適用します。

**シナリオ3: エラーハンドリングの追加**

すべての関数に適切なエラーハンドリングを追加します。

#### 2.4 実践演習

`exercises/02_copilot_edits/` ディレクトリのコードをリファクタリング：

1. **タスク1**: `legacy_calculator.py` の重複コードを削除
2. **タスク2**: すべての関数に型ヒントを追加
3. **タスク3**: エラーハンドリングとロギングを実装
4. **タスク4**: ドキュメント文字列を追加

**Copilot Edits のプロンプト例**:
```
このファイルをリファクタリングして、重複を削除し、型ヒントを追加し、
エラーハンドリングを改善してください。PEP 8 スタイルガイドに従ってください。
```

**参考資料**:
- 演習ファイル: `exercises/02_copilot_edits/README.md`
- リファクタリング前: `exercises/02_copilot_edits/legacy_calculator.py`
- 解答例: `solutions/02_copilot_edits/refactored_code.py`

---

## 演習3: GitHub Copilot Agent モードの基本的な使い方（30分）

### 学習目標

- GitHub Copilot の Agent モードとは何かを理解する
- Agent モードで複数ファイルにまたがる変更を実施する
- Agent モードを使って効率的にコーディングする方法を学ぶ
- エージェントとの対話的な開発フローを体験する

### 演習内容

#### 3.1 Agent モードとは

GitHub Copilot の Agent モードは、単一のプロンプトから複数のファイルを作成・編集できる強力な機能です。

**通常モードとの違い**:

| 機能 | 通常モード | Agent モード |
|------|----------|-------------|
| ファイル操作 | 単一ファイル | 複数ファイル |
| コンテキスト | 限定的 | プロジェクト全体 |
| 実行方法 | 提案のみ | 自動実行可能 |
| 用途 | 部分的な変更 | 構造的な変更 |

#### 3.2 TODO アプリの作成

`exercises/03_agent_mode/` で Agent モードを使用して、シンプルな TODO 管理アプリケーションを作成します。

**基本機能**:
- TODO の追加、一覧表示、完了マーク、削除
- JSON ファイルでのデータ永続化
- コマンドラインインターフェース
- 型ヒントと docstring

**拡張機能**:
- 優先度管理
- エラーハンドリング
- ユニットテスト
- ドキュメント

#### 3.3 Agent モードの活用

1. **プロジェクト構造の生成**: 複数ファイルとディレクトリを一度に作成
2. **機能追加**: 既存コードに新機能を追加
3. **リファクタリング**: プロジェクト全体の改善
4. **テスト作成**: 包括的なテストスイートの生成
5. **ドキュメント作成**: README や API ドキュメントの自動生成

**参考資料**:
- 演習ファイル: `exercises/03_agent_mode/README.md`
- 解答例: `solutions/03_agent_mode/`

---

## 演習4: GitHub Copilot で API WebApp を構築（45分）

### 学習目標

- Copilot を使用して効率的に API エンドポイントを生成する
- プロンプトの作成技術を習得する
- 実用的な REST API を構築する

### 演習内容

#### 3.1 API 設計

以下の機能を持つ REST API を構築します：

- ユーザー管理（CRUD 操作）
- 認証とトークン管理
- データベース統合
- エラーハンドリング
- API ドキュメント

#### 3.2 プロンプト作成のベストプラクティス

**効果的なプロンプトの例**:

```
FastAPI を使用してユーザー管理 API を作成してください。
以下を含めてください：
- Pydantic モデルによるバリデーション
- SQLAlchemy によるデータベース操作
- JWT 認証
- エラーハンドリングミドルウェア
- OpenAPI ドキュメント
```

#### 3.3 実装手順

1. **プロジェクト構造の作成**
   ```
   api-webapp/
   ├── app/
   │   ├── __init__.py
   │   ├── main.py
   │   ├── models.py
   │   ├── schemas.py
   │   ├── database.py
   │   └── routers/
   │       ├── __init__.py
   │       └── users.py
   ├── requirements.txt
   └── README.md
   ```

2. **データモデルの定義**
   - Copilot に Pydantic スキーマを生成させる
   - SQLAlchemy モデルを作成

3. **API エンドポイントの実装**
   - GET /users - すべてのユーザーを取得
   - GET /users/{id} - 特定のユーザーを取得
   - POST /users - 新しいユーザーを作成
   - PUT /users/{id} - ユーザーを更新
   - DELETE /users/{id} - ユーザーを削除

4. **認証の実装**
   - JWT トークン生成
   - ログインエンドポイント
   - 認証ミドルウェア

#### 3.4 実践演習

`exercises/03_api_webapp/` ディレクトリで作業：

1. Copilot を使用して基本的な FastAPI プロジェクトを生成
2. ユーザー管理エンドポイントを実装
3. データベース接続を設定
4. 認証機能を追加
5. API をテスト

**参考資料**:
- 参考ドキュメント: [Develop API WebApp using Copilot](https://markharrison.io/lab-github-copilot/dev-api)
- 演習ファイル: `exercises/04_api_webapp/README.md`
- 解答例: `solutions/04_api_webapp/`

---

## 演習5: Copilot を使用した Infrastructure as Code（45分）

### 学習目標

- Copilot を使用して Terraform および Bicep スクリプトを生成する
- IaC スクリプトで基本的なクラウドインフラストラクチャをデプロイする
- インフラストラクチャのベストプラクティスを適用する

### 演習内容

#### 5.1 Infrastructure as Code (IaC) とは

IaC は、コードを使用してインフラストラクチャを定義・管理する手法です：

- **再現性**: 環境を一貫して再作成
- **バージョン管理**: インフラストラクチャの変更を追跡
- **自動化**: デプロイを自動化
- **ドキュメント**: インフラストラクチャを自己文書化

#### 5.2 Terraform による IaC

**演習タスク1: Azure リソースの作成**

`exercises/05_infrastructure_as_code/terraform/` で作業：

1. **Terraform スクリプトの生成**

   Copilot にプロンプト：
   ```
   Terraform を使用して Azure に以下を作成してください：
   - Resource Group
   - Virtual Network
   - Subnet
   - Network Security Group
   - Virtual Machine (Ubuntu)
   - Storage Account
   ```

2. **変数と出力の定義**
   - variables.tf
   - outputs.tf
   - terraform.tfvars

3. **デプロイメント**
   ```bash
   terraform init
   terraform plan
   terraform apply
   ```

#### 5.3 Bicep による IaC

**演習タスク2: Bicep スクリプト**

`exercises/05_infrastructure_as_code/bicep/` で作業：

1. **Bicep ファイルの生成**

   Copilot にプロンプト：
   ```
   Bicep を使用して Azure App Service 環境を作成してください：
   - App Service Plan
   - Web App
   - Application Insights
   - Key Vault
   ```

2. **パラメータの設定**
   - main.bicep
   - parameters.json

3. **デプロイメント**
   ```bash
   az deployment group create \
     --resource-group myResourceGroup \
     --template-file main.bicep \
     --parameters parameters.json
   ```

#### 5.4 ベストプラクティス

- **モジュール化**: 再利用可能なモジュールを作成
- **変数の使用**: ハードコードされた値を避ける
- **タグ付け**: リソースに適切なタグを設定
- **セキュリティ**: シークレットを安全に管理
- **ドキュメント**: IaC コードにコメントを追加

**参考資料**:
- 参考ドキュメント: [Infrastructure as Code with GitHub Copilot](https://markharrison.io/lab-github-copilot/infrastructure-as-code)
- 演習ファイル: `exercises/05_infrastructure_as_code/README.md`
- 解答例: `solutions/05_infrastructure_as_code/`

---

## 演習6: Playwright MCP サーバーを使った Web スクリーンショット取得（30分）

### 学習目標

- MCP (Model Context Protocol) とは何か、Copilot とどのように連携するかを理解する
- Playwright MCP サーバーを設定して使用する
- ローカルホストで動作する Web サービスのスクリーンショットを取得する

### 演習内容

#### 6.1 Model Context Protocol (MCP) とは

MCP は、AI モデルに外部ツールやサービスへのアクセスを提供するためのプロトコルです。

**Playwright MCP サーバー**は、ブラウザ自動化機能を Copilot に提供します：
- Web ページのスクリーンショット取得
- ページのナビゲーション
- 要素の検索とインタラクション
- コンテンツの抽出

#### 6.2 ローカル Web サーバーの起動

`exercises/06_mcp_integration/` で FastAPI を使ってテストページを作成：

```python
# app.py
from fastapi import FastAPI
from fastapi.responses import HTMLResponse

app = FastAPI()

@app.get("/", response_class=HTMLResponse)
async def root():
    return """
    <html>
        <head><title>MCP テストページ</title></head>
        <body>
            <h1>🎭 Playwright MCP Demo</h1>
            <p>これは Playwright MCP サーバーのテストページです。</p>
        </body>
    </html>
    """
```

サーバーを起動：
```bash
pip install fastapi uvicorn
python app.py
```

#### 6.3 Playwright MCP サーバーの設定

1. **インストール**
   ```bash
   npm install -g @executeautomation/playwright-mcp-server
   ```

2. **VS Code 設定**
   `mcpServers.json` に追加：
   ```json
   {
     "mcpServers": {
       "playwright": {
         "command": "npx",
         "args": ["-y", "@executeautomation/playwright-mcp-server"]
       }
     }
   }
   ```

#### 6.4 スクリーンショットの取得

Copilot Chat で以下を実行：

```
@playwright localhost:8000 のスクリーンショットを取得してください
```

**高度な操作**:
- 特定の要素のスクリーンショット
- 異なるビューポートサイズ
- 複数ページのテスト
- 自動テストスクリプトの作成

**参考資料**:
- 演習ファイル: `exercises/06_mcp_integration/README.md`
- 解答例: `solutions/06_mcp_integration/`
- [Playwright MCP Server](https://github.com/executeautomation/playwright-mcp-server)

---

## 演習7: GitHub Web での GitHub Copilot と Agent モードの使用（30分）

### 学習目標

- IDE と Web 上の GitHub Agent の違いを理解する
- GitHub Copilot Agent を使用してコードとリポジトリをレビューする
- Copilot に PR のレビューを依頼する

### 演習内容

#### 7.1 GitHub Web 上の Copilot

GitHub.com では、Copilot を以下に使用できます：

- **コードレビュー**: PR の自動レビュー
- **Issue の分析**: Issue の要約と提案
- **ディスカッション**: コミュニティディスカッションの支援
- **リポジトリ分析**: プロジェクト全体の理解

#### 7.2 IDE と Web の違い

| 機能 | IDE (VS Code) | GitHub Web |
|------|--------------|------------|
| コード編集 | 直接編集可能 | レビューのみ |
| リアルタイム補完 | あり | なし |
| PR レビュー | 限定的 | 高度 |
| リポジトリ全体の分析 | 限定的 | 高度 |
| チーム協業 | 個人中心 | チーム中心 |

#### 7.3 PR レビューの実践

1. **GitHub.com でリポジトリを開く**

2. **Pull Request を開く**

3. **Copilot にレビューを依頼**
   - PR の「Files changed」タブを開く
   - Copilot アイコンをクリック
   - 「このPRをレビューしてください」と依頼

4. **Copilot のフィードバックを確認**
   - 潜在的な問題の指摘
   - 改善提案
   - セキュリティの懸念
   - コーディング規約の違反

#### 7.4 実践演習

`exercises/07_github_web/` の指示に従って：

1. **テスト PR の作成**
   - サンプルコードを含む PR を作成
   - 意図的にいくつかの問題を含める

2. **Copilot でレビュー**
   - GitHub Web で PR を開く
   - Copilot にレビューを依頼
   - フィードバックを確認

3. **Issue の分析**
   - 既存の Issue を開く
   - Copilot に要約を依頼
   - 解決策の提案を取得

4. **リポジトリの分析**
   - リポジトリのトップページで Copilot を使用
   - プロジェクト構造の説明を依頼
   - 改善提案を取得

**参考資料**:
- 演習ファイル: `exercises/07_github_web/README.md`

---

## 演習8: GitHub Models とカスタムモデルの設定

### 学習目標

- Copilot エージェント用のモデルを設定する
- Azure AI Foundry モデルを GitHub Copilot Agent に追加する
- さまざまなモデルのパフォーマンスを比較する

### 演習内容

#### 8.1 GitHub Models とは

GitHub Models は、Copilot で使用できる AI モデルの選択肢を提供します：

- **デフォルトモデル**: OpenAI GPT-4
- **カスタムモデル**: Azure AI Foundry からの独自モデル
- **専門モデル**: 特定のタスクに最適化されたモデル

#### 8.2 カスタムモデルの設定

1. **Azure AI Foundry でモデルを作成**
   - Azure Portal にログイン
   - AI Foundry サービスを作成
   - モデルをデプロイ
   - API キーを取得

2. **GitHub でモデルを設定**

   リポジトリの設定で：
   - Settings > Copilot
   - "Add custom model"
   - Azure AI Foundry の詳細を入力

3. **VS Code でモデルを選択**

   `.vscode/settings.json`:
   ```json
   {
     "github.copilot.advanced": {
       "model": "azure-custom-model-name"
     }
   }
   ```

#### 8.3 モデルの比較

異なるモデルでのパフォーマンスを比較：

| モデル | 速度 | 精度 | コスト | ユースケース |
|--------|------|------|--------|-------------|
| GPT-4 | 中 | 高 | 高 | 複雑なタスク |
| GPT-3.5 | 高 | 中 | 低 | 簡単なタスク |
| カスタム | 変動 | 変動 | 変動 | 特定ドメイン |

#### 8.4 実践演習

`exercises/08_custom_models/` で作業：

1. **デフォルトモデルでテスト**
   - サンプルタスクを実行
   - パフォーマンスを記録

2. **カスタムモデルの設定**
   - Azure AI Foundry でモデルをセットアップ
   - GitHub に統合
   - 同じタスクを実行

3. **パフォーマンスの比較**
   - 応答時間の測定
   - 生成されたコードの品質評価
   - コストの計算

4. **最適なモデルの選択**
   - プロジェクトの要件に基づいて選択
   - チーム設定で標準化

**参考資料**:
- 演習ファイル: `exercises/08_custom_models/README.md`
- 解答例: `solutions/08_custom_models/`

---

## 演習9: Advanced Agent Mode - エンタープライズアプリケーション開発（90分）

### 学習目標

- Agent モードの高度な活用方法を習得する
- 複雑なマルチレイヤーアーキテクチャの設計と実装を経験する
- Agent モードを使用したリファクタリングとコード品質改善を実践する
- 大規模プロジェクトでの Agent モードの効果的な活用方法を学ぶ

### 演習内容

#### 9.1 エンタープライズレベルのマルチテナントアプリケーション構築

複雑な要件を持つエンタープライズアプリケーションを Agent モードで構築：

- **クリーンアーキテクチャ**: Domain、Application、Infrastructure、Presentation レイヤー
- **マルチテナント設計**: テナント分離、動的データソーススイッチング
- **セキュリティ**: OAuth2 + JWT、RBAC、API レート制限
- **観測性**: OpenTelemetry、Prometheus、構造化ログ
- **パフォーマンス**: Redis キャッシング、Celery バックグラウンドジョブ

#### 9.2 レガシーコードのリファクタリング

デザインパターンと SOLID 原則を適用したリファクタリング：

- **デザインパターン**: Strategy、Factory、Command、Observer パターン
- **SOLID 原則**: 単一責任、オープン・クローズド、リスコフの置換、インターフェース分離、依存性逆転
- **高度な機能**: 計算履歴、数式パース、プラグインシステム

#### 9.3 マイクロサービスへの分割

モノリシックアプリケーションをマイクロサービスアーキテクチャに移行：

- Auth Service、User Service、Task Service、Notification Service、Analytics Service
- API Gateway、サービス間通信（gRPC/REST + RabbitMQ/Kafka）
- サービスディスカバリー、サーキットブレーカー、分散トレーシング

#### 9.4 パフォーマンス最適化と監視

包括的なパフォーマンス改善と監視システムの構築：

- データベース最適化、キャッシング戦略、非同期処理
- Prometheus/Grafana による監視
- 負荷テスト（Locust）とボトルネック特定

**参考資料**:
- 演習ファイル: `exercises/09_advanced_agent_mode/README.md`

---

## 演習10: GitHub Copilot Plan - 計画駆動開発（60分）

### 学習目標

- GitHub Copilot の Plan 機能を理解し、効果的に活用する
- 複雑な機能開発を計画から実装まで段階的に進める方法を習得する
- Plan を使用したチーム開発のワークフローを理解する
- 大規模リファクタリングにおける Plan の活用方法を学ぶ

### 演習内容

#### 10.1 基本的な Plan の作成と実行

認証機能の追加を計画し、段階的に実装：

```
@workspace /plan 演習4のタスク管理アプリケーションにユーザー認証機能を追加してください。

要件：
1. ユーザー登録機能（メールアドレス、パスワード）
2. ログイン機能（JWT トークン）
3. 認証ミドルウェア
4. ユーザー管理
5. データベース統合
```

**Plan のワークフロー**:
1. Plan の生成と確認
2. ステップの調整（分割、統合、順序変更）
3. 段階的な実装（各ステップ後にテスト、コミット）
4. 進捗の追跡と管理

#### 10.2 複雑なリファクタリング計画

マイクロサービスへの移行計画を作成：

- **ストラングラーパターン**: 既存システムを動かしたまま段階的に移行
- **リスク分析**: 最もリスクが高いステップの特定
- **並行実行**: 独立して実行できるステップの特定
- **ロールバック戦略**: 問題発生時の復旧計画

#### 10.3 パフォーマンス最適化計画

測定可能な目標を設定し、段階的に最適化：

**目標**:
- タスク一覧の取得を1秒以内に
- 100同時接続でも安定動作
- メモリ使用量を50%削減

**最適化戦略**:
1. データベースインデックス追加
2. クエリ最適化（N+1問題の解決）
3. Redis キャッシング導入
4. 非同期処理の活用

**効果測定**:
- Before/After 比較
- パフォーマンスメトリクスの収集
- 改善結果のレポート作成

#### 10.4 Plan の効果的な活用

**ベストプラクティス**:
- 明確な要件定義（What、Why、How、When）
- 適切な粒度（1ステップ = 30分〜2時間）
- 依存関係の明示
- テストの組み込み
- 段階的なコミット

**Plan の調整**:
```
# ステップの追加
@workspace #plan add step "..." before step 1

# ステップの削除
@workspace #plan remove step 7

# ステップの修正
@workspace #plan modify step 3 "..."

# ステップの分割
@workspace #plan split step 4 into: ...
```

**参考資料**:
- 演習ファイル: `exercises/10_copilot_plan/README.md`

---

## 演習11: GitHub Copilot Instructions - カスタム指示による動作制御（45分）

### 学習目標

- GitHub Copilot Instructions の仕組みと効果を理解する
- プロジェクト固有のコーディング規約を Copilot に適用する方法を学ぶ
- Instructions の有無による Copilot の動作の違いを体験する
- チーム開発での Instructions の活用方法を習得する

### 演習内容

#### 11.1 Instructions なしの動作確認

Instructions ファイルが存在しない状態で、Copilot の標準的な動作を観察：

**タスク**:
- 基本的な API エンドポイントを生成
- 生成されたコードの特徴を記録（ライブラリ、エラーハンドリング、命名規則など）
- 観察結果を `observations_without_instructions.md` に記録

#### 11.2 基本的な Instructions の作成

`.github/copilot-instructions.md` を作成し、コーディング規約を定義：

**Instructions の内容**:
- 型ヒントの必須化
- Google スタイルの docstring
- カスタム例外クラスの使用
- ロギングの標準化
- Pydantic V2 の使用
- 禁止事項（print デバッグ、ベア except など）
- 命名規則（スネークケース、パスカルケースなど）
- セキュリティ要件

**効果測定**:
- 同じプロンプトで Instructions 適用前後のコードを比較
- 違いを分析して `comparison_report.md` に記録

#### 11.3 プロジェクト固有の Instructions

実際のプロジェクト（タスク管理アプリ）に合わせた詳細な Instructions を作成：

**含める内容**:
- アーキテクチャパターン（クリーンアーキテクチャ）
- 使用技術スタック（必須・禁止ライブラリ）
- データベース規約（非同期クエリ、N+1問題対策）
- API エンドポイント規約（RESTful 設計、レスポンス形式）
- 認証・認可（JWT、パーミッション）
- テスト規約
- ログ規約
- エラーハンドリング
- パフォーマンス最適化
- セキュリティチェックリスト

**検証**:
- 新機能（コメント機能）を追加
- 生成されたコードが Instructions に従っているか確認
- Git でバージョン管理

#### 11.4 Instructions の実践的活用

**ベストプラクティス**:
- 具体的に書く（曖昧な指示を避ける）
- コード例を含める（Good / Bad の対比）
- 禁止事項を明確に
- 優先順位を示す

**チーム開発**:
- Instructions を Git で管理
- Pull Request でレビュー
- 定期的に更新と改善
- 効果測定とフィードバック

**トラブルシューティング**:
- VS Code のリロード
- Copilot の再起動
- ファイル名の確認
- バージョン情報の明記

### 期待される効果

**Instructions 適用前**:
- 標準的なコード生成
- バラつきのある品質
- チームの規約と不一致

**Instructions 適用後**:
- プロジェクトの規約に準拠
- 一貫性のあるコード
- セキュリティ・パフォーマンス考慮
- ドキュメント充実

**参考資料**:
- 演習ファイル: `exercises/11_copilot_instructions/README.md`
- [Custom Instructions Documentation](https://docs.github.com/en/copilot/customizing-copilot/adding-custom-instructions-for-github-copilot)

---

## 演習12: GitHub MCP Server - Issue 管理の自動化（50分）

### 学習目標

- GitHub MCP Server の仕組みと機能を理解する
- Copilot から GitHub API を直接操作する方法を学ぶ
- Issue の作成、更新、検索、ラベル管理を自動化する
- GitHub との統合による開発ワークフローの効率化を体験する

### 演習内容

#### 12.1 GitHub MCP Server のセットアップ

GitHub MCP Server を使用して、Copilot から GitHub API を操作できるようにする：

- **Personal Access Token の作成**: GitHub で必要な権限を持つトークンを生成
- **MCP Server のインストール**: npm でグローバルインストール
- **VS Code の設定**: mcpServers.json にトークンを含む設定を追加
- **接続確認**: Copilot Chat から GitHub プロファイル情報を取得

#### 12.2 Issue の基本操作

様々なシナリオで Issue を作成・管理：

**シナリオ1: バグレポート**
- 文字化けバグの詳細な Issue を作成
- 再現手順、期待される動作、実際の動作を記載
- 適切なラベル（bug, help wanted）を付与

**シナリオ2: 機能要望**
- タスクの優先度機能追加の提案
- 動機、実装案、代替案を含める
- enhancement, good first issue ラベルを付与

**シナリオ3: ドキュメント改善**
- README のトラブルシューティングセクション追加提案
- 含めるべき内容を具体的にリスト化

**Issue の検索と管理**:
- 条件を指定して Issue を検索
- Issue にコメントを追加
- ラベルの追加・削除
- Issue のクローズ

#### 12.3 高度な Issue 管理

より複雑な Issue 管理機能を活用：

**テンプレートからの作成**:
- Bug Report テンプレートを使用
- 一貫性のある Issue フォーマット

**一括 Issue 作成**:
- 関連する複数の Issue を一度に作成
- プロジェクト改善タスクを個別の Issue として管理

**マイルストーンとプロジェクト管理**:
- マイルストーンの作成と設定
- Project Board での管理
- Issue からブランチ作成の提案

### 活用方法

**コンテキストを活用**:
```
@github このファイルの問題を修正する Issue を作成してください
```

**バッチ処理**:
```
@github 以下の TODO コメントをそれぞれ Issue として作成してください：
[TODO リストを貼り付け]
```

**プロジェクト管理**:
```
@github 今週締め切りの Issue を教えてください
@github 自分にアサインされている未完了の Issue をリストしてください
```

### ベストプラクティス

**Issue 作成**:
- 明確なタイトル（Good: `[Bug] ログイン時に500エラー`, Bad: `エラーが出る`）
- 詳細な説明（背景、再現手順、期待/実際の動作、環境情報）
- 適切なラベル（bug, enhancement, documentation など）
- 優先度の明示（priority: critical/high/medium/low）

**チーム開発での活用**:
- Issue の標準化（テンプレート、ラベル体系、命名規則）
- 定期的なレビュー（週次確認、古い Issue の整理）
- 自動化の活用（GitHub Actions での自動ラベリング）

**セキュリティ**:
- トークンの定期的な更新（90日ごと）
- 最小権限の原則
- 機密情報を Issue に含めない

### 拡張アイデア

**レベル1（実践）**:
- 複数の Issue テンプレート作成
- 定期的な Issue レビューの自動化
- Issue から自動的にブランチを作成

**レベル2（高度）**:
- GitHub Actions と連携した Issue 管理
- Issue の自動クローズ（PR マージ時）
- Slack/Teams への Issue 通知連携

**レベル3（エキスパート）**:
- AI による Issue の自動分類とラベリング
- Issue から自動的にテストケース生成
- カスタム Issue ワークフローの構築
- Issue データの可視化ダッシュボード

**参考資料**:
- 演習ファイル: `exercises/12_github_mcp_server/README.md`
- [MCP GitHub Server Documentation](https://github.com/modelcontextprotocol/servers/tree/main/src/github)
- [GitHub REST API Documentation](https://docs.github.com/en/rest)

---

## 追加リソース

### ドキュメント

- [GitHub Copilot 公式ドキュメント](https://docs.github.com/copilot)
- [VS Code での GitHub Copilot](https://code.visualstudio.com/docs/copilot/overview)
- [GitHub Copilot ベストプラクティス](https://github.blog/2023-06-20-how-to-write-better-prompts-for-github-copilot/)

### 外部参考資料

- [Develop API WebApp using Copilot](https://markharrison.io/lab-github-copilot/dev-api)
- [Infrastructure as Code with GitHub Copilot](https://markharrison.io/lab-github-copilot/infrastructure-as-code)
- [Build applications with Copilot Agent Mode](https://github.com/continuous-copilot/build-applications-w-copilot-agent-mode)
- [Integrate MCP with Copilot](https://github.com/skills/integrate-mcp-with-copilot)

### コミュニティ

- [GitHub Community](https://github.community/c/copilot)
- [GitHub Discussions](https://github.com/community/community/discussions)

---

## トラブルシューティング

### Copilot が応答しない

1. GitHub Copilot が有効になっているか確認
2. インターネット接続を確認
3. VS Code を再起動
4. Copilot 拡張機能を再インストール

### Agent モードが利用できない

1. GitHub Copilot のサブスクリプションタイプを確認（Business/Enterprise）
2. VS Code と Copilot 拡張機能を最新バージョンに更新
3. ワークスペースが正しく設定されているか確認

### MCP サーバーが接続できない

1. Node.js がインストールされているか確認
2. MCP サーバーが実行中か確認
3. 設定ファイルのパスが正しいか確認
4. ファイアウォールやプロキシ設定を確認

---

## フィードバック

このハンズオンに関するフィードバックや改善提案は、Issue や Pull Request でお寄せください！

## ライセンス

MIT License - 詳細は [LICENSE](LICENSE) ファイルを参照してください。