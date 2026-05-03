from fastapi import APIRouter
import os
import boto3
from botocore.client import Config

router = APIRouter()

MINIO_ENDPOINT = os.getenv("MINIO_ENDPOINT", "minio:9000")
ACCESS_KEY = os.getenv("MINIO_ACCESS_KEY", "minioadmin")
SECRET_KEY = os.getenv("MINIO_SECRET_KEY", "minioadmin")
BUCKET = os.getenv("S3_BUCKET", "inspections-dev")

s3 = boto3.client('s3',
                  endpoint_url=f'http://{MINIO_ENDPOINT}',
                  aws_access_key_id=ACCESS_KEY,
                  aws_secret_access_key=SECRET_KEY,
                  config=Config(signature_version='s3v4'),
                  region_name='us-east-1')

@router.post("/upload-url")
def get_presigned_url(filename: str):
    url = s3.generate_presigned_url(
        ClientMethod='put_object',
        Params={'Bucket': BUCKET, 'Key': filename},
        ExpiresIn=3600
    )
    return {"upload_url": url, "key": filename}
