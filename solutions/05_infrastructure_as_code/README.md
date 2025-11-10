# Infrastructure as Code サンプル

## Terraform

Azure に仮想マシンとネットワークリソースをデプロイします。

```bash
cd terraform
terraform init
terraform plan
terraform apply
```

## Bicep

Azure App Service 環境をデプロイします。

```bash
cd bicep
az deployment group create \
  --resource-group myResourceGroup \
  --template-file main.bicep \
  --parameters parameters.json
```
