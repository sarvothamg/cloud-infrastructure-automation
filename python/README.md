# Python: Multi-cloud CIDR planning lab

The [cloud_lab module](../cloud_lab/network_plan.py) validates synthetic IPv4 network layouts before provisioning. It rejects overlapping network ranges, overlapping subnets, subnets outside their network, duplicate network names and malformed CIDRs. No cloud account, cloud SDK or third-party dependency is required.

From the repository root:

```bash
python -m unittest discover -s tests -v
python -m cloud_lab.network_plan examples/network_plan.json
```

The example uses documentation-only address ranges. Exit codes: 0 = ready under these checks; 1 = overlap or containment violations; 2 = invalid input. This is not a provider-specific IP allocation or security-policy validator. It assumes planned networks may need to communicate, so overlaps are treated as blockers. It does not deploy infrastructure.
