# 演習12: GitHub MCP Server - Issue 管理の自動化

## 目標

- GitHub MCP Server の仕組みと機能を理解する
- Copilot から GitHub API を操作する方法を学ぶ
- Issue の作成、更新、ラベル付けを自動化する
- GitHub との統合による開発ワークフローの効率化を体験する

## 所要時間

50分

## 前提条件

- GitHub アカウント
- GitHub Personal Access Token（PAT）の作成権限
- Node.js 18.0 以上がインストールされていること
- 演習1-4を完了していること

## GitHub MCP Server とは

GitHub MCP (Model Context Protocol) Server は、GitHub の機能を Copilot から直接操作できるようにする MCP サーバーです。

### 主な機能

- **Issue 管理**: Issue の作成、更新、検索、クローズ
- **Pull Request**: PR の作成、レビュー、マージ
- **リポジトリ操作**: ファイルの読み取り、作成、更新
- **検索**: コード、Issue、PR の検索
- **ユーザー情報**: プロファイル、リポジトリ一覧の取得

### MCP Server のメリット

- ✅ Copilot Chat から直接 GitHub を操作
- ✅ コンテキストを保持したまま作業
- ✅ 繰り返し作業の自動化
- ✅ 開発フローの中断を最小化

## 演習内容

### パート A: GitHub MCP Server のセットアップ（15分）

#### タスク1: GitHub Personal Access Token の作成

1. **GitHub にログイン**
   - https://github.com にアクセス

2. **Settings にアクセス**
   - 右上のプロファイルアイコン → Settings

3. **Developer settings を開く**
   - 左メニューの一番下 → Developer settings

4. **Personal access tokens (classic) を選択**
   - Personal access tokens → Tokens (classic)
   - "Generate new token" → "Generate new token (classic)"

5. **トークンの設定**
   - Note: `Copilot MCP Server` (識別用の名前)
   - Expiration: `90 days` (有効期限)
   - Scopes（必要な権限）を選択:
     - ✅ `repo` (Full control of private repositories)
       - `repo:status`
       - `repo_deployment`
       - `public_repo`
       - `repo:invite`
       - `security_events`
     - ✅ `workflow` (Update GitHub Action workflows)
     - ✅ `write:packages` (Upload packages to GitHub Package Registry)
     - ✅ `read:org` (Read org and team membership)
     - ✅ `gist` (Create gists)

6. **トークンを生成してコピー**
   - "Generate token" をクリック
   - **重要**: 生成されたトークンをコピー（再表示できません）
   - 安全な場所に保存（パスワードマネージャー推奨）

#### タスク2: GitHub MCP Server のインストール

```bash
# グローバルインストール
npm install -g @modelcontextprotocol/server-github

# インストール確認
npx @modelcontextprotocol/server-github --version
```

#### タスク3: VS Code の MCP 設定

VS Code の設定ディレクトリに MCP 設定ファイルを作成：

**Windows**:
```powershell
# 設定ディレクトリを作成
$configDir = "$env:APPDATA\Code\User\globalStorage\github.copilot"
New-Item -ItemType Directory -Force -Path $configDir

# mcpServers.json を作成
$configFile = "$configDir\mcpServers.json"
```

**macOS/Linux**:
```bash
# 設定ディレクトリを作成
mkdir -p ~/Library/Application\ Support/Code/User/globalStorage/github.copilot

# mcpServers.json を作成
```

`mcpServers.json` の内容:

```json
{
  "mcpServers": {
    "github": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-github"],
      "env": {
        "GITHUB_PERSONAL_ACCESS_TOKEN": "YOUR_TOKEN_HERE"
      }
    }
  }
}
```

**重要**: `YOUR_TOKEN_HERE` を実際の Personal Access Token に置き換えてください。

#### タスク4: VS Code を再起動

設定を反映させるため、VS Code を完全に再起動：

1. VS Code を閉じる
2. VS Code を再度開く
3. Copilot Chat を開く（Ctrl+Shift+I / Cmd+Shift+I）

#### タスク5: 接続確認

