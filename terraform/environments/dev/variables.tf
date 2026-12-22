variable "aws_region" {
  description = "AWS region"
  type        = string
}

variable "ecr_repositories" {
  description = "ECR repositories configuration"

  type = map(object({
    image_tag_mutability = optional(string, "IMMUTABLE")
    scan_on_push         = optional(bool, true)
  }))
}
