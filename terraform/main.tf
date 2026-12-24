# Terraform: provision an AWS EC2 instance to host the app (the "Terraform" and
# "AWS" topics). This is infrastructure-as-code — the server is described in a
# file, not clicked together by hand.
#
#   terraform init       # download the AWS provider
#   terraform plan        # preview what will be created
#   terraform apply       # create it (needs AWS credentials configured)
#   terraform destroy     # tear it down so you stop paying

terraform {
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.0"
    }
  }
}

variable "region" {
  type    = string
  default = "ap-south-1" # Mumbai
}

provider "aws" {
  region = var.region
}

# A security group that allows SSH (22) and the app port (5000).
resource "aws_security_group" "notes_api" {
  name        = "notes-api-sg"
  description = "Allow SSH and app traffic"

  ingress {
    description = "SSH"
    from_port   = 22
    to_port     = 22
    protocol    = "tcp"
    cidr_blocks = ["0.0.0.0/0"] # tighten to your IP in real use
  }

  ingress {
    description = "App"
    from_port   = 5000
    to_port     = 5000
    protocol    = "tcp"
    cidr_blocks = ["0.0.0.0/0"]
  }

  egress {
    from_port   = 0
    to_port     = 0
    protocol    = "-1"
    cidr_blocks = ["0.0.0.0/0"]
  }
}

resource "aws_instance" "notes_api" {
  ami           = "ami-0f5ee92e2d63afc18" # Ubuntu 22.04 in ap-south-1 (example)
  instance_type = "t2.micro"              # free-tier eligible

  vpc_security_group_ids = [aws_security_group.notes_api.id]

  tags = {
    Name = "notes-api"
  }
}

output "public_ip" {
  value       = aws_instance.notes_api.public_ip
  description = "SSH in and reach the app at this address on port 5000."
}
