from datetime import datetime
from bs4 import BeautifulSoup
import pandas as pd
import requests

url = "https://webscraper.io/test-sites/e-commerce/static/computers/laptops"

response = requests.get(url)
soup = BeautifulSoup(response.text, "html.parser")

laptops = []
cards = soup.select(".thumbnail")

for card in cards:
    title = card.select_one(".title").get("title")
    price = card.select_one(".price").text
    description = card.select_one(".description").text
    reviews = card.select_one(".review-count").text.strip()

    laptops.append(
        {
            "Title": title,
            "Price": price,
            "Description": description,
            "Reviews": reviews,
            "Scraped_At": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        }
    )

df = pd.DataFrame(laptops)
df.to_csv("raw_ebay_data.csv", index=False)
print(f"Successfully scraped {len(df)} items and saved to raw_ebay_data.csv!")