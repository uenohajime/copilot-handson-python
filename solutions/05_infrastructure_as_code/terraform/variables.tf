variable "resource_group_name" {
  description = "リソースグループ名"
  type        = string
  default     = "copilot-handson-rg"
}

variable "location" {
  description = "Azure リージョン"
  type        = string
  default     = "japaneast"
}

variable "prefix" {
  description = "リソース名のプレフィックス"
  type        = string
  default     = "copilot"
}

variable "vm_size" {
  description = "仮想マシンのサイズ"
  type        = string
  default     = "Standard_B1s"
}

variable "admin_username" {
  description = "VM の管理者ユーザー名"
  type        = string
  default     = "azureuser"
}

variable "ssh_public_key_path" {
  description = "SSH 公開鍵のパス"
  type        = string
  default     = "~/.ssh/id_rsa.pub"
}

variable "tags" {
  description = "リソースに適用するタグ"
  type        = map(string)
  default = {
    Environment = "Development"
    Project     = "Copilot Handson"
    ManagedBy   = "Terraform"
  }
}
