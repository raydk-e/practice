from pyspark.sql import SparkSession

spark = SparkSession.builder\
    .appName("DockerSparkToPostgres")\
    .master("spark://spark-master:7077")\
    .config("spark.jars.packages", "org.postgresql:postgresql:42.7.4")\
    .getOrCreate()
data =[
    (1,"Alice", "Data Engineer", 123445),
    (2,"Bob", "AI Engineer", 15445),
    (3,"Charlie", "Data Analyst", 32225),
    (4,"Darin", "Software Engineer", 78445),

]

df = spark.createDataFrame(data,["id", "name", "profession", "salary"])

print("Writing dataframe to postgres")

df.write.format("jdbc")\
    .option("url", "jdbc:postgresql://db:5432/app_db")\
    .option("dbtable", "employees")\
    .option("user", "postgres")\
    .option("password","secret")\
    .option("driver","org.postgresql.Driver")\
    .mode("overwrite")\
    .save()

print("Done with loading data to postgres")

spark.stop()
