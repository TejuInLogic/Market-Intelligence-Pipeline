import boto3

# AWS Credentials
AWS_ACCESS_KEY = "YOUR_AWS_ACCESS_KEY_ID"
AWS_SECRET_KEY = "YOUR_AWS_SECRET_ACCESS_KEY"
BUCKET_NAME = "market-intelligence-data-lake-teju"

FILE_NAME = "raw_ebay_data.csv"
S3_OBJECT_NAME = "raw_layer/raw_ebay_data.csv"  # Saved inside a 'raw_layer' folder in S3

# Initialize S3 Client
s3 = boto3.client(
    "s3",
    aws_access_key_id=AWS_ACCESS_KEY,
    aws_secret_access_key=AWS_SECRET_KEY,
)

# Upload File
try:
    s3.upload_file(FILE_NAME, BUCKET_NAME, S3_OBJECT_NAME)
    print(f" Successfully uploaded {FILE_NAME} to s3://{BUCKET_NAME}/{S3_OBJECT_NAME}")
except Exception as e:
    print(f"❌ Upload failed: {e}")