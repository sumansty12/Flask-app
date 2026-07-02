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
