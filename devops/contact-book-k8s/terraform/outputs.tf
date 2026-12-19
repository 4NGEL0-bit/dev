# ============================================
# outputs.tf - Output Values
# ============================================
# These values are displayed after terraform apply
# Useful for getting connection info

output "cluster_name" {
  description = "Name of the Kind cluster"
  value       = kind_cluster.contact_book.name
}

output "kubeconfig_path" {
  description = "Path to the kubeconfig file"
  value       = kind_cluster.contact_book.kubeconfig_path
}

output "app_namespace" {
  description = "Kubernetes namespace where app is deployed"
  value       = kubernetes_namespace.app.metadata[0].name
}

output "app_url" {
  description = "URL to access the application"
  value       = "http://localhost:${var.node_port}"
}

output "docker_image" {
  description = "Docker image name and tag"
  value       = "${var.docker_image_name}:${var.docker_image_tag}"
}

output "replicas" {
  description = "Number of pod replicas"
  value       = var.app_replicas
}

output "kubectl_commands" {
  description = "Useful kubectl commands"
  value = <<-EOT
    
    ========================================
    USEFUL COMMANDS:
    ========================================
    
    # View all pods:
    kubectl get pods -n ${var.app_namespace}
    
    # View all services:
    kubectl get services -n ${var.app_namespace}
    
    # View pod logs:
    kubectl logs -n ${var.app_namespace} -l app=${var.app_name}
    
    # Describe deployment:
    kubectl describe deployment ${var.app_name} -n ${var.app_namespace}
    
    # Access the app:
    Start-Process "http://localhost:${var.node_port}"
    
  EOT
}
