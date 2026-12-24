import shutil
import tempfile
import unittest
from pathlib import Path

from policy_check.check_terraform import check_terraform_dir

ROOT = Path(__file__).resolve().parents[1]


class TerraformPolicyTests(unittest.TestCase):
    def test_repo_terraform_passes(self):
        self.assertEqual(check_terraform_dir(ROOT / "terraform"), [])

    def _copy_tf(self):
        tmp = tempfile.TemporaryDirectory()
        dest = Path(tmp.name) / "terraform"
        shutil.copytree(ROOT / "terraform", dest)
        return tmp, dest

    def test_detects_wildcard_azure_allow_rule(self):
        tmp, dest = self._copy_tf()
        try:
            az = dest / "azure" / "main.tf"
            az.write_text(
                az.read_text(encoding="utf-8").replace(
                    "source_address_prefix      = var.allowed_source_prefix",
                    'source_address_prefix      = "*"',
                ),
                encoding="utf-8",
            )
            findings = check_terraform_dir(dest)
            self.assertTrue(any("source_address_prefix = '*'" in f for f in findings))
        finally:
            tmp.cleanup()

    def test_detects_overlapping_cidrs(self):
        tmp, dest = self._copy_tf()
        try:
            az_vars = dest / "azure" / "variables.tf"
            az_vars.write_text(
                az_vars.read_text(encoding="utf-8").replace("10.20.0.0/16", "10.10.0.0/16"),
                encoding="utf-8",
            )
            findings = check_terraform_dir(dest)
            self.assertTrue(any("CIDR overlap" in f for f in findings))
        finally:
            tmp.cleanup()

    def test_detects_missing_nsg_association(self):
        tmp, dest = self._copy_tf()
        try:
            az = dest / "azure" / "main.tf"
            text = az.read_text(encoding="utf-8").split(
                'resource "azurerm_subnet_network_security_group_association"'
            )[0]
            az.write_text(text, encoding="utf-8")
            findings = check_terraform_dir(dest)
            self.assertTrue(any("azurerm_subnet_network_security_group_association" in f for f in findings))
        finally:
            tmp.cleanup()

    def test_detects_unrestricted_aws_cidr(self):
        tmp, dest = self._copy_tf()
        try:
            aws = dest / "aws" / "main.tf"
            aws.write_text(
                aws.read_text(encoding="utf-8").replace(
                    "cidr_blocks = var.allowed_ingress_cidrs",
                    'cidr_blocks = ["0.0.0.0/0"]',
                ),
                encoding="utf-8",
            )
            findings = check_terraform_dir(dest)
            self.assertTrue(any("0.0.0.0/0" in f for f in findings))
        finally:
            tmp.cleanup()


if __name__ == "__main__":
    unittest.main()
