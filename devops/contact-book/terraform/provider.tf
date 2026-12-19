# provider.tf — Tells Terraform to use AWS
terraform {
  backend "s3" {
    bucket = "contact-book-tfstate-<ACCOUNT_ID>" # your S3 bucket for Terraform state
    key    = "terraform.tfstate"
    region = "us-east-1"
  }

  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.0"
    }
  }
  required_version = ">= 1.0"
}

provider "aws" {
  region = var.aws_region
}