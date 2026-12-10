\# Real-Time Web Scraping \& Market Intelligence Pipeline



An end-to-end automated data engineering pipeline that tracks competitor hardware pricing in real-time, stores raw snapshots in an AWS S3 data lake, transforms data using Pandas, stores curated metrics in SQL Server, and visualizes market share and price benchmarks in Power BI.



\---



\## 🏗️ Architecture Flow

1\. \*\*Extraction:\*\* Python (`BeautifulSoup`, `requests`) scrapes live e-commerce listings.

2\. \*\*Landing Zone (Bronze):\*\* Raw, immutable data streamed to \*\*AWS S3\*\* via `boto3`.

3\. \*\*Transformation (Silver):\*\* In-memory ETL cleans string data, formats numeric values, and extracts brands.

4\. \*\*Data Warehouse (Gold):\*\* Processed records loaded into \*\*SQL Server\*\* using `SQLAlchemy`.

5\. \*\*Analytics \& BI:\*\* Interactive executive dashboard built in \*\*Power BI\*\* (DirectQuery mode for live price benchmarking).



\---



\## 🛠️ Tech Stack

\* \*\*Language:\*\* Python 3.12 (`requests`, `BeautifulSoup4`, `pandas`, `boto3`, `SQLAlchemy`, `pyodbc`)

\* \*\*Cloud Storage:\*\* AWS S3

\* \*\*Database:\*\* Microsoft SQL Server

\* \*\*Business Intelligence:\*\* Microsoft Power BI

\* \*\*Version Control:\*\* Git \& GitHub



\---



\## 🚀 Setup \& Execution

1\. Clone the repository:

&#x20;  ```bash

&#x20;  git clone https://github.com/YOUR\_USERNAME/Market-Intelligence-Pipeline.git

&#x20;  cd Market-Intelligence-Pipeline

