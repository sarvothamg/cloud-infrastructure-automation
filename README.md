# Cloud Infrastructure Automation

Cloud infrastructure automation examples using Terraform, Ansible, Python, AWS, and Azure.

This repository demonstrates Infrastructure as Code (IaC), cloud provisioning, configuration management, and automation practices.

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

The AWS and Azure directories are separate introductory network skeletons, not complete live cloud deployments. They use overlapping private CIDRs, so do not connect them without replanning. The AWS subnet named public has no internet gateway or public route; Azure NSG is not associated with a subnet. The original security group rules are permissive examples, not recommended defaults for live environments. Do not apply these examples without review, narrower access controls, personal lab authorization, and cost controls. CI uses `terraform init -backend=false` and `terraform validate` only; it does not run plan or apply. Ansible sections remain placeholders.