Copilot Chat で以下を実行：

```
@github 接続テストをしてください。自分のプロファイル情報を取得してください。
```

成功すると、あなたの GitHub プロファイル情報が表示されます。

### パート B: Issue の基本操作（20分）

#### タスク6: 新しい Issue の作成

このハンズオンリポジトリに新しい Issue を作成します。

**シナリオ1: バグレポート**

Copilot Chat で以下を実行：

```
@github hanemio/copilot-handson-python リポジトリに以下の内容で Issue を作成してください：

タイトル: [Bug] 演習4のタスク管理アプリで日本語タスクが文字化けする

本文:
## 問題の説明
演習4のタスク管理アプリケーションで、日本語のタスクタイトルを登録すると文字化けする問題が発生しています。

## 再現手順
1. http://localhost:8000 にアクセス
2. タスクタイトルに「テスト」と入力
3. 「タスクを追加」ボタンをクリック
4. タスク一覧を確認

## 期待される動作
日本語のタスクタイトルが正しく表示される

## 実際の動作
文字化けして「ãã¹ã」のように表示される

## 環境
- OS: Windows 11
- ブラウザ: Chrome 120
- Python: 3.11

## 追加情報
UTF-8 エンコーディングの問題と思われます

ラベル: bug, help wanted
```

**シナリオ2: 機能要望**

```
@github hanemio/copilot-handson-python リポジトリに以下の内容で Issue を作成してください：

タイトル: [Feature] 演習4にタスクの優先度機能を追加

本文:
## 機能概要
タスクに優先度（高、中、低）を設定できる機能を追加したい

## 動機
重要なタスクを視覚的に識別しやすくするため

## 提案する実装
- タスクモデルに priority フィールドを追加（enum: high, medium, low）
- UI に優先度選択のドロップダウンを追加
- 優先度ごとに色分け表示（高: 赤、中: 黄、低: 緑）
- 優先度でソート機能

## 代替案
タグ機能で実装することも検討

## 追加コンテキスト
多くのタスク管理ツールで標準的な機能

ラベル: enhancement, good first issue
```

**シナリオ3: ドキュメント改善**

```
@github hanemio/copilot-handson-python リポジトリに以下の内容で Issue を作成してください：

タイトル: [Docs] README にトラブルシューティングセクションを追加

本文:
## 改善内容
README.md によくある問題とその解決策をまとめたトラブルシューティングセクションを追加する

## 含めるべき内容
- Copilot が応答しない場合の対処法
- Python 環境のセットアップエラー
- Docker 関連の問題
- MCP サーバーの接続エラー
- 各演習で頻出する問題

## 参考
各演習の README にはトラブルシューティングがあるが、全体的なものがない

ラベル: documentation
```

#### タスク7: Issue の検索と確認

作成した Issue を検索：

```
@github hanemio/copilot-handson-python リポジトリの Issue を検索してください。
条件: 
- 状態: open
- ラベル: bug
- 最近7日以内に作成されたもの
```

特定の Issue の詳細を確認：

```
@github hanemio/copilot-handson-python リポジトリの Issue #[番号] の詳細を表示してください。
```

#### タスク8: Issue へのコメント追加

```
@github hanemio/copilot-handson-python リポジトリの Issue #[番号] に以下のコメントを追加してください：

## 調査結果

この問題は FastAPI のレスポンスエンコーディング設定が原因と思われます。

以下の修正で解決できる可能性があります：

```python
from fastapi.responses import JSONResponse

@app.post("/tasks")
async def create_task(task: TaskCreate):
    # ensure_ascii=False を設定
    return JSONResponse(
        content={"message": "Task created"},
        media_type="application/json; charset=utf-8"
    )
```

または、FastAPI の起動時に設定：

```python
app = FastAPI()

@app.middleware("http")
async def add_charset(request: Request, call_next):
    response = await call_next(request)
    response.headers["Content-Type"] = "application/json; charset=utf-8"
    return response
```

修正を試して結果を報告します。
```

#### タスク9: Issue のラベル管理

