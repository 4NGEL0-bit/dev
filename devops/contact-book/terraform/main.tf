# main.tf — Infrastructure definition

# ============================================
# 1. Find the latest Amazon Linux 2 AMI
# ============================================
# AMI = Amazon Machine Image (the OS for our server)
# We use a data source to FIND the latest one automatically
data "aws_ami" "amazon_linux_2" {
  most_recent = true
  owners      = ["amazon"]

  filter {
    name   = "name"
    values = ["amzn2-ami-hvm-*-x86_64-gp2"]
  }

  filter {
    name   = "virtualization-type"
    values = ["hvm"]
  }
}

# ============================================
# 2. Security Group (Firewall rules)
# ============================================
# Controls what traffic can reach our server
resource "aws_security_group" "app_sg" {
  name        = "${var.app_name}-sg"
  description = "Security group for ${var.app_name} - allows SSH and app traffic"

  # Rule 1: Allow SSH (port 22) - for debugging
  ingress {
    description = "SSH access"
    from_port   = 22
    to_port     = 22
    protocol    = "tcp"
    cidr_blocks = ["0.0.0.0/0"]
  }

  # Rule 2: Allow our app (port 3000)
  ingress {
    description = "Contact Book app"
    from_port   = 3000
    to_port     = 3000
    protocol    = "tcp"
    cidr_blocks = ["0.0.0.0/0"]
  }

  # Rule 3: Allow HTTP (port 80) - standard web
  ingress {
    description = "HTTP"
    from_port   = 80
    to_port     = 80
    protocol    = "tcp"
    cidr_blocks = ["0.0.0.0/0"]
  }

  # Rule 4: Allow ALL outbound traffic
  egress {
    description = "All outbound traffic"
    from_port   = 0
    to_port     = 0
    protocol    = "-1"
    cidr_blocks = ["0.0.0.0/0"]
  }

  tags = {
    Name = "${var.app_name}-sg"
  }
}

# ============================================
# 3. EC2 Instance (Our server!)
# ============================================
resource "aws_instance" "app_server" {
  ami                    = data.aws_ami.amazon_linux_2.id
  instance_type          = var.instance_type
  key_name               = var.key_name
  vpc_security_group_ids = [aws_security_group.app_sg.id]

  # user_data = script that runs AUTOMATICALLY when the server starts
  user_data = file("user_data.sh")

  # Give it a recognizable name in AWS Console
  tags = {
    Name        = "${var.app_name}-server"
    Environment = "production"
    ManagedBy   = "terraform"
  }
}