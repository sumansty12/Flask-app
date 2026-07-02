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
