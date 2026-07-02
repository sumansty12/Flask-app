import os

BASE_DIR = "/home/ubuntu/flask_app/Flask-app/labs"

def write_file(path, content):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w") as f:
        f.write(content)

# Lab 46: Create CodeCommit Repository
lab_46_dir = os.path.join(BASE_DIR, "lab_46_codecommit")
write_file(os.path.join(lab_46_dir, "main.tf"), """\
provider "aws" {
  region = "us-east-1"
}

resource "aws_codecommit_repository" "repo" {
  repository_name = "lab-46-repo"
  description     = "This is the CodeCommit repository for Lab 46"
}
""")

# Lab 47: Configure CodeBuild
lab_47_dir = os.path.join(BASE_DIR, "lab_47_codebuild")
write_file(os.path.join(lab_47_dir, "main.tf"), """\
provider "aws" {
  region = "us-east-1"
}

resource "aws_iam_role" "codebuild_role" {
  name = "codebuild-lab-47-role"
  assume_role_policy = <<EOF
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Action": "sts:AssumeRole",
      "Principal": { "Service": "codebuild.amazonaws.com" },
      "Effect": "Allow"
    }
  ]
}
EOF
}

resource "aws_codebuild_project" "project" {
  name          = "lab-47-build"
  description   = "CodeBuild project for Lab 47"
  build_timeout = "5"
  service_role  = aws_iam_role.codebuild_role.arn

  artifacts {
    type = "NO_ARTIFACTS"
  }

  environment {
    compute_type                = "BUILD_GENERAL1_SMALL"
    image                       = "aws/codebuild/standard:5.0"
    type                        = "LINUX_CONTAINER"
    image_pull_credentials_type = "CODEBUILD"
  }

  source {
    type            = "GITHUB"
    location        = "https://github.com/example/example.git"
    git_clone_depth = 1
  }
}
""")

# Lab 48: Deploy with CodePipeline
lab_48_dir = os.path.join(BASE_DIR, "lab_48_codepipeline")
write_file(os.path.join(lab_48_dir, "main.tf"), """\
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
""")

# Lab 53: Create VPC with Terraform
lab_53_dir = os.path.join(BASE_DIR, "lab_53_vpc")
write_file(os.path.join(lab_53_dir, "main.tf"), """\
provider "aws" {
  region = "us-east-1"
}

resource "aws_vpc" "main" {
  cidr_block = "10.0.0.0/16"
  enable_dns_support   = true
  enable_dns_hostnames = true
  tags = { Name = "lab-53-vpc" }
}

resource "aws_subnet" "public" {
  vpc_id                  = aws_vpc.main.id
  cidr_block              = "10.0.1.0/24"
  map_public_ip_on_launch = true
  tags = { Name = "lab-53-public-subnet" }
}

resource "aws_internet_gateway" "igw" {
  vpc_id = aws_vpc.main.id
  tags = { Name = "lab-53-igw" }
}

resource "aws_route_table" "public_rt" {
  vpc_id = aws_vpc.main.id
  route {
    cidr_block = "0.0.0.0/0"
    gateway_id = aws_internet_gateway.igw.id
  }
}

resource "aws_route_table_association" "public_assoc" {
  subnet_id      = aws_subnet.public.id
  route_table_id = aws_route_table.public_rt.id
}
""")

# Lab 54: Deploy Full Infrastructure Stack
lab_54_dir = os.path.join(BASE_DIR, "lab_54_full_stack")
write_file(os.path.join(lab_54_dir, "main.tf"), """\
provider "aws" {
  region = "us-east-1"
}

resource "aws_vpc" "app_vpc" {
  cidr_block = "10.1.0.0/16"
}

resource "aws_subnet" "app_subnet" {
  vpc_id                  = aws_vpc.app_vpc.id
  cidr_block              = "10.1.1.0/24"
  map_public_ip_on_launch = true
}

resource "aws_security_group" "web_sg" {
  vpc_id = aws_vpc.app_vpc.id
  ingress {
    from_port   = 80
    to_port     = 80
    protocol    = "tcp"
    cidr_blocks = ["0.0.0.0/0"]
  }
  egress {
    from_port   = 0
    to_port     = 0
    protocol    = "-1"
    cidr_blocks = ["0.0.0.0/0"]
  }
}

data "aws_ami" "amazon_linux" {
  most_recent = true
  owners      = ["amazon"]
  filter {
    name   = "name"
    values = ["amzn2-ami-hvm-*-x86_64-gp2"]
  }
}

resource "aws_instance" "web" {
  ami           = data.aws_ami.amazon_linux.id
  instance_type = "t2.micro"
  subnet_id     = aws_subnet.app_subnet.id
  vpc_security_group_ids = [aws_security_group.web_sg.id]
  tags = { Name = "lab-54-web-server" }
}
""")

