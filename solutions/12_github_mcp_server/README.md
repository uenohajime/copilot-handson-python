# GitHub MCP Server - Issue 管理の自動化

GitHub MCP Server を使用した Issue 管理の自動化サンプルです。

## セットアップ

1. GitHub Personal Access Token を作成
   - repo スコープを付与

2. MCP Server をインストール
   ```bash
   npm install -g @modelcontextprotocol/server-github
   ```

3. VS Code で設定
   `mcpServers.json` に追加

4. Copilot Chat から使用
   ```
   @github プロファイル情報を取得
   ```

## 使用例

- `usage_examples.md` - 様々な Issue 操作のサンプルプロンプト

## ベストプラクティス

1. **Issue 作成**
   - 明確なタイトル
   - 詳細な説明（再現手順、期待/実際の動作）
   - 適切なラベル

2. **チーム開発**
   - Issue テンプレートの使用
   - ラベル体系の統一
   - 定期的なレビュー

3. **セキュリティ**
   - トークンの定期的な更新
   - 最小権限の原則
   - 機密情報を Issue に含めない
