import boto3
import base64
import json

runtime = boto3.client('sagemaker-runtime')

ENDPOINT_NAME = "image-classification-2025-08-10-12-20-42-083"

def lambda_handler(event, context):
    image_data = base64.b64decode(event['image_data'])
    response = runtime.invoke_endpoint(
        EndpointName=ENDPOINT_NAME,
        ContentType='image/png',
        Body=image_data
    )

    result = response['Body'].read().decode('utf-8')
    event['inferences'] = result

    return {
        'statusCode': 200,
        'body': result
    }