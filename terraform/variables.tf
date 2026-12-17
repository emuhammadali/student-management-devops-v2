variable "image_name" {
  description = "Docker image name"
  type        = string
  default     = "student-management-v2-terraform"
}

variable "container_name" {
  description = "Docker container name"
  type        = string
  default     = "student-management-v2-tf"
}

variable "host_port" {
  description = "Application host port"
  type        = number
  default     = 5002
}