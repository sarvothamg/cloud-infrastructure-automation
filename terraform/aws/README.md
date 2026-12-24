# AWS Terraform Automation (Offline Validated Lab)

Least-privilege AWS network skeleton for personal portfolio validation. Uses `10.10.0.0/16` (non-overlapping with Azure `10.20.0.0/16`) and RFC 5737 documentation CIDRs for default security group rules.

## Safety Controls

- **Private subnet by default:** `map_public_ip_on_launch = false` with no internet gateway or public route.
- **Least-privilege security group:** HTTPS (`443`) only from/to explicit variables; `0.0.0.0/0` is rejected by variable validation and the offline policy checker.
- **Offline CI only:** `terraform init -backend=false`, `terraform fmt -check`, and `terraform validate` run in GitHub Actions. No `plan` or `apply` runs automatically.

```bash
cd terraform/aws
terraform fmt -check
terraform init -backend=false -input=false
terraform validate
```
