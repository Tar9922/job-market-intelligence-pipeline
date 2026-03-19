import pandas as pd
import os
from sqlalchemy import create_engine

engine = create_engine("postgresql://postgres:flash@localhost:5432/job_market_db")

df = pd.read_parquet("data/silver/job_postings.parquet")


fact_df = df[[
    "job_url",
    "job_title",
    "company",
    "location",
    "job_posted_date",
    "ingestion_date",
    "source",
    "category"
]].drop_duplicates()

fact_df.to_sql("fact_job_posting", engine, if_exists="append", index=False)


df_exploded = df.explode("skills")

skills_df = df_exploded[["skills"]].dropna()
skills_df = skills_df.rename(columns={"skills": "skill_name"})
skills_df = skills_df.drop_duplicates()

skills_df.to_sql("dim_skill", engine, if_exists="append", index=False)


skill_lookup = pd.read_sql("SELECT * FROM dim_skill", engine)

bridge_df = df_exploded.merge(
    skill_lookup,
    left_on="skills",
    right_on="skill_name",
    how="inner"
)

bridge_df = bridge_df[["job_url", "skill_id"]].drop_duplicates()

bridge_df.to_sql("bridge_job_skill", engine, if_exists="append", index=False)

print("Data loaded successfully")