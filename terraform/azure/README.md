# Azure Terraform Automation (Offline Validated Lab)

Least-privilege Azure network skeleton for personal portfolio validation. Uses `10.20.0.0/16` (non-overlapping with AWS `10.10.0.0/16`) and RFC 5737 documentation CIDRs for default NSG rules.

## Safety Controls

- **NSG attached to subnet:** `azurerm_subnet_network_security_group_association.main` binds the NSG directly to the subnet.
- **Least-privilege rules:** Allows inbound HTTPS (`443`) only from `var.allowed_source_prefix` to the subnet prefix, and explicitly denies inbound SSH (`22`) from `*`.
- **Offline CI only:** `terraform init -backend=false`, `terraform fmt -check`, and `terraform validate` run in GitHub Actions. No `plan` or `apply` runs automatically.

```bash
cd terraform/azure
terraform fmt -check
terraform init -backend=false -input=false
terraform validate
```
