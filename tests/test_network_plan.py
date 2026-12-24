import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from cloud_lab.network_plan import validate

ROOT = Path(__file__).resolve().parents[1]

class NetworkPlanTests(unittest.TestCase):
    def setUp(self):
        self.plan = json.loads((ROOT / "examples/network_plan.json").read_text())

    def test_valid(self):
        self.assertEqual(validate(self.plan), {"network_count": 2, "status": "READY", "violations": []})

    def test_network_overlap(self):
        self.plan["networks"][1]["cidr"] = "192.0.2.0/24"
        self.assertIn("NETWORK_OVERLAP", [v["type"] for v in validate(self.plan)["violations"]])

    def test_subnet_overlap(self):
        self.plan["networks"][0]["subnets"].append("192.0.2.0/27")
        self.assertIn("SUBNET_OVERLAP", [v["type"] for v in validate(self.plan)["violations"]])

    def test_subnet_outside(self):
        self.plan["networks"][0]["subnets"] = ["203.0.113.0/26"]
        self.assertEqual(validate(self.plan)["violations"][0]["type"], "SUBNET_OUTSIDE_OR_EQUAL")

    def test_equal_subnet(self):
        self.plan["networks"][0]["subnets"] = ["192.0.2.0/24"]
        self.assertEqual(validate(self.plan)["status"], "BLOCKED")

    def test_duplicate_names(self):
        self.plan["networks"][1]["name"] = self.plan["networks"][0]["name"]
        with self.assertRaises(ValueError):
            validate(self.plan)

    def test_invalid_cidr(self):
        for bad in ("192.0.2.1/24", "not-a-network", "2001:db8::/32"):
            with self.subTest(bad=bad):
                self.plan["networks"][0]["cidr"] = bad
                with self.assertRaises(ValueError):
                    validate(self.plan)

    def test_cli(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "plan.json"
            for data, expected in [(self.plan, 0), ({"networks": []}, 2)]:
                path.write_text(json.dumps(data))
                result = subprocess.run([sys.executable, "-m", "cloud_lab.network_plan", str(path)],
                                        capture_output=True, text=True, cwd=ROOT)
                self.assertEqual(result.returncode, expected)
            self.plan["networks"][0]["subnets"].append("192.0.2.0/27")
            path.write_text(json.dumps(self.plan))
            result = subprocess.run([sys.executable, "-m", "cloud_lab.network_plan", str(path)],
                                    capture_output=True, text=True, cwd=ROOT)
            self.assertEqual(result.returncode, 1)

if __name__ == "__main__":
    unittest.main()
