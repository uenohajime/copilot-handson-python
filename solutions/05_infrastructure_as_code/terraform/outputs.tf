output "resource_group_name" {
  description = "作成されたリソースグループ名"
  value       = azurerm_resource_group.main.name
}

output "public_ip_address" {
  description = "VM のパブリック IP アドレス"
  value       = azurerm_public_ip.main.ip_address
}

output "vm_id" {
  description = "VM のリソース ID"
  value       = azurerm_linux_virtual_machine.main.id
}
