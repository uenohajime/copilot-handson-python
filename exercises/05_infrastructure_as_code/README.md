# 演習5: Copilot を使用した Web アプリケーションのコンテナ化

## 目標

- Copilot を使用して Dockerfile を作成する
- 演習4で作成した Web アプリケーションをコンテナ化する
- Docker イメージのビルドと実行を理解する
- マルチステージビルドとベストプラクティスを適用する

## 所要時間

30分

## 前提条件

- Docker Desktop がインストールされている
- 演習4のタスク管理 Web アプリケーションが完成している
- Docker の基本的な理解

## 演習内容

### パート A: Terraform による IaC（20分）

#### タスク1: Terraform プロジェクトの初期化

```bash
cd exercises/05_infrastructure_as_code/terraform
```

#### タスク2: Terraform スクリプトの生成

Copilot に以下を依頼：

```
Terraform を使用して Azure に以下のインフラストラクチャを作成してください：

リソース：
1. Resource Group (リソースグループ)
2. Virtual Network (仮想ネットワーク)
   - アドレス空間: 10.0.0.0/16
3. Subnet (サブネット)
   - アドレス範囲: 10.0.1.0/24
4. Network Security Group (ネットワークセキュリティグループ)
   - SSH (22) と HTTP (80) を許可
5. Public IP (パブリック IP)
6. Network Interface (ネットワークインターフェース)
7. Virtual Machine (仮想マシン)
   - OS: Ubuntu 20.04 LTS
   - サイズ: Standard_B1s
   - SSH キー認証

ファイル構成：
- main.tf - メインリソース定義
- variables.tf - 変数定義
- outputs.tf - 出力定義
- terraform.tfvars.example - 変数の例

すべてのリソースに適切なタグを付け、変数を使用して設定可能にしてください。
```

#### タスク3: Terraform スクリプトの確認

生成されたファイルを確認：

- [ ] main.tf にすべてのリソースが定義されている
- [ ] variables.tf に設定可能な変数がある
- [ ] outputs.tf に必要な出力が定義されている
- [ ] terraform.tfvars.example に設定例がある

#### タスク4: Terraform の実行（オプション）

**注意**: 実際に Azure にデプロイする場合のみ実行してください。課金が発生します。

```bash
# Azure にログイン
az login

# Terraform を初期化
terraform init

# 実行プランを確認
terraform plan

# デプロイを実行（本当にデプロイする場合のみ）
# terraform apply

# リソースを削除（デプロイした場合）
# terraform destroy
```

### パート B: Bicep による IaC（20分）

#### タスク5: Bicep プロジェクトの初期化

```bash
cd exercises/05_infrastructure_as_code/bicep
```

#### タスク6: Bicep スクリプトの生成

Copilot に以下を依頼：

```
Bicep を使用して Azure に Web アプリケーション環境を作成してください：

リソース：
1. Resource Group
2. App Service Plan
   - SKU: F1 (Free Tier)
3. Web App
   - ランタイム: Python 3.9
   - HTTPS のみを許可
4. Application Insights
   - ログ記録とモニタリング
5. Storage Account
   - ストレージタイプ: Standard_LRS
6. Key Vault
   - シークレット管理用

ファイル構成：
- main.bicep - メインテンプレート
- parameters.json - パラメータファイル
- modules/ - 再利用可能なモジュール

すべてのリソースに適切なタグを付け、パラメータで設定可能にしてください。
```

#### タスク7: Bicep スクリプトの確認

生成されたファイルを確認：

- [ ] main.bicep にすべてのリソースが定義されている
- [ ] parameters.json にパラメータが定義されている
- [ ] モジュールが適切に分割されている
- [ ] リソース間の依存関係が正しく設定されている

#### タスク8: Bicep の実行（オプション）

**注意**: 実際に Azure にデプロイする場合のみ実行してください。課金が発生します。

```bash
# Azure にログイン
az login

# リソースグループを作成
az group create --name myResourceGroup --location japaneast

# デプロイを検証
az deployment group validate \
  --resource-group myResourceGroup \
  --template-file main.bicep \
  --parameters parameters.json

# デプロイを実行（本当にデプロイする場合のみ）
# az deployment group create \
#   --resource-group myResourceGroup \
#   --template-file main.bicep \
#   --parameters parameters.json

# リソースを削除（デプロイした場合）
# az group delete --name myResourceGroup
```

### タスク9: IaC のベストプラクティス

Copilot に以下を依頼して、生成されたコードを改善：

```
以下のベストプラクティスを適用してください：
1. リソースをモジュール化して再利用可能にする
2. 環境ごとの設定を分離する（dev、staging、prod）
3. シークレットを安全に管理する
4. タグ付け戦略を実装する
5. コスト最適化のための設定を追加する
6. ドキュメントを充実させる
```

## チェックリスト

演習を完了するために、以下を確認してください：

- [ ] Terraform スクリプトを生成した
- [ ] Terraform スクリプトが構文的に正しい
- [ ] Bicep スクリプトを生成した
- [ ] Bicep スクリプトが構文的に正しい
- [ ] 変数とパラメータが適切に定義されている
- [ ] ベストプラクティスが適用されている
- [ ] ドキュメントが充実している

## ヒント

- Copilot は IaC のテンプレートを生成するのに優れていますが、セキュリティ設定は必ず確認してください。
- 本番環境にデプロイする前に、必ず `plan` または `validate` コマンドで確認してください。
- リソースをデプロイした場合は、使用後必ず削除して課金を避けてください。

## 参考資料

- 参考ドキュメント: [Infrastructure as Code with GitHub Copilot](https://markharrison.io/lab-github-copilot/infrastructure-as-code)
- 解答例: `../../solutions/05_infrastructure_as_code/`
- [Terraform ドキュメント](https://www.terraform.io/docs)
- [Bicep ドキュメント](https://docs.microsoft.com/azure/azure-resource-manager/bicep/)
