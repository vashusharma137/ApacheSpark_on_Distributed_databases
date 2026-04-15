from pyspark.sql import SparkSession
from pyspark.sql.functions import col, when

print("Initializing Spark Session with updated MongoDB Connector...")

# 1. Initialize Spark with the MODERN MongoDB Connector (v10+)
spark = SparkSession.builder \
    .appName("EcommerceLogETL") \
    .config("spark.mongodb.read.connection.uri", "mongodb://localhost:27017/ecommerce_db.raw_logs") \
    .config("spark.mongodb.write.connection.uri", "mongodb://localhost:27017/ecommerce_db.processed_logs") \
    .config("spark.jars.packages", "org.mongodb.spark:mongo-spark-connector_2.13:10.4.0") \
    .getOrCreate()

# Hide excessive Spark warning logs in the terminal
spark.sparkContext.setLogLevel("ERROR")

print("Successfully connected to Spark & MongoDB!")

# 2. Read the raw data from MongoDB into a Spark DataFrame
print("Loading data from MongoDB into Spark...")
df = spark.read.format("mongodb").load()

# 3. Transform the Data (ETL)
processed_df = df.withColumn("label", when(col("purchased") == True, 1).otherwise(0)) \
                 .drop("_id", "purchased")

# 4. Show the results
print("\n--- Schema of Processed Data ---")
processed_df.printSchema()

print("\n--- First 5 Rows of Processed Data ---")
processed_df.show(5)

# 5. Save the clean data back to MongoDB so the ML model can use it!
print("Saving clean data back to MongoDB...")
processed_df.write.format("mongodb").mode("overwrite").save()
print("Clean data saved successfully!")

# Stop the Spark session to free up memory
spark.stop()