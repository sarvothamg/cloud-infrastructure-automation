"""Offline Terraform policy-as-code checker for the personal cloud lab."""
import ipaddress
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def extract_default_cidr(text, variable_name):
    pattern = rf'variable\s+"{re.escape(variable_name)}"\s*\{{[^}}]*?default\s*=\s*"([^"]+)"'
    match = re.search(pattern, text, re.DOTALL)
    if not match:
        raise ValueError(f"Default CIDR for variable '{variable_name}' not found")
    return ipaddress.ip_network(match.group(1), strict=True)


def check_terraform_dir(tf_root=None):
    base = Path(tf_root) if tf_root else ROOT / "terraform"
    findings = []

    aws_main = (base / "aws" / "main.tf").read_text(encoding="utf-8")
    aws_vars = (base / "aws" / "variables.tf").read_text(encoding="utf-8")
    azure_main = (base / "azure" / "main.tf").read_text(encoding="utf-8")
    azure_vars = (base / "azure" / "variables.tf").read_text(encoding="utf-8")

    # 1. No literal 0.0.0.0/0 defaults or inline CIDR blocks in AWS/Azure main.tf
    for label, content in (("aws/main.tf", aws_main), ("azure/main.tf", azure_main)):
        if '"0.0.0.0/0"' in content:
            findings.append(f"{label}: contains unrestricted 0.0.0.0/0 rule")

    # 2. AWS private subnet must disable public IP auto-assign
    if "map_public_ip_on_launch = false" not in aws_main:
        findings.append("aws/main.tf: subnet must set map_public_ip_on_launch = false")

    # 3. Azure NSG must be associated with the subnet
    if "azurerm_subnet_network_security_group_association" not in azure_main:
        findings.append("azure/main.tf: missing azurerm_subnet_network_security_group_association")

    # 4. Azure Allow rules must not use wildcard source_address_prefix = "*"
    for block in re.findall(r"security_rule\s*\{([^}]+)\}", azure_main):
        is_allow = re.search(r'access\s*=\s*"Allow"', block)
        is_wild_src = re.search(r'source_address_prefix\s*=\s*"\*"', block)
        if is_allow and is_wild_src:
            findings.append("azure/main.tf: Allow security_rule must not use source_address_prefix = '*'")

    # 5. AWS VPC and Azure VNet default CIDRs must not overlap
    aws_vpc = extract_default_cidr(aws_vars, "vpc_cidr")
    azure_vnet = extract_default_cidr(azure_vars, "vnet_address_space")
    if aws_vpc.overlaps(azure_vnet):
        findings.append(f"CIDR overlap detected between AWS ({aws_vpc}) and Azure ({azure_vnet})")

    # 6. Subnets must fall strictly inside their parent network
    aws_subnet = extract_default_cidr(aws_vars, "private_subnet_cidr")
    azure_subnet = extract_default_cidr(azure_vars, "subnet_address_prefix")
    if not aws_subnet.subnet_of(aws_vpc) or aws_subnet == aws_vpc:
        findings.append(f"AWS subnet ({aws_subnet}) is not a strict subnet of VPC ({aws_vpc})")
    if not azure_subnet.subnet_of(azure_vnet) or azure_subnet == azure_vnet:
        findings.append(f"Azure subnet ({azure_subnet}) is not a strict subnet of VNet ({azure_vnet})")

    return findings


def main():
    findings = check_terraform_dir()
    if findings:
        for item in findings:
            print(f"POLICY FAIL: {item}", file=sys.stderr)
        return 1
    print("POLICY PASS: All offline Terraform least-privilege and CIDR checks passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
