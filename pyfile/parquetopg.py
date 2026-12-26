from pyspark.sql import SparkSession
import os
from pyspark.sql import functions as F

spark = SparkSession.builder\
    .appName("parquetopg")\
    .config("spark.jars.packages", "org.postgresql:postgresql:42.7.2")\
    .getOrCreate()

spark.sparkContext.setLogLevel("WARN")

SOURCE_DIR = "/home/deepak/projects/practice/practice/datafile/*.parquet"

DB_URL = "jdbc:postgresql://localhost:5432/postgres"

DB_PROPERTIES = {
    "user": "postgres",
    "password": "password",
    "driver": "org.postgresql.Driver"
}

print("\n-----------Starting Spark Pipeline--------------")
#================================================
#STEP1: BRONZE LAYER
#================================================
print("\n-------------Processing Bronze Layer------------")
df_raw= spark.read.parquet(SOURCE_DIR)
print(f"loaded {df_raw.count()} raw records from parquet")

df_raw.write.jdbc(
    url=DB_URL,
    table= "bronze_sales_raw",
    mode="overwrite",
    properties=DB_PROPERTIES
)

print("Bronze Layer written successfully to postgres")

#================================================
#STEP2: SILVER LAYER
#================================================
print("\n-------------Processing Silver Layer------------")
df_silver= df_raw.groupBy(
    "product_name",
    "product_id",
    "product_category",
    "transaction_date"
).agg(
    F.sum("quantity").alias("item_count"),
    F.sum("mrp").alias("sales_sum"),
    F.sum("sell_price").alias("sell_price_sum")

)

df_silver.write.jdbc(
    url=DB_URL,
    table="silver_agg_sales",
    mode ="overwrite",
    properties = DB_PROPERTIES
)

print("Silver Layer aggregated and written to postgres ('silver_agg_sales')")
# =====================================================================
# STEP 3: GOLD LAYER (Business Metrics / Analytical Insights)
# =====================================================================
print("\n---  Processing GOLD Layer ---")

df_gold = df_silver.withColumn("reporting_month",F.date_format("transaction_date","yyyy-MM"))\
    .groupBy(
        "reporting_month",
        "product_category"
    ).agg(
        F.sum("item_count").alias("total_item_sold"),
        F.round(F.sum("sales_sum")).alias("overall_mrp"),
        F.round(F.sum("sell_price_sum")).alias("total_actual_revenue")
    ).orderBy("reporting_month", "product_category")

df_gold.write.jdbc(
    url = DB_URL,
    table= "gold_monthly_sales",
    mode= "overwrite",
    properties= DB_PROPERTIES
)
print("Gold layer monthly category performance written to postgres.")
