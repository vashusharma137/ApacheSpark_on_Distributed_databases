from pyspark.sql import SparkSession
from pyspark.ml.feature import VectorAssembler
from pyspark.ml.classification import LogisticRegression
from pyspark.ml.evaluation import BinaryClassificationEvaluator

print("Initializing Spark Session for Machine Learning...")

# 1. Connect to Spark and point it to our CLEANED data (processed_logs)
spark = SparkSession.builder \
    .appName("EcommerceML") \
    .config("spark.mongodb.read.connection.uri", "mongodb://localhost:27017/ecommerce_db.processed_logs") \
    .config("spark.jars.packages", "org.mongodb.spark:mongo-spark-connector_2.13:10.4.0") \
    .getOrCreate()

spark.sparkContext.setLogLevel("ERROR")

# 2. Load the processed data
print("Loading processed data from MongoDB...")
df = spark.read.format("mongodb").load()

# 3. Feature Engineering: Combine columns into a single 'features' vector
print("Preparing data for the ML model...")
assembler = VectorAssembler(
    inputCols=["pages_visited", "time_spent_seconds", "cart_additions"],
    outputCol="features"
)
ml_data = assembler.transform(df)

# We only need the 'features' vector and the target 'label' for training
final_data = ml_data.select("features", "label")

# 4. Split the Data: 80% for training the model, 20% for testing it
train_data, test_data = final_data.randomSplit([0.8, 0.2], seed=42)

# 5. Initialize and Train the Logistic Regression Model
print("Training the Logistic Regression model... (This may take a few seconds)")
lr = LogisticRegression(featuresCol="features", labelCol="label", maxIter=10)
lr_model = lr.fit(train_data)

# 6. Make Predictions on the unseen 20% test data
print("Making predictions on test data...")
predictions = lr_model.transform(test_data)

# Show a sample of what the model predicted vs the actual label
print("\n--- Sample Predictions ---")
# 'probability' shows how confident the model is (e.g., 80% sure they will buy)
# 'prediction' is the final guess (1.0 or 0.0)
predictions.select("features", "label", "probability", "prediction").show(10, truncate=False)

# 7. Evaluate the Model's Accuracy
evaluator = BinaryClassificationEvaluator(labelCol="label", rawPredictionCol="rawPrediction", metricName="areaUnderROC")
accuracy = evaluator.evaluate(predictions)

print("\n========================================")
print(f"Model Evaluation (Area Under ROC): {round(accuracy * 100, 2)}%")
print("========================================\n")

spark.stop()