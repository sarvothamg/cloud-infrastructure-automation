# Cloud Infrastructure Automation

Cloud infrastructure automation examples using Terraform, Ansible, Python, AWS, and Azure.

This repository demonstrates Infrastructure as Code (IaC), cloud provisioning, configuration management, and automation practices.

> **Offline personal lab only:** Uses non-overlapping private CIDRs (`10.10.0.0/16` AWS, `10.20.0.0/16` Azure) and RFC 5737 documentation ranges (`192.0.2.0/24`, `198.51.100.0/24`, `203.0.113.0/24`). No live cloud accounts, credentials, or deployments are used.

See [docs/architecture.md](docs/architecture.md) for the multi-cloud Mermaid architecture diagram and offline validation pipeline (Terraform `fmt`/`validate`, Python policy-as-code checks in `policy_check/`, and localhost Ansible compliance playbooks under `ansible/`).

## Technologies

- Terraform
- AWS
- Microsoft Azure
- Ansible
- Python
- YAML

## Areas Covered

- Infrastructure Provisioning
- Cloud Networking
- Compute Automation
- Configuration Management
- Automation Scripts
