"""
MCP テスト用の簡単な Web アプリケーション
"""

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
            .card {
                background: rgba(255, 255, 255, 0.1);
                padding: 20px;
                border-radius: 10px;
                margin: 20px 0;
            }
        </style>
    </head>
    <body>
        <h1>🎭 Playwright MCP Demo</h1>
        <div class="card">
            <p>これは Playwright MCP サーバーのテストページです。</p>
            <p>GitHub Copilot から自動的にスクリーンショットを取得できます。</p>
        </div>
        <div class="card">
            <h2>機能</h2>
            <ul>
                <li>Web ページのスクリーンショット取得</li>
                <li>ページのナビゲーション</li>
                <li>要素の検索とインタラクション</li>
            </ul>
        </div>
    </body>
    </html>
    """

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
        <p>Playwright MCP サーバーを使用して、このページのスクリーンショットを取得できます。</p>
    </body>
    </html>
    """

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
