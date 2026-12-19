# ============================================
# main.tf - Main Infrastructure Definition
# ============================================
# This file creates:
# 1. Kind Kubernetes cluster
# 2. Docker image of our app
# 3. Kubernetes namespace
# 4. Kubernetes deployment (pods)
# 5. Kubernetes service (networking)

# ============================================
# 1. KIND CLUSTER
# ============================================
resource "kind_cluster" "contact_book" {
  name           = var.cluster_name
  wait_for_ready = true

  kind_config {
    kind        = "Cluster"
    api_version = "kind.x-k8s.io/v1alpha4"

    node {
      role = "control-plane"

      # Map port 30000 from cluster to localhost
      extra_port_mappings {
        container_port = var.node_port
        host_port      = var.node_port
        protocol       = "TCP"
      }
    }

    node {
      role = "worker"
    }
  }
}

# ============================================
# 2. BUILD DOCKER IMAGE
# ============================================
resource "docker_image" "contact_book" {
  name = "${var.docker_image_name}:${var.docker_image_tag}"

  build {
    context    = "${path.module}/../app"
    dockerfile = "Dockerfile"
    tag        = ["${var.docker_image_name}:${var.docker_image_tag}"]
  }

  triggers = {
    dir_sha1 = sha1(join("", [for f in fileset("${path.module}/../app", "**") : filesha1("${path.module}/../app/${f}")]))
  }
}

# ============================================
# 3. LOAD IMAGE INTO KIND CLUSTER
# ============================================
resource "null_resource" "load_image" {
  depends_on = [
    kind_cluster.contact_book,
    docker_image.contact_book
  ]

  provisioner "local-exec" {
    command = "kind load docker-image ${var.docker_image_name}:${var.docker_image_tag} --name ${var.cluster_name}"
  }

  triggers = {
    image_id = docker_image.contact_book.image_id
  }
}

# ============================================
# 4. KUBERNETES NAMESPACE
# ============================================
resource "kubernetes_namespace" "app" {
  depends_on = [kind_cluster.contact_book]

  metadata {
    name = var.app_namespace
    labels = {
      app         = var.app_name
      managed-by  = "terraform"
      environment = "development"
    }
  }
}

# ============================================
# 5. KUBERNETES DEPLOYMENT
# ============================================
resource "kubernetes_deployment" "contact_book" {
  depends_on = [
    kubernetes_namespace.app,
    null_resource.load_image
  ]

  metadata {
    name      = var.app_name
    namespace = kubernetes_namespace.app.metadata[0].name
    labels = {
      app = var.app_name
    }
  }

  spec {
    replicas = var.app_replicas

    selector {
      match_labels = {
        app = var.app_name
      }
    }

    template {
      metadata {
        labels = {
          app = var.app_name
        }
      }

      spec {
        container {
          name  = var.app_name
          image = "${var.docker_image_name}:${var.docker_image_tag}"
          image_pull_policy = "Never"

          port {
            container_port = var.container_port
          }

          resources {
            limits = {
              cpu    = "500m"
              memory = "256Mi"
            }
            requests = {
              cpu    = "100m"
              memory = "128Mi"
            }
          }

          liveness_probe {
            http_get {
              path = "/api/contacts"
              port = var.container_port
            }
            initial_delay_seconds = 10
            period_seconds        = 10
            timeout_seconds       = 5
            failure_threshold     = 3
          }

          readiness_probe {
            http_get {
              path = "/api/contacts"
              port = var.container_port
            }
            initial_delay_seconds = 5
            period_seconds        = 5
            timeout_seconds       = 3
            failure_threshold     = 3
          }
        }
      }
    }
  }
}

# ============================================
# 6. KUBERNETES SERVICE (NodePort)
# ============================================
resource "kubernetes_service" "contact_book" {
  depends_on = [kubernetes_deployment.contact_book]

  metadata {
    name      = var.app_name
    namespace = kubernetes_namespace.app.metadata[0].name
    labels = {
      app = var.app_name
    }
  }

  spec {
    type = "NodePort"

    selector = {
      app = var.app_name
    }

    port {
      port        = var.container_port
      target_port = var.container_port
      node_port   = var.node_port
      protocol    = "TCP"
    }
  }
}
