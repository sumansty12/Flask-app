provider "aws" {
  region = "us-east-1"
}

resource "aws_glue_catalog_database" "athena_db" {
  name = "lab_57_database"
}

resource "aws_athena_workgroup" "example" {
  name = "lab_57_workgroup"
  configuration {
    result_configuration {
      output_location = "s3://my-datalake/athena-results/"
    }
  }
}
