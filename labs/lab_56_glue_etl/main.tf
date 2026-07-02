provider "aws" {
  region = "us-east-1"
}

resource "aws_iam_role" "glue_role" {
  name = "AWSGlueServiceRole-lab56"
  assume_role_policy = <<EOF
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Action": "sts:AssumeRole",
      "Principal": { "Service": "glue.amazonaws.com" },
      "Effect": "Allow"
    }
  ]
}
EOF
}

resource "aws_iam_role_policy_attachment" "glue_service" {
  role       = aws_iam_role.glue_role.name
  policy_arn = "arn:aws:iam::aws:policy/service-role/AWSGlueServiceRole"
}

resource "aws_glue_job" "etl_job" {
  name     = "lab-56-etl-job"
  role_arn = aws_iam_role.glue_role.arn
  command {
    script_location = "s3://my-bucket/scripts/etl_script.py"
  }
}
