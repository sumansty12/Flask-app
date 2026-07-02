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
