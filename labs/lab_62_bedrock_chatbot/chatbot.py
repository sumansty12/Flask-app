import boto3
import json

def get_bedrock_response(prompt):
    # Initialize the Bedrock client
    bedrock = boto3.client("bedrock-runtime", region_name="us-east-1")
    
    # Example using Anthropic Claude model on Bedrock
    model_id = "anthropic.claude-v2"
    
    body = json.dumps({
        "prompt": f"\n\nHuman: {prompt}\n\nAssistant:",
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
