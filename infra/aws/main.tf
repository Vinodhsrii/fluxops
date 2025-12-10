terraform {
  required_version = ">= 1.0.0"

  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.0"
    }
  }
}

provider "aws" {
  region = var.region
}

resource "aws_vpc" "fluxops_vpc" {
  cidr_block = "10.0.0.0/16"
  tags = {
    Name = "fluxops-vpc"
  }
}

resource "aws_subnet" "fluxops_subnet" {
  vpc_id                  = aws_vpc.fluxops_vpc.id
  cidr_block              = "10.0.1.0/24"
  map_public_ip_on_launch = true

  tags = {
    Name = "fluxops-subnet"
  }
}

output "vpc_id" {
  value = aws_vpc.fluxops_vpc.id
}

output "subnet_id" {
  value = aws_subnet.fluxops_subnet.id
}
