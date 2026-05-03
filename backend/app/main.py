from fastapi import FastAPI
from .db import init_db
from .routes import auth, equipment, inspections, presign

app = FastAPI(title="Inspections API")

@app.on_event("startup")
def startup_event():
    init_db()
    # create bucket if not exists
    import os
    import boto3
    from botocore.client import Config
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
    try:
        s3.head_bucket(Bucket=BUCKET)
    except Exception:
        try:
            s3.create_bucket(Bucket=BUCKET)
            print("Created bucket:", BUCKET)
        except Exception as e:
            print("Could not create bucket:", e)

app.include_router(auth.router, prefix="/api/auth", tags=["auth"])
app.include_router(equipment.router, prefix="/api/equipment", tags=["equipment"])
app.include_router(inspections.router, prefix="/api/inspections", tags=["inspections"])
app.include_router(presign.router, prefix="/api/presign", tags=["presign"])
