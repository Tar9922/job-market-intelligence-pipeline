import os
import json
import pandas as pd

BRONZE_PATH = "data/bronze/remoteok"
SILVER_PATH = "data/silver"

os.makedirs(SILVER_PATH, exist_ok=True)

all_data = []

for file in os.listdir(BRONZE_PATH):
    if file.endswith(".json"):
        file_path = os.path.join(BRONZE_PATH, file)

        with open(file_path, "r", encoding="utf-8") as f:
            data = json.load(f)
            all_data.extend(data)

df = pd.DataFrame(all_data)

print("Total rows (raw):", len(df))

df = df[
    df["job_url"].notna() &
    df["job_title"].notna() &
    df["company"].notna()
]

df["job_title"] = df["job_title"].str.strip()
df["company"] = df["company"].str.strip()
df["location"] = df["location"].str.strip()


df["job_posted_date"] = pd.to_datetime(df["job_posted_date"], errors="coerce")
df["ingestion_date"] = pd.to_datetime(df["ingestion_date"])


df = df.drop_duplicates(subset=["job_url"])

print("After dedup:", len(df))

output_path = os.path.join(SILVER_PATH, "job_postings.parquet")

df.to_parquet(output_path, index=False)

print(f"Saved Silver dataset to {output_path}")