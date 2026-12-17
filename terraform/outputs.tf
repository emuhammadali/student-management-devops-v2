output "application_url" {
  value = "http://localhost:${var.host_port}"
}

output "container_name" {
  value = docker_container.student_app.name
}

output "network_name" {
  value = docker_network.student_network.name
}

output "volume_name" {
  value = docker_volume.student_data.name
}