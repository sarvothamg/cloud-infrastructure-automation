locals {
  common_tags = {
    Environment = var.environment
    ManagedBy   = "terraform"
    Portfolio   = "personal-lab"
  }
}

resource "aws_vpc" "main" {
  cidr_block           = var.vpc_cidr
  enable_dns_hostnames = true
  enable_dns_support   = true

  tags = merge(local.common_tags, {
    Name = "lab-aws-vpc"
  })
}

resource "aws_subnet" "private_app" {
  vpc_id                  = aws_vpc.main.id
  cidr_block              = var.private_subnet_cidr
  map_public_ip_on_launch = false

  tags = merge(local.common_tags, {
    Name = "lab-aws-private-app-subnet"
    Tier = "private"
  })
}

resource "aws_security_group" "web" {
  name        = "lab-web-least-privilege-sg"
  description = "Allow restricted HTTPS traffic only; no unrestricted ingress or egress"
  vpc_id      = aws_vpc.main.id

  ingress {
    description = "Allow HTTPS from approved lab CIDR ranges only"
    from_port   = 443
    to_port     = 443
    protocol    = "tcp"
    cidr_blocks = var.allowed_ingress_cidrs
  }

  egress {
    description = "Allow HTTPS egress to approved lab CIDR ranges only"
    from_port   = 443
    to_port     = 443
    protocol    = "tcp"
    cidr_blocks = var.allowed_egress_cidrs
  }

  tags = merge(local.common_tags, {
    Name = "lab-web-least-privilege-sg"
  })
}
