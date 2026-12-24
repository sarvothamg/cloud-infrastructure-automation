"""Validate an offline, fictional multi-cloud IPv4 network plan."""
import argparse
import ipaddress
import json
import sys
from itertools import combinations
from pathlib import Path


def network(value):
    result = ipaddress.ip_network(value, strict=True)
    if result.version != 4:
        raise ValueError("Only IPv4 is supported")
    return result


def validate(plan):
    segments = plan["networks"]
    if not isinstance(segments, list) or not segments:
        raise ValueError("Provide a non-empty networks list")
    ids = set()
    parsed = []
    violations = []
    for item in segments:
        key = item["name"]
        if not isinstance(key, str) or not key.strip() or key in ids:
            raise ValueError("Network names must be non-empty and unique")
        ids.add(key)
        parent = network(item["cidr"])
        if not isinstance(item["subnets"], list) or not item["subnets"]:
            raise ValueError("Each network must contain a non-empty subnets list")
        subnets = [network(value) for value in item["subnets"]]
        for subnet in subnets:
            if not subnet.subnet_of(parent) or subnet == parent:
                violations.append({"type": "SUBNET_OUTSIDE_OR_EQUAL", "network": key, "cidr": str(subnet)})
        for left, right in combinations(subnets, 2):
            if left.overlaps(right):
                violations.append({"type": "SUBNET_OVERLAP", "network": key, "cidrs": [str(left), str(right)]})
        parsed.append((key, parent))
    for (left_key, left_net), (right_key, right_net) in combinations(parsed, 2):
        if left_net.overlaps(right_net):
            violations.append({"type": "NETWORK_OVERLAP", "networks": [left_key, right_key]})
    return {"network_count": len(parsed), "status": "BLOCKED" if violations else "READY",
            "violations": violations}


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("plan", type=Path)
    args = p.parse_args(argv)
    try:
        result = validate(json.loads(args.plan.read_text(encoding="utf-8")))
    except (OSError, ValueError, KeyError, TypeError) as exc:
        print(f"Invalid plan: {exc}", file=sys.stderr)
        return 2
    print(json.dumps(result, indent=2))
    return int(bool(result["violations"]))


if __name__ == "__main__":
    sys.exit(main())