# Lab 55: Create S3 Data Lake
lab_55_dir = os.path.join(BASE_DIR, "lab_55_data_lake")
write_file(os.path.join(lab_55_dir, "main.tf"), """\
provider "aws" {
  region = "us-east-1"
}

resource "random_id" "bucket_id" {
  byte_length = 4
}

resource "aws_s3_bucket" "data_lake" {
  bucket = "my-datalake-${random_id.bucket_id.hex}"
}

resource "aws_s3_object" "raw_zone" {
  bucket = aws_s3_bucket.data_lake.bucket
  key    = "raw/"
}

resource "aws_s3_object" "transformed_zone" {
  bucket = aws_s3_bucket.data_lake.bucket
  key    = "transformed/"
}

resource "aws_s3_object" "curated_zone" {
  bucket = aws_s3_bucket.data_lake.bucket
  key    = "curated/"
}
""")

# Lab 56: AWS Glue ETL Job
lab_56_dir = os.path.join(BASE_DIR, "lab_56_glue_etl")
write_file(os.path.join(lab_56_dir, "main.tf"), """\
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
""")
write_file(os.path.join(lab_56_dir, "etl_script.py"), """\
import sys
from awsglue.transforms import *
from awsglue.utils import getResolvedOptions
from pyspark.context import SparkContext
from awsglue.context import GlueContext
from awsglue.job import Job

sc = SparkContext()
glueContext = GlueContext(sc)
spark = glueContext.spark_session
job = Job(glueContext)

# Define source and target paths
source_path = "s3://my-datalake/raw/"
target_path = "s3://my-datalake/transformed/"

# Read from Raw Zone
datasource = glueContext.create_dynamic_frame.from_options(
    connection_type="s3",
    connection_options={"paths": [source_path]},
    format="csv",
    format_options={"withHeader": True}
)

# Apply Mapping (Transformation)
transformed_data = ApplyMapping.apply(
    frame=datasource,
    mappings=[("id", "string", "id", "int"), ("name", "string", "name", "string")]
)

# Write to Transformed Zone in Parquet
glueContext.write_dynamic_frame.from_options(
    frame=transformed_data,
    connection_type="s3",
    connection_options={"path": target_path},
    format="parquet"
)

job.commit()
""")

# Lab 57: Query with Athena
lab_57_dir = os.path.join(BASE_DIR, "lab_57_athena_query")
write_file(os.path.join(lab_57_dir, "main.tf"), """\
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
""")
write_file(os.path.join(lab_57_dir, "queries.sql"), """\
-- Create an external table from the transformed data
CREATE EXTERNAL TABLE IF NOT EXISTS lab_57_database.transformed_table (
  id INT,
  name STRING
)
STORED AS PARQUET
LOCATION 's3://my-datalake/transformed/'
tblproperties ("parquet.compress"="SNAPPY");

-- Sample query to retrieve data
SELECT * FROM lab_57_database.transformed_table LIMIT 10;
""")

# Lab 58: Build Data Pipeline
lab_58_dir = os.path.join(BASE_DIR, "lab_58_data_pipeline")
write_file(os.path.join(lab_58_dir, "main.tf"), """\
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
""")

# Lab 59: Train ML Model in SageMaker
lab_59_dir = os.path.join(BASE_DIR, "lab_59_sagemaker_train")
write_file(os.path.join(lab_59_dir, "train_model.py"), """\
import sagemaker
from sagemaker import image_uris
from sagemaker.estimator import Estimator
import boto3

# Initialize SageMaker session
sagemaker_session = sagemaker.Session()
role = "arn:aws:iam::123456789012:role/SageMakerExecutionRole"
region = boto3.Session().region_name

# Retrieve XGBoost image
container = image_uris.retrieve("xgboost", region, "1.2-1")

# Define S3 paths for training data and model output
train_data = "s3://my-datalake/transformed/train.csv"
output_path = "s3://my-datalake/models/"

# Initialize Estimator
xgb_model = Estimator(
    image_uri=container,
    role=role,
    instance_count=1,
    instance_type="ml.m5.large",
    output_path=output_path,
    sagemaker_session=sagemaker_session
)

# Set hyperparameters
xgb_model.set_hyperparameters(
    max_depth=5,
    eta=0.2,
    gamma=4,
    min_child_weight=6,
    subsample=0.8,
    objective="binary:logistic",
    num_round=100
)

# Start training job
if __name__ == "__main__":
    print("Starting SageMaker Training Job...")
    xgb_model.fit({"train": train_data})
    print("Training Job completed.")
""")