ラベルの追加：

```
@github hanemio/copilot-handson-python リポジトリの Issue #[番号] に以下のラベルを追加してください：
- priority: high
- component: api
```

ラベルの削除：

```
@github hanemio/copilot-handson-python リポジトリの Issue #[番号] から "help wanted" ラベルを削除してください。
```

#### タスク10: Issue のクローズ

Issue を解決してクローズ：

```
@github hanemio/copilot-handson-python リポジトリの Issue #[番号] を以下のコメントとともにクローズしてください：

## 解決済み

提案された修正を実装し、問題が解決しました。

変更内容:
- app/main.py に charset=utf-8 を明示的に設定
- 日本語タスクの登録・表示をテスト
- 正常に動作することを確認

この Issue をクローズします。
```

### パート C: 高度な Issue 管理（15分）

#### タスク11: Issue テンプレートからの作成

複雑な Issue を一度に作成：

```
@github hanemio/copilot-handson-python リポジトリに以下のテンプレートを使用して Issue を作成してください：

---
name: Bug Report
about: バグを報告する
title: '[Bug] '
labels: bug
assignees: ''
---

## バグの概要
[簡潔にバグを説明]

## 再現手順
1. [最初のステップ]
2. [次のステップ]
3. [...]

## 期待される動作
[何が起こるべきか]

## 実際の動作
[実際に何が起こったか]

## スクリーンショット
[該当する場合、スクリーンショットを追加]

## 環境
- OS: [例: Windows 11]
- ブラウザ: [例: Chrome 120]
- Python バージョン: [例: 3.11]

## 追加コンテキスト
[その他の情報]

---

具体的な内容:
タイトル: [Bug] 演習9のマイクロサービスでサービス間通信がタイムアウト

バグの概要: 
Auth Service から User Service への API 呼び出しが5秒でタイムアウトする

再現手順:
1. docker-compose up -d で全サービスを起動
2. /api/auth/login エンドポイントにアクセス
3. 認証成功後、ユーザー情報取得でタイムアウト

期待される動作:
1秒以内にユーザー情報が返される

実際の動作:
5秒後に "Connection timeout" エラーが発生

環境:
- OS: Windows 11
- Docker: 24.0
- Python: 3.11
- FastAPI: 0.104

追加コンテキスト:
ローカル環境では問題なし。Docker 環境でのみ発生。
ネットワーク設定の問題と思われる。

ラベル: bug, docker, microservices, priority: high
```

#### タスク12: 一括 Issue 作成

複数の関連 Issue を一度に作成：

```
@github hanemio/copilot-handson-python リポジトリに以下の改善タスクをそれぞれ独立した Issue として作成してください：

プロジェクト: 演習4のタスク管理アプリ改善

Issue 1:
タイトル: [Enhancement] タスクの検索機能を追加
本文: タイトルと説明でタスクを検索できる機能を実装する
ラベル: enhancement, good first issue

Issue 2:
タイトル: [Enhancement] タスクのフィルタリング機能を追加
本文: 完了/未完了、優先度でフィルタリングできる機能を実装する
ラベル: enhancement

Issue 3:
タイトル: [Enhancement] タスクの並び替え機能を追加
本文: 作成日、期限、優先度で並び替えできる機能を実装する
ラベル: enhancement

Issue 4:
タイトル: [Test] タスク管理 API のE2Eテストを追加
本文: Playwright を使用したE2Eテストスイートを作成する
ラベル: testing, enhancement

Issue 5:
タイトル: [Docs] タスク管理 API のドキュメントを充実
本文: OpenAPI スペックを完全にし、使用例を追加する
ラベル: documentation
```

#### タスク13: Issue のマイルストーン設定

```
@github hanemio/copilot-handson-python リポジトリに "v2.0 - Enhanced Task Manager" という名前のマイルストーンを作成してください。

説明: タスク管理アプリケーションの機能強化版
期限: 2025年12月31日

そして、以下の Issue をこのマイルストーンに追加してください：
- Issue #[検索機能の番号]
- Issue #[フィルタリング機能の番号]
- Issue #[並び替え機能の番号]
```

