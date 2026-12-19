# ============================================
# variables.tf - Input Variables
# ============================================
# These are the configurable parameters for your deployment
# You can change these values without modifying the main code

variable "cluster_name" {
  description = "Name of the Kind Kubernetes cluster"
  type        = string
  default     = "contact-book-cluster"
}

variable "app_name" {
  description = "Name of the application"
  type        = string
  default     = "contact-book"
}

variable "app_namespace" {
  description = "Kubernetes namespace for the application"
  type        = string
  default     = "contact-book"
}

variable "app_replicas" {
  description = "Number of pod replicas to run"
  type        = number
  default     = 2
}

variable "container_port" {
  description = "Port the container listens on"
  type        = number
  default     = 3000
}

variable "node_port" {
  description = "NodePort to expose the service (30000-32767)"
  type        = number
  default     = 30000
}

variable "docker_image_name" {
  description = "Name for the Docker image"
  type        = string
  default     = "contact-book"
}

variable "docker_image_tag" {
  description = "Tag for the Docker image"
  type        = string
  default     = "latest"
}
