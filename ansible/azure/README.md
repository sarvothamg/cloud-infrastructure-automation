# Azure Ansible Automation (Offline Lab)

Contains [validate_azure_lab.yml](validate_azure_lab.yml), an offline compliance playbook that runs locally (`connection: local`) with no Azure credentials or API calls to verify fictional lab tagging and CIDR conventions.

```bash
ansible-playbook ansible/azure/validate_azure_lab.yml --syntax-check
ansible-playbook ansible/azure/validate_azure_lab.yml
```
