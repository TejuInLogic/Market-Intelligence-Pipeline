import io
import re
import boto3
import pandas as pd
from sqlalchemy import create_engine

# 1. Download from AWS S3 directly into memory
AWS_ACCESS_KEY = "YOUR_AWS_ACCESS_KEY_ID"
AWS_SECRET_KEY = "YOUR_AWS_SECRET_ACCESS_KEY"
BUCKET_NAME = "market-intelligence-data-lake-teju"
FILE_KEY = "raw_layer/raw_ebay_data.csv"

s3 = boto3.client(
    "s3",
    aws_access_key_id=AWS_ACCESS_KEY,
    aws_secret_access_key=AWS_SECRET_KEY,
)
obj = s3.get_object(Bucket=BUCKET_NAME, Key=FILE_KEY)
df = pd.read_csv(io.BytesIO(obj["Body"].read()))

# 2. Data Transformation (Cleaning)
# Clean Price: Remove '$' and convert to float
df["Price"] = (
    df["Price"].astype(str).str.replace("$", "", regex=False).astype(float)
)

# Extract Brand: Pick first word of Title (e.g., Asus, Lenovo, Acer)
df["Brand"] = df["Title"].apply(lambda x: str(x).split()[0])

# Clean Reviews: Extract only numbers (e.g., '12 reviews' -> 12)
df["ReviewCount"] = (
    df["Reviews"]
    .astype(str)
    .apply(lambda x: int(re.search(r"\d+", x).group()) if re.search(r"\d+", x) else 0)
)

# Keep only columns matching the SQL Server table
clean_df = df[
    ["Title", "Brand", "Price", "Description", "ReviewCount", "Scraped_At"]
]

# 3. Load into SQL Server
engine = create_engine(
    "mssql+pyodbc://localhost/MarketIntelligenceDB?driver=ODBC+Driver+17+for+SQL+Server&trusted_connection=yes"
)

clean_df.to_sql(
    "CompetitorLaptopPrices", con=engine, if_exists="append", index=False
)
print(" Successfully transformed and loaded data into SQL Server!")