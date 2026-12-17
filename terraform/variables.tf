variable "image_name" {
  description = "Local Docker image name for the student application"
  type        = string
  default     = "student-management-terraform"
}

variable "container_name" {
  description = "Name of the application container"
  type        = string
  default     = "student-management-terraform"
}

variable "host_port" {
  description = "Host port mapped to the Flask app's port 5000"
  type        = number
  default     = 5002
}