# Lab 60: Deploy Endpoint
lab_60_dir = os.path.join(BASE_DIR, "lab_60_sagemaker_deploy")
write_file(os.path.join(lab_60_dir, "deploy_endpoint.py"), """\
import sagemaker
import boto3

# Initialize session
sagemaker_session = sagemaker.Session()

# The model data path (usually output from training job)
model_data = "s3://my-datalake/models/xgboost-model/output/model.tar.gz"
role = "arn:aws:iam::123456789012:role/SageMakerExecutionRole"
container = sagemaker.image_uris.retrieve("xgboost", boto3.Session().region_name, "1.2-1")

# Create Model object
xgb_model = sagemaker.model.Model(
    image_uri=container,
    model_data=model_data,
    role=role,
    sagemaker_session=sagemaker_session
)

# Deploy to real-time endpoint
if __name__ == "__main__":
    print("Deploying SageMaker Endpoint...")
    predictor = xgb_model.deploy(
        initial_instance_count=1,
        instance_type="ml.t2.medium",
        endpoint_name="lab-60-xgboost-endpoint"
    )
    print("Endpoint deployed successfully.")
""")

# Lab 61: Build Prediction API
lab_61_dir = os.path.join(BASE_DIR, "lab_61_prediction_api")
write_file(os.path.join(lab_61_dir, "main.tf"), """\
provider "aws" {
  region = "us-east-1"
}

resource "aws_iam_role" "lambda_exec" {
  name = "lambda_sagemaker_exec_role"
  assume_role_policy = <<EOF
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Action": "sts:AssumeRole",
      "Principal": { "Service": "lambda.amazonaws.com" },
      "Effect": "Allow"
    }
  ]
}
EOF
}

resource "aws_lambda_function" "predict" {
  filename      = "lambda_function.zip"
  function_name = "lab_61_prediction_api"
  role          = aws_iam_role.lambda_exec.arn
  handler       = "lambda_function.lambda_handler"
  runtime       = "python3.9"
}

resource "aws_api_gateway_rest_api" "predict_api" {
  name = "PredictionAPI"
}
""")
write_file(os.path.join(lab_61_dir, "lambda_function.py"), """\
import json
import boto3

# Initialize SageMaker runtime client
sagemaker_runtime = boto3.client("sagemaker-runtime")

ENDPOINT_NAME = "lab-60-xgboost-endpoint"

def lambda_handler(event, context):
    try:
        body = json.loads(event["body"])
        features = body.get("features", "")
        
        # Invoke SageMaker Endpoint
        response = sagemaker_runtime.invoke_endpoint(
            EndpointName=ENDPOINT_NAME,
            ContentType="text/csv",
            Body=features
        )
        
        result = response["Body"].read().decode("utf-8")
        
        return {
            "statusCode": 200,
            "body": json.dumps({"prediction": result})
        }
    except Exception as e:
        return {
            "statusCode": 500,
            "body": json.dumps({"error": str(e)})
        }
""")

# Lab 62: Create Bedrock AI Chatbot
lab_62_dir = os.path.join(BASE_DIR, "lab_62_bedrock_chatbot")
write_file(os.path.join(lab_62_dir, "chatbot.py"), """\
import boto3
import json

def get_bedrock_response(prompt):
    # Initialize the Bedrock client
    bedrock = boto3.client("bedrock-runtime", region_name="us-east-1")
    
    # Example using Anthropic Claude model on Bedrock
    model_id = "anthropic.claude-v2"
    
    body = json.dumps({
        "prompt": f"\\n\\nHuman: {prompt}\\n\\nAssistant:",
        "max_tokens_to_sample": 300,
        "temperature": 0.5,
        "top_p": 1,
    })
    
    try:
        response = bedrock.invoke_model(
            body=body,
            modelId=model_id,
            accept="application/json",
            contentType="application/json"
        )
        
        response_body = json.loads(response.get("body").read())
        return response_body.get("completion")
    
    except Exception as e:
        return f"Error invoking Bedrock: {str(e)}"

if __name__ == "__main__":
    print("Welcome to the Bedrock AI Chatbot (Lab 62)!")
    while True:
        user_input = input("You: ")
        if user_input.lower() in ["quit", "exit"]:
            break
        
        response = get_bedrock_response(user_input)
        print(f"Assistant: {response}")
""")

print("All labs generated successfully in " + BASE_DIR)
