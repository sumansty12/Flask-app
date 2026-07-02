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
