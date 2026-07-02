provider "aws" {
  region = "us-east-1"
}

resource "aws_s3_bucket" "codepipeline_bucket" {
  bucket = "lab-48-codepipeline-bucket-unique-id"
}

resource "aws_iam_role" "codepipeline_role" {
  name = "codepipeline-lab-48-role"
  assume_role_policy = <<EOF
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Action": "sts:AssumeRole",
      "Principal": { "Service": "codepipeline.amazonaws.com" },
      "Effect": "Allow"
    }
  ]
}
EOF
}

resource "aws_codepipeline" "pipeline" {
  name     = "lab-48-pipeline"
  role_arn = aws_iam_role.codepipeline_role.arn

  artifact_store {
    location = aws_s3_bucket.codepipeline_bucket.bucket
    type     = "S3"
  }

  stage {
    name = "Source"
    action {
      name             = "Source"
      category         = "Source"
      owner            = "AWS"
      provider         = "CodeCommit"
      version          = "1"
      output_artifacts = ["source_output"]
      configuration = {
        RepositoryName = "lab-46-repo"
        BranchName     = "main"
      }
    }
  }

  stage {
    name = "Build"
    action {
      name             = "Build"
      category         = "Build"
      owner            = "AWS"
      provider         = "CodeBuild"
      input_artifacts  = ["source_output"]
      output_artifacts = ["build_output"]
      version          = "1"
      configuration = {
        ProjectName = "lab-47-build"
      }
    }
  }
}
