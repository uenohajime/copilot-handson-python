# 演習8: GitHub Models とカスタムモデルの設定

## 目標

- Copilot エージェント用のモデルを設定する
- Azure AI Foundry モデルを GitHub Copilot Agent に追加する
- さまざまなモデルのパフォーマンスを比較する

## 所要時間

30分

## 前提条件

- GitHub Copilot Business または Enterprise サブスクリプション
- Azure アカウント（カスタムモデルを使用する場合）
- VS Code の最新バージョン

## 演習内容

### タスク1: GitHub Models の理解

#### 利用可能なモデル

GitHub Copilot で使用できる主なモデル：

| モデル | 特徴 | 適用場面 | コスト |
|--------|------|----------|--------|
| **GPT-4** | 高精度、複雑な推論 | 複雑なタスク、アーキテクチャ設計 | 高 |
| **GPT-3.5** | 高速、バランス型 | 日常的なコーディング | 中 |
| **Claude** | 長文対応、安全性重視 | ドキュメント生成、レビュー | 中 |
| **カスタムモデル** | ドメイン特化 | 特定の業界/プロジェクト | 変動 |

### タスク2: デフォルトモデルでのベンチマーク

#### 2.1 テストタスクの定義

以下のタスクでモデルのパフォーマンスを測定：

1. **コード生成タスク**
   ```
   FastAPI を使用して、ユーザー認証とタスク管理の
   完全な REST API を実装してください。
   ```

2. **リファクタリングタスク**
   ```
   以下のレガシーコードをモダンな Python に
   リファクタリングしてください。
   [レガシーコードを提供]
   ```

3. **バグ修正タスク**
   ```
   このコードのバグを見つけて修正してください。
   [バグのあるコードを提供]
   ```

#### 2.2 パフォーマンス測定

各タスクで以下を記録：

- [ ] 応答時間
- [ ] 生成されたコードの品質（1-10）
- [ ] コードの正確性（動作するか）
- [ ] 必要な修正の量

### タスク3: Azure AI Foundry でのカスタムモデルの作成

#### 3.1 Azure AI Foundry のセットアップ

```bash
# Azure CLI にログイン
az login

# AI Foundry リソースを作成
az cognitiveservices account create \
  --name my-copilot-model \
  --resource-group myResourceGroup \
  --kind OpenAI \
  --sku S0 \
  --location eastus
```

#### 3.2 モデルのデプロイ

Azure Portal で：

1. Azure AI Foundry サービスを開く
2. 「Deployments」セクションに移動
3. 新しいモデルをデプロイ（例: GPT-4、カスタムファインチューンモデル）
4. デプロイメント名と設定を記録

#### 3.3 API キーとエンドポイントの取得

```bash
# API キーを取得
az cognitiveservices account keys list \
  --name my-copilot-model \
  --resource-group myResourceGroup

# エンドポイントを取得
az cognitiveservices account show \
  --name my-copilot-model \
  --resource-group myResourceGroup \
  --query "properties.endpoint"
```

### タスク4: GitHub でのカスタムモデルの設定

#### 4.1 組織レベルでの設定（管理者のみ）

GitHub.com で：

1. Organization の Settings を開く
2. 「Copilot」セクションに移動
3. 「Models」タブをクリック
4. 「Add custom model」をクリック
5. Azure AI Foundry の詳細を入力：
   - Model name
   - API endpoint
   - API key
   - Deployment name

#### 4.2 VS Code での設定

`.vscode/settings.json`:

```json
{
  "github.copilot.advanced": {
    "model": {
      "name": "azure-custom-gpt4",
      "provider": "azure",
      "endpoint": "https://your-endpoint.openai.azure.com/",
      "deployment": "your-deployment-name"
    }
  }
}
```

### タスク5: モデルのパフォーマンス比較

#### 5.1 同じタスクを異なるモデルで実行

タスク2で定義したタスクを、各モデルで実行：

**結果テンプレート**:

| モデル | タスク | 応答時間 | コード品質 | 正確性 | 必要な修正 |
|--------|--------|----------|-----------|--------|-----------|
| GPT-4 (デフォルト) | コード生成 | - | - | - | - |
| カスタムモデル | コード生成 | - | - | - | - |
| GPT-4 (デフォルト) | リファクタリング | - | - | - | - |
| カスタムモデル | リファクタリング | - | - | - | - |

#### 5.2 コスト分析

各モデルの使用コストを計算：

```python
# cost_calculator.py
def calculate_cost(model, tokens_used):
    pricing = {
        'gpt-4': 0.03,  # per 1K tokens
        'gpt-3.5': 0.002,
        'custom': 0.015  # 例
    }
    return (tokens_used / 1000) * pricing.get(model, 0)
```

### タスク6: モデルの最適な使用シナリオ

#### プロジェクトごとの推奨モデル

Copilot に以下を依頼：

```
プロジェクトの要件に基づいて、最適なモデルを推奨してください：

プロジェクトA：
- スタートアップの MVP 開発
- 予算制約あり
- 標準的な Web アプリケーション

プロジェクトB：
- 金融機関のシステム
- 高い精度が必要
- セキュリティが重要

プロジェクトC：
- 医療ドメインのアプリケーション
- ドメイン特化の知識が必要
- コンプライアンス要件あり
```

### タスク7: チーム全体でのモデル設定

#### 7.1 チーム標準の定義

`team-copilot-config.json`:

```json
{
  "defaultModel": "gpt-4",
  "modelsByTask": {
    "code_generation": "gpt-4",
    "refactoring": "gpt-3.5",
    "documentation": "claude",
    "security_review": "custom-security-model"
  },
  "costLimit": {
    "daily": 100,
    "monthly": 2000
  }
}
```

#### 7.2 モデル使用のガイドライン

チームでのモデル使用ガイドラインを作成：

- いつ GPT-4 を使用するか
- いつ GPT-3.5 で十分か
- カスタムモデルを使用する場合
- コスト管理の方法

## チェックリスト

演習を完了するために、以下を確認してください：

- [ ] 利用可能なモデルを理解した
- [ ] デフォルトモデルでベンチマークを実施した
- [ ] Azure AI Foundry でカスタムモデルを作成した（オプション）
- [ ] GitHub でカスタムモデルを設定した（オプション）
- [ ] 異なるモデルのパフォーマンスを比較した
- [ ] コスト分析を実施した
- [ ] プロジェクトに最適なモデルを選択した
- [ ] チーム全体での使用ガイドラインを作成した

## ヒント

- 本番環境で使用する前に、十分にテストしてください。
- コストを監視し、予算内に収まるように管理してください。
- カスタムモデルは、ドメイン特化のタスクで特に有用です。
- チーム全体でモデル選択の基準を共有してください。

## 参考資料

- 解答例: `../../solutions/08_custom_models/`
- [Azure OpenAI Service](https://azure.microsoft.com/services/cognitive-services/openai-service/)
- [GitHub Copilot Models](https://docs.github.com/copilot)
