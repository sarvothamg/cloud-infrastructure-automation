variable "location" {
  description = "Azure region for personal lab configuration"
  type        = string
  default     = "East US"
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

variable "vnet_address_space" {
  description = "Non-overlapping VNet CIDR block (distinct from AWS 10.10.0.0/16)"
  type        = string
  default     = "10.20.0.0/16"

  validation {
    condition     = can(cidrhost(var.vnet_address_space, 0))
    error_message = "vnet_address_space must be a valid IPv4 CIDR block."
  }
}

variable "subnet_address_prefix" {
  description = "Private application subnet CIDR block within vnet_address_space"
  type        = string
  default     = "10.20.1.0/24"

  validation {
    condition     = can(cidrhost(var.subnet_address_prefix, 0))
    error_message = "subnet_address_prefix must be a valid IPv4 CIDR block."
  }
}

variable "allowed_source_prefix" {
  description = "Restricted HTTPS inbound source prefix (RFC 5737 documentation range default)"
  type        = string
  default     = "198.51.100.0/24"

  validation {
    condition     = can(cidrhost(var.allowed_source_prefix, 0)) && var.allowed_source_prefix != "0.0.0.0/0"
    error_message = "allowed_source_prefix must be a valid restricted CIDR block, not 0.0.0.0/0."
  }
}

variable "vm_size" {
  description = "Reference Azure VM size (no VM is deployed)"
  type        = string
  default     = "Standard_B1s"
}
