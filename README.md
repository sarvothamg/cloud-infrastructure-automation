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

## Featured project: Offline Multi-cloud Network Planning Lab

- [Python lab and usage](python/README.md)
- [Fictional network plan](examples/network_plan.json)
- [Automated tests](tests/test_network_plan.py)

Run `python -m unittest discover -s tests -v` from the repository root. The planner does not use a cloud account or deploy anything.

## Terraform examples and safety

The AWS and Azure directories are separate introductory network skeletons, not complete live cloud deployments. They use non-overlapping private CIDRs, restricted security rules, a private AWS subnet, and an Azure subnet associated with its NSG. The localhost Ansible playbooks validate fictional lab assumptions. CI uses Terraform formatting, initialization without a backend, validation, Python tests and offline Ansible checks; it never runs Terraform plan or apply or connects to cloud accounts. Do not apply these examples to live infrastructure without an authorized personal lab, independent review and cost controls.

## Personal automation and AI workflow labs

[Seven offline lab prototypes](personal_ai_labs/README.md): job ranking, infrastructure triage, personal planning, SQLite retrieval, interview practice, a static job dashboard, and a fail-closed [Kestra workflow example](kestra/migration_review.yml). They use synthetic data, no live accounts or models. The Kestra flow requires separate runtime validation.
