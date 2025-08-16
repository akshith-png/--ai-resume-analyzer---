import boto3
import json
import os

comprehend = boto3.client('comprehend')
dynamodb = boto3.resource('dynamodb')
table = dynamodb.Table(os.environ['DYNAMODB_TABLE'])

# Define keywords to score resumes
KEYWORDS = ['Python', 'AWS', 'Lambda', 'DynamoDB', 'API Gateway', 'React', 'Machine Learning']

def lambda_handler(event, context):
    body = json.loads(event['body'])
    text = body['text']
    resume_id = body['resumeId']
    
    # Extract entities using Comprehend
    entities_response = comprehend.detect_entities(Text=text, LanguageCode='en')
    entities = [e['Text'] for e in entities_response['Entities']]
    
    # Score resume based on keyword matches
    score = sum(1 for keyword in KEYWORDS if keyword.lower() in text.lower())
    
    # Save to DynamoDB
    item = {
        'resumeId': resume_id,
        'entities': entities,
        'score': score,
        'rawText': text
    }
    table.put_item(Item=item)
    
    return {
        'statusCode': 200,
        'body': json.dumps({'message': 'Resume processed and stored', 'score': score})
    }