# AWS Ansible Automation (Offline Lab)

Contains [validate_aws_lab.yml](validate_aws_lab.yml), an offline compliance playbook that runs locally (`connection: local`) with no AWS credentials or API calls to verify fictional lab tagging and CIDR conventions.

```bash
ansible-playbook ansible/aws/validate_aws_lab.yml --syntax-check
ansible-playbook ansible/aws/validate_aws_lab.yml
```
