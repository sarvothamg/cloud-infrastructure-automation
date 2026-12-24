output "vpc_id" {
  description = "ID of the lab VPC"
  value       = aws_vpc.main.id
}

output "private_subnet_id" {
  description = "ID of the private application subnet"
  value       = aws_subnet.private_app.id
}

output "security_group_id" {
  description = "ID of the least-privilege web security group"
  value       = aws_security_group.web.id
}
