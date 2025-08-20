import os
import json
import boto3

AWS_REGION = os.getenv("AWS_REGION", "us-east-1")

client = boto3.client(
    "bedrock-runtime",  # Düzgün client adı
    region_name=AWS_REGION,
    aws_access_key_id=os.getenv("AWS_ACCESS_KEY_ID"),
    aws_secret_access_key=os.getenv("AWS_SECRET_ACCESS_KEY")
)

def get_llm_response(prompt: str):
    # Sadəcə simulyasiya
    return f"You said: {prompt}"

