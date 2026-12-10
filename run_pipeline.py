from datetime import datetime
import io
import re
from bs4 import BeautifulSoup
import boto3
import pandas as pd
import requests
from sqlalchemy import create_engine

# --- CONFIGURATION ---
AWS_ACCESS_KEY = "YOUR_AWS_ACCESS_KEY_ID"
AWS_SECRET_KEY = "YOUR_AWS_SECRET_ACCESS_KEY"
BUCKET_NAME = "market-intelligence-data-lake-teju"
FILE_KEY = "raw_layer/raw_ebay_data.csv"
SQL_CONNECTION_STRING = "mssql+pyodbc://localhost/MarketIntelligenceDB?driver=ODBC+Driver+17+for+SQL+Server&trusted_connection=yes"


def run_pipeline():
    print("🚀 [1/3] Scraping live competitor data...")
    url = "https://webscraper.io/test-sites/e-commerce/static/computers/tablets"
    response = requests.get(url)
    soup = BeautifulSoup(response.text, "html.parser")

    laptops = []
    for card in soup.select(".thumbnail"):
        laptops.append(
            {
                "Title": card.select_one(".title").get("title"),
                "Price": card.select_one(".price").text,
                "Description": card.select_one(".description").text,
                "Reviews": card.select_one(".review-count").text.strip(),
                "Scraped_At": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            }
        )
    raw_df = pd.DataFrame(laptops)

    print("☁️ [2/3] Streaming raw data to AWS S3 Data Lake...")
    s3 = boto3.client(
        "s3",
        aws_access_key_id=AWS_ACCESS_KEY,
        aws_secret_access_key=AWS_SECRET_KEY,
    )
    csv_buffer = io.StringIO()
    raw_df.to_csv(csv_buffer, index=False)
    s3.put_object(
        Bucket=BUCKET_NAME, Key=FILE_KEY, Body=csv_buffer.getvalue()
    )

    print("⚙️ [3/3] Transforming and loading into SQL Server...")
    # Data Transformation
    raw_df["Price"] = (
        raw_df["Price"]
        .astype(str)
        .str.replace("$", "", regex=False)
        .astype(float)
    )
    raw_df["Brand"] = raw_df["Title"].apply(lambda x: str(x).split()[0])
    raw_df["ReviewCount"] = (
        raw_df["Reviews"]
        .astype(str)
        .apply(
            lambda x: (
                int(re.search(r"\d+", x).group())
                if re.search(r"\d+", x)
                else 0
            )
        )
    )

    clean_df = raw_df[
        ["Title", "Brand", "Price", "Description", "ReviewCount", "Scraped_At"]
    ]

    engine = create_engine(SQL_CONNECTION_STRING)
    clean_df.to_sql(
        "CompetitorLaptopPrices", con=engine, if_exists="append", index=False
    )

    print(
        "✅ Pipeline executed successfully! Power BI dashboard is updated."
    )


if __name__ == "__main__":
    run_pipeline()