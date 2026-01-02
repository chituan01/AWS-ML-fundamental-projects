import json
import boto3
import base64
import urllib

s3 = boto3.client('s3')

def lambda_handler(event, context):
    """A function to serialize target data from S3"""
    key = urllib.parse.unquote_plus(event['s3_key'], encoding='utf-8')
    bucket = event['s3_bucket']

    local_path = '/tmp/image.png'
    s3.download_file(bucket, key, local_path)
    
    with open("/tmp/image.png", "rb") as f:
        image_data = base64.b64encode(f.read())

    print("Event:", event.keys())
    return {
        'statusCode': 200,
        'body': {
            "image_data": image_data,
            "s3_bucket": bucket,
            "s3_key": key,
            "inferences": []
        }
    }