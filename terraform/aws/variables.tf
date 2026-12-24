variable "aws_region" {
  description = "AWS region for personal lab configuration"
  type        = string
  default     = "us-east-1"

  validation {
    condition     = can(regex("^[a-z]{2}-[a-z]+-[0-9]+$", var.aws_region))
    error_message = "aws_region must be a valid AWS region identifier (for example, us-east-1)."
  }
}

variable "environment" {
  description = "Environment label"
  type        = string
  default     = "lab"

  validation {
    condition     = contains(["lab", "dev", "staging"], var.environment)
    error_message = "environment must be one of: lab, dev, staging."
  }
}

variable "vpc_cidr" {
  description = "Non-overlapping VPC CIDR block (distinct from Azure 10.20.0.0/16)"
  type        = string
  default     = "10.10.0.0/16"

  validation {
    condition     = can(cidrhost(var.vpc_cidr, 0))
    error_message = "vpc_cidr must be a valid IPv4 CIDR block."
  }
}

variable "private_subnet_cidr" {
  description = "Private application subnet CIDR block within vpc_cidr"
  type        = string
  default     = "10.10.1.0/24"

  validation {
    condition     = can(cidrhost(var.private_subnet_cidr, 0))
    error_message = "private_subnet_cidr must be a valid IPv4 CIDR block."
  }
}

variable "allowed_ingress_cidrs" {
  description = "Restricted HTTPS ingress CIDR blocks (RFC 5737 documentation range default)"
  type        = list(string)
  default     = ["192.0.2.0/24"]

  validation {
    condition     = length(var.allowed_ingress_cidrs) > 0 && !contains(var.allowed_ingress_cidrs, "0.0.0.0/0")
    error_message = "allowed_ingress_cidrs must be non-empty and must not contain 0.0.0.0/0."
  }
}

variable "allowed_egress_cidrs" {
  description = "Restricted HTTPS egress CIDR blocks (RFC 5737 documentation range default)"
  type        = list(string)
  default     = ["203.0.113.0/24"]

  validation {
    condition     = length(var.allowed_egress_cidrs) > 0 && !contains(var.allowed_egress_cidrs, "0.0.0.0/0")
    error_message = "allowed_egress_cidrs must be non-empty and must not contain 0.0.0.0/0."
  }
}

variable "instance_type" {
  description = "Reference EC2 instance type (no compute instance is deployed)"
  type        = string
  default     = "t3.micro"
}
