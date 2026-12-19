# variables.tf — Configurable values

variable "aws_region" {
  description = "AWS region where resources will be created"
  type        = string
  default     = "us-east-1"
}

variable "instance_type" {
  description = "EC2 instance type (t2.micro = free tier!)"
  type        = string
  default     = "t3.micro"
}

variable "key_name" {
  description = "Name of the SSH key pair created in AWS Console"
  type        = string
  default     = "contact-book-key"
}

variable "app_name" {
  description = "Name tag for all resources"
  type        = string
  default     = "contact-book"
}