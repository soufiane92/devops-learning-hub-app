provider "aws" {
  region = var.aws_region
}

module "ecr" {
  source = "../../modules/ecr"

  repositories = var.ecr_repositories
}
