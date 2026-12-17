resource "docker_image" "student_app" {
  name = "${var.image_name}:latest"

  build {
    context    = abspath("${path.module}/..")
    dockerfile = "Dockerfile"
  }
}

resource "docker_network" "student_network" {
  name = "${var.container_name}-network"
}

resource "docker_volume" "student_data" {
  name = "${var.container_name}-data"
}

resource "docker_container" "student_app" {
  name  = var.container_name
  image = docker_image.student_app.image_id

  ports {
    internal = 5000
    external = var.host_port
  }

  networks_advanced {
    name = docker_network.student_network.name
  }

  env = [
    "PORT=5000",
    "DATABASE_PATH=/app/data/students.db",
    "SECRET_KEY=terraform-local-demo-key"
  ]

  volumes {
    volume_name    = docker_volume.student_data.name
    container_path = "/app/data"
  }
}