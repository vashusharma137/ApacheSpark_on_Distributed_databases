# Distributed E-Commerce Log Analyzer & Predictor

## 📌 Project Overview
This project is an end-to-end distributed data engineering and machine learning pipeline. It simulates a real-world e-commerce environment by generating massive volumes of web log data, processing it through a distributed computing engine, and utilizing machine learning to predict user purchase behavior based on an engineered "Intent Score."

## 🏗️ Architecture & Tech Stack
* **Storage:** MongoDB (Distributed NoSQL Document Database)
* **Processing:** Apache Spark / PySpark (In-memory distributed ETL processing)
* **Machine Learning:** Spark MLlib (Logistic Regression Classification)
* **Language:** Python 3

## 🚀 Key Features
1. **Smart Synthetic Data Generation:** Uses `Faker` and custom mathematical weighting to generate realistic user sessions (pages visited, time spent, cart additions) correlated to a hidden purchase probability threshold.
2. **Distributed ETL Pipeline:** Connects PySpark directly to MongoDB using the modern `mongo-spark-connector` (v10.4.0) to extract raw JSON logs, clean the data, drop unneeded identifiers, and write the processed features back to the database.
3. **Predictive Modeling:** Deploys a Logistic Regression model via Spark MLlib, utilizing a `VectorAssembler` to classify user intent. The model successfully reverse-engineers the behavioral weights to achieve a **99.57% Area Under ROC** accuracy score.

---

## 💻 Installation & Setup

### Prerequisites
You must have the following installed on your system:
* Java 17 (Required for Spark)
* Apache Spark
* MongoDB Community Edition
* Python 3.x

### 1. Clone the Repository
```bash
git clone [https://github.com/YOUR-USERNAME/ecommerce-log-analyzer.git](https://github.com/YOUR-USERNAME/ecommerce-log-analyzer.git)
cd ecommerce-log-analyzer
2. Set up the Virtual Environment
It is highly recommended to run this project in an isolated Python environment.

Bash
python3 -m venv spark_env
source spark_env/bin/activate
3. Install Dependencies
Bash
pip install pyspark pymongo faker
4. Configure Java Path (macOS/Linux)
Ensure Spark can locate your Java installation by setting your JAVA_HOME variable:

Bash
export JAVA_HOME="$(brew --prefix openjdk@17)/libexec/openjdk.jdk/Contents/Home"
🏃‍♂️ Running the Pipeline
You must run the pipeline in the following sequence to ensure data flows correctly from generation to prediction. Ensure your local MongoDB service is running before executing.

Step 1: Generate the Raw Data
Generates 10,000 smart user logs and inserts them into the ecommerce_db.raw_logs collection in MongoDB.

Bash
python3 data_generator.py
Step 2: Run the ETL Processor
Spark extracts the raw data, transforms boolean values to numerical labels, and saves the cleaned dataset to ecommerce_db.processed_logs. (Note: The first run will briefly pause to download the Spark-MongoDB connector).

Bash
python3 data_processor.py
Step 3: Train and Evaluate the ML Model
Spark loads the processed data, splits it into 80/20 training and testing sets, trains the Logistic Regression model, and outputs a sample prediction table alongside the final evaluation metric.

Bash
python3 ml_predictor.py
📊 Sample Output
When executing the final prediction script, the model outputs confidence probabilities and final predictions:

Plaintext
--- Sample Predictions ---
+--------------+-----+------------------------------------------+----------+
|features      |label|probability                               |prediction|
+--------------+-----+------------------------------------------+----------+
|[1.0,20.0,0.0]|0    |[0.9999839485907103,1.6051409289730145E-5]|0.0       |
|[1.0,79.0,0.0]|1    |[0.8513720663953438,0.1486279336046562]   |0.0       |
+--------------+-----+------------------------------------------+----------+

========================================
Model Evaluation (Area Under ROC): 99.57%
========================================
👥 Contributors
Vishal Sharma (2023UCM2321)

Shatrughan (2023UCM2386)

Kawal Yadav (2023UCM2373)
