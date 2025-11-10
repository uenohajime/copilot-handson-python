# 演習6: Playwright MCP サーバーを使った Web スクリーンショット取得

## 目標

- MCP (Model Context Protocol) とは何か、Copilot とどのように連携するかを理解する
- Playwright MCP サーバーを設定して使用する
- ローカルホストで動作する Web サービスのスクリーンショットを取得する

## 所要時間

30分

## 前提条件

- Node.js がインストールされている
- Python 3.x がインストールされている
- VS Code の設定方法を知っている
- 基本的な Web 開発の知識

## 演習内容

### タスク1: MCP と Playwright の理解

#### Model Context Protocol (MCP)

MCP は、AI モデルに外部ツールやサービスへのアクセスを提供するためのプロトコルです。

#### Playwright MCP サーバー

Playwright MCP サーバーは、ブラウザ自動化機能を Copilot に提供します：
- Web ページのスクリーンショット取得
- ページのナビゲーション
- 要素の検索とインタラクション
- コンテンツの抽出

### タスク2: ローカル Web サーバーの起動

#### 2.1 簡単な Web アプリケーションの作成

`exercises/06_mcp_integration` ディレクトリに `app.py` を作成：

```python
from fastapi import FastAPI
from fastapi.responses import HTMLResponse

app = FastAPI()

@app.get("/", response_class=HTMLResponse)
async def root():
    return """
    <!DOCTYPE html>
    <html>
    <head>
        <title>MCP テストページ</title>
        <style>
            body {
                font-family: Arial, sans-serif;
                max-width: 800px;
                margin: 50px auto;
                padding: 20px;
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                color: white;
            }
            h1 { font-size: 3em; text-align: center; }
            p { font-size: 1.2em; text-align: center; }
        </style>
    </head>
    <body>
        <h1>🎭 Playwright MCP Demo</h1>
        <p>これは Playwright MCP サーバーのテストページです。</p>
        <p>GitHub Copilot から自動的にスクリーンショットを取得できます。</p>
    </body>
    </html>
    """

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
```

#### 2.2 Web サーバーの起動

```bash
# FastAPI をインストール
pip install fastapi uvicorn

# サーバーを起動
python app.py
```

ブラウザで `http://localhost:8000` を開いて、ページが表示されることを確認してください。

### タスク3: Playwright MCP サーバーの設定

#### 3.1 Playwright MCP サーバーのインストール

```bash
# グローバルにインストール
npm install -g @executeautomation/playwright-mcp-server

# または、ローカルにインストール
npx @executeautomation/playwright-mcp-server
```

#### 3.2 VS Code 設定ファイルの作成

VS Code の設定で Playwright MCP サーバーを有効化します。

**Windows の場合:** `%APPDATA%\Code\User\globalStorage\github.copilot-chat\mcpServers.json`

**macOS/Linux の場合:** `~/.config/Code/User/globalStorage/github.copilot-chat/mcpServers.json`

以下の内容を追加：

```json
{
  "mcpServers": {
    "playwright": {
      "command": "npx",
      "args": [
        "-y",
        "@executeautomation/playwright-mcp-server"
      ]
    }
  }
}
```

#### 3.3 VS Code の再起動

設定を反映するために VS Code を再起動してください。

### タスク4: Copilot で Playwright MCP を使用

#### 4.1 スクリーンショットの取得

Copilot Chat を開き、以下のプロンプトを入力：

```
@playwright localhost:8000 のスクリーンショットを取得してください
```

または

```
playwright を使って http://localhost:8000 にアクセスし、
フルページのスクリーンショットを撮影してください
```

#### 4.2 スクリーンショットの確認

- [ ] スクリーンショットが正常に取得された
- [ ] ページの内容が正しく表示されている
- [ ] グラデーション背景とテキストが見える

### タスク5: 高度なスクリーンショット操作

#### 5.1 特定の要素のスクリーンショット

```
localhost:8000 の h1 要素のスクリーンショットを取得してください
```

#### 5.2 異なるビューポートサイズで取得

```
localhost:8000 をモバイルサイズ（375x667）でスクリーンショットを
取得してください
```

#### 5.3 複数のページをテスト

`app.py` に新しいエンドポイントを追加：

```python
@app.get("/about", response_class=HTMLResponse)
async def about():
    return """
    <!DOCTYPE html>
    <html>
    <head>
        <title>About - MCP テストページ</title>
        <style>
            body {
                font-family: Arial, sans-serif;
                max-width: 800px;
                margin: 50px auto;
                padding: 20px;
                background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
                color: white;
            }
            h1 { font-size: 3em; text-align: center; }
        </style>
    </head>
    <body>
        <h1>📖 About Page</h1>
        <p>これは About ページです。</p>
    </body>
    </html>
    """
```

Copilot に依頼：

```
localhost:8000/about のスクリーンショットも取得してください
```

### タスク6: 実践的な使用例

#### 6.1 ページの比較

```
localhost:8000 と localhost:8000/about の両方のスクリーンショットを取得して、
違いを説明してください
```

#### 6.2 自動テストの実装

Copilot に依頼：

```
playwright を使って localhost:8000 をテストする Python スクリプトを作成してください。
以下を含めてください：
- ページタイトルの確認
- スクリーンショットの保存
- 特定の要素の存在確認
```

## チェックリスト

演習を完了するために、以下を確認してください：

- [ ] MCP の概念を理解した
- [ ] ローカル Web サーバーを起動した（localhost:8000）
- [ ] Playwright MCP サーバーをインストールした
- [ ] VS Code で MCP サーバーを設定した
- [ ] Copilot から localhost:8000 のスクリーンショットを取得できた
- [ ] 異なるページやビューポートでスクリーンショットを取得した
- [ ] Playwright を使った自動テストスクリプトを作成した

## ヒント

- Web サーバーが起動していることを確認してから、スクリーンショットを取得してください。
- Copilot に `@playwright` を付けることで、Playwright MCP サーバーを明示的に呼び出せます。
- スクリーンショットが取得できない場合は、VS Code を再起動してみてください。
- localhost の代わりに `127.0.0.1:8000` を使用しても同じ結果が得られます。

## トラブルシューティング

### MCP サーバーが認識されない場合

1. VS Code を完全に再起動する
2. `mcpServers.json` ファイルのパスが正しいか確認
3. Node.js が正しくインストールされているか確認（`node --version`）

### スクリーンショットが取得できない場合

1. localhost:8000 がブラウザでアクセスできるか確認
2. ファイアウォールの設定を確認
3. Copilot Chat でエラーメッセージを確認

## 参考資料

- 解答例: `../../solutions/06_mcp_integration/`
- [Playwright MCP Server](https://github.com/executeautomation/playwright-mcp-server)
- [MCP 仕様](https://modelcontextprotocol.io/)
- [Playwright ドキュメント](https://playwright.dev/)

