# ============================================
# provider.tf - Terraform Providers Configuration
# ============================================
# This file defines WHICH tools Terraform will use:
# 1. Kind - to create the Kubernetes cluster
# 2. Kubernetes - to deploy apps into the cluster
# 3. Docker - to build container images

terraform {
  required_version = ">= 1.0.0"
  
  required_providers {
    # Kind provider - creates local K8s clusters
    kind = {
      source  = "tehcyx/kind"
      version = "~> 0.6.0"
    }
    
    # Kubernetes provider - manages K8s resources
    kubernetes = {
      source  = "hashicorp/kubernetes"
      version = "~> 2.36.0"
    }
    
    # Docker provider - builds images
    docker = {
      source  = "kreuzwerker/docker"
      version = "~> 3.6.2"
    }

    # Null provider - for running local commands
    null = {
      source  = "hashicorp/null"
      version = "~> 3.2.0"
    }
  }
}

# ============================================
# Provider Configurations
# ============================================

# Kind provider (no config needed)
provider "kind" {}

# Docker provider - connects to local Docker
provider "docker" {
  host = "npipe:////.//pipe//docker_engine"
}

# Kubernetes provider - will connect to the Kind cluster
# The cluster config is set AFTER the cluster is created
provider "kubernetes" {
  config_path = kind_cluster.contact_book.kubeconfig_path
}