#### タスク14: Project Board での管理

```
@github hanemio/copilot-handson-python リポジトリに "Task Manager Improvements" という名前の Project を作成し、作成した Issue を追加してください。

列:
- To Do
- In Progress  
- Review
- Done

Issue #[番号] を "To Do" 列に追加してください。
```

#### タスク15: Issue からブランチ作成の提案

```
@github Issue #[番号] を解決するためのブランチ作成を提案してください。

ブランチ名の規則:
- feature/[issue-number]-[short-description]
- 例: feature/123-add-search-function

以下を含めてください:
- 推奨されるブランチ名
- 実装の大まかな手順
- 関連するファイルのリスト
- テスト方針
```

## チェックリスト

演習を完了するために、以下を確認してください：

### パート A: セットアップ
- [ ] GitHub Personal Access Token を作成した
- [ ] GitHub MCP Server をインストールした
- [ ] VS Code の MCP 設定を完了した
- [ ] Copilot Chat から GitHub に接続できた
- [ ] プロファイル情報を取得できた

### パート B: Issue 基本操作
- [ ] バグレポート Issue を作成した
- [ ] 機能要望 Issue を作成した
- [ ] ドキュメント改善 Issue を作成した
- [ ] Issue を検索できた
- [ ] Issue にコメントを追加した
- [ ] Issue のラベルを管理した
- [ ] Issue をクローズした

### パート C: 高度な管理
- [ ] テンプレートから Issue を作成した
- [ ] 複数の Issue を一括作成した
- [ ] マイルストーンを作成・設定した
- [ ] Project Board で管理した
- [ ] ブランチ作成の提案を取得した

## ヒント

### GitHub MCP Server の効果的な活用

1. **コンテキストを活用**
   ```
   @github このファイルの問題を修正する Issue を作成してください
   # 現在開いているファイルの情報を使用
   ```

2. **バッチ処理**
   ```
   @github 以下の TODO コメントをそれぞれ Issue として作成してください：
   [TODO リストを貼り付け]
   ```

3. **プロジェクト管理**
   ```
   @github 今週締め切りの Issue を教えてください
   @github 自分にアサインされている未完了の Issue をリストしてください
   ```

### Issue 作成のベストプラクティス

1. **明確なタイトル**
   - Good: `[Bug] ログイン時に500エラーが発生する`
   - Bad: `エラーが出る`

2. **詳細な説明**
   - 問題の背景
   - 再現手順
   - 期待される動作
   - 実際の動作
   - 環境情報

3. **適切なラベル**
   - `bug`: バグ
   - `enhancement`: 機能追加
   - `documentation`: ドキュメント
   - `good first issue`: 初心者向け
   - `help wanted`: ヘルプ募集

4. **優先度の明示**
   - `priority: critical`
   - `priority: high`
   - `priority: medium`
   - `priority: low`

### トラブルシューティング

**問題**: MCP Server に接続できない

**解決策**:
```bash
# トークンの確認
echo $env:GITHUB_PERSONAL_ACCESS_TOKEN  # Windows
echo $GITHUB_PERSONAL_ACCESS_TOKEN      # macOS/Linux

# MCP Server の再インストール
npm uninstall -g @modelcontextprotocol/server-github
npm install -g @modelcontextprotocol/server-github

# VS Code の完全再起動
```

**問題**: トークンの権限エラー

**解決策**:
- GitHub Settings で作成したトークンの権限を確認
- 必要な Scope がすべて選択されているか確認
- トークンを再生成して設定を更新

**問題**: Issue が作成できない

**解決策**:
```
# リポジトリへのアクセス権を確認
@github hanemio/copilot-handson-python リポジトリへのアクセス権を確認してください

# リポジトリの存在確認
@github hanemio/copilot-handson-python リポジトリの情報を取得してください
```

**問題**: 日本語が文字化けする

**解決策**:
- VS Code のエンコーディングを UTF-8 に設定
- mcpServers.json ファイルも UTF-8 で保存
- Windows の場合、PowerShell のエンコーディングを確認

