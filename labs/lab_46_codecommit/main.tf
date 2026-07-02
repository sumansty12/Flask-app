provider "aws" {
  region = "us-east-1"
}

resource "aws_codecommit_repository" "repo" {
  repository_name = "lab-46-repo"
  description     = "This is the CodeCommit repository for Lab 46"
}
