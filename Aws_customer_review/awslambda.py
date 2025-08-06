import json
import boto3
import datetime
import uuid

dynamodb = boto3.resource('dynamodb')
table = dynamodb.Table('custtable')

def lambda_handler(event, context):
    try:
        body = json.loads(event['body'])

        name = body['name']
        email = body['email']
        message = body['message']

        response = table.put_item(
            Item={
                'email': email,
                'name': name,
                'message': message,
                'submittedAt': datetime.datetime.utcnow().isoformat(),
                'id': str(uuid.uuid4())
            }
        )

        return {
            'statusCode': 200,
            'headers': {
                "Access-Control-Allow-Origin": "*"
            },
            'body': json.dumps({'message': 'Message sent successfully!'})
        }

    except Exception as e:
        print("Error:", e)
        return {
            'statusCode': 500,
            'headers': {
                "Access-Control-Allow-Origin": "*"
            },
            'body': json.dumps({'message': 'Error saving message.'})
        }
        