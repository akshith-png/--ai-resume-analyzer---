import boto3
import json
import uuid

s3 = boto3.client('s3')
textract = boto3.client('textract')
lambda_client = boto3.client('lambda')  # 👈 Add this

def lambda_handler(event, context):
    bucket = event['Records'][0]['s3']['bucket']['name']
    key = event['Records'][0]['s3']['object']['key']
    
    response = textract.detect_document_text(
        Document={'S3Object': {'Bucket': bucket, 'Name': key}}
    )
    
    full_text = " ".join([item['Text'] for item in response['Blocks'] if item['BlockType'] == 'LINE'])
    resume_id = str(uuid.uuid4())

    # 👇 Invoke Lambda #2 with extracted text
    payload = {
        "text": full_text,
        "resumeId": resume_id
    }

    lambda_client.invoke(
        FunctionName='ResumeScoringLambda',  # Replace with actual name
        InvocationType='Event',  # Async
        Payload=json.dumps(payload)
    )

    return {
        'statusCode': 200,
        'body': json.dumps({'message': 'Resume text extracted and sent for scoring', 'resumeId': resume_id})
    }