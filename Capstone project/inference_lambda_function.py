import json

THRESHOLD = .93

def lambda_handler(event, context):
    inferences = json.loads(event["body"])
    meets_threshold = any(float(x) > THRESHOLD for x in inferences)
    
    if meets_threshold:
        pass
    else:
        raise Exception("THRESHOLD_CONFIDENCE_NOT_MET")

    return {
        'statusCode': 200,
        'body': json.dumps(event)
    }