# Multi-Cloud Lab Architecture

This architecture uses non-overlapping private CIDR blocks and least-privilege network rules for offline validation only (no live cloud deployments).

```mermaid
flowchart TB
    subgraph AWS["AWS Lab Network (10.10.0.0/16)"]
        AWS_SUB["Private App Subnet<br/>10.10.1.0/24<br/>(no public IP auto-assign)"]
        AWS_SG["Security Group<br/>HTTPS 443 only<br/>Ingress: 192.0.2.0/24<br/>Egress: 203.0.113.0/24"]
        AWS_SUB --- AWS_SG
    end

    subgraph Azure["Azure Lab Network (10.20.0.0/16)"]
        AZ_SUB["Private App Subnet<br/>10.20.1.0/24"]
        AZ_NSG["Network Security Group<br/>(associated to subnet)<br/>Allow 443: 198.51.100.0/24<br/>Deny 22: *"]
        AZ_SUB --- AZ_NSG
    end

    subgraph CI["Offline Validation Pipeline (GitHub Actions)"]
        TF["terraform fmt -check<br/>init -backend=false<br/>validate"]
        POL["Python Policy Checker<br/>(policy_check/check_terraform.py)"]
        ANS["Offline Ansible Lab<br/>(validate_aws_lab.yml,<br/>validate_azure_lab.yml)"]
    end

    TF -.-> AWS
    TF -.-> Azure
    POL -.-> AWS
    POL -.-> Azure
    ANS -.-> AWS
    ANS -.-> Azure
```

## Validation Rules Enforced Offline

- **Non-overlapping address spaces:** AWS `10.10.0.0/16` vs. Azure `10.20.0.0/16`.
- **Zero unrestricted allow rules:** Variable validation and `policy_check/check_terraform.py` block `0.0.0.0/0` and wildcard `source_address_prefix = "*"` allow rules.
- **Explicit NSG binding:** Azure NSG is explicitly associated with the subnet via `azurerm_subnet_network_security_group_association`.
- **No public IP auto-assign:** AWS subnet sets `map_public_ip_on_launch = false`.
- **Credential-free Ansible lab:** Localhost compliance playbooks verify metadata and CIDR conventions with zero cloud API calls.
