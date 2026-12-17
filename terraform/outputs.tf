output "application_url" {
  description = "URL of the locally provisioned Student Management System"
  value       = "http://localhost:${var.host_port}"
}

output "container_name" {
  value = docker_container.student_app.name
}

output "network_name" {
  value = docker_network.student_network.name
}