## 拡張アイデア

### レベル1（実践）
- [ ] Issue テンプレートを複数作成（Bug、Feature、Question）
- [ ] 定期的な Issue レビューの自動化
- [ ] Issue から自動的にブランチを作成

### レベル2（高度）
- [ ] GitHub Actions と連携した Issue 管理
- [ ] Issue の自動クローズ（PR マージ時）
- [ ] Issue メトリクスの収集と分析
- [ ] Slack/Teams への Issue 通知連携

### レベル3（エキスパート）
- [ ] AI による Issue の自動分類とラベリング
- [ ] Issue から自動的にテストケース生成
- [ ] Issue ベースのスプリント計画
- [ ] カスタム Issue ワークフローの構築
- [ ] Issue データの可視化ダッシュボード

## 参考資料

### GitHub MCP Server
- [MCP GitHub Server Documentation](https://github.com/modelcontextprotocol/servers/tree/main/src/github)
- [Model Context Protocol Specification](https://spec.modelcontextprotocol.io/)

### GitHub API
- [GitHub REST API Documentation](https://docs.github.com/en/rest)
- [GitHub Issues Documentation](https://docs.github.com/en/issues)
- [GitHub API Best Practices](https://docs.github.com/en/rest/guides/best-practices-for-integrators)

### プロジェクト管理
- [Agile Issue Management](https://www.atlassian.com/agile/project-management)
- [GitHub Projects](https://docs.github.com/en/issues/planning-and-tracking-with-projects)

### セキュリティ
- [Personal Access Token Best Practices](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/creating-a-personal-access-token)
- [Token Security](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/token-expiration-and-revocation)

## ベストプラクティス

### Issue 管理のワークフロー

1. **Issue の作成**
   - 明確なタイトルと説明
   - 適切なラベルとマイルストーン
   - アサイン（担当者）の設定

2. **開発の開始**
   - Issue からブランチを作成
   - ブランチ名に Issue 番号を含める
   - コミットメッセージに Issue 番号を記載

3. **進捗の更新**
   - Issue にコメントで進捗を報告
   - Project Board でステータス更新
   - 必要に応じてラベルを変更

4. **完了とクローズ**
   - PR で Issue を参照 (`Closes #123`)
   - レビュー後に PR マージで自動クローズ
   - 必要に応じて追跡 Issue を作成

### チーム開発での活用

1. **Issue の標準化**
   - テンプレートの使用
   - ラベル体系の統一
   - 命名規則の確立

2. **定期的なレビュー**
   - 週次で Issue を確認
   - 古い Issue の整理
   - マイルストーンの見直し

3. **自動化の活用**
   - GitHub Actions での自動ラベリング
   - Bot による定型作業
   - 通知の最適化

### セキュリティとコンプライアンス

1. **トークンの管理**
   - 定期的な更新（90日ごと）
   - 最小権限の原則
   - 漏洩時の即座の無効化

2. **機密情報の扱い**
   - Issue に機密情報を含めない
   - Private リポジトリの活用
   - アクセス権の適切な設定

3. **監査ログ**
   - Issue の変更履歴を確認
   - 不審な活動の検出
   - コンプライアンス要件の遵守

## 次のステップ

この演習を完了したら、以下を実践してみましょう：

1. **日常業務での活用**
   - すべてのタスクを Issue で管理
   - コードレビュー時に Issue を参照
   - リリース計画を Issue とマイルストーンで管理

2. **自動化の拡張**
   - GitHub Actions で Issue 操作を自動化
   - CI/CD パイプラインと Issue を連携
   - 通知とレポートの自動生成

3. **チームへの展開**
   - Issue 管理のベストプラクティスを共有
   - テンプレートとラベルを標準化
   - トレーニングとドキュメント作成

4. **高度な統合**
   - Jira、Azure DevOps との連携
   - カスタムダッシュボードの構築
   - AI による Issue 分析と予測

## 参考資料

- 解答例: `../../solutions/12_github_mcp_server/`
