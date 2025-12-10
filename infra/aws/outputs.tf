output "vpc_id" {
  value = aws_vpc.fluxops_vpc.id
}

output "subnet_id" {
  value = aws_subnet.fluxops_subnet.id
}
