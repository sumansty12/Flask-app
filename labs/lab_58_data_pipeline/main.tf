provider "aws" {
  region = "us-east-1"
}

resource "aws_glue_workflow" "data_pipeline" {
  name = "lab_58_pipeline"
}

resource "aws_glue_trigger" "start_trigger" {
  name          = "lab-58-start-trigger"
  type          = "ON_DEMAND"
  workflow_name = aws_glue_workflow.data_pipeline.name

  actions {
    job_name = "lab-56-etl-job"
  }
}
