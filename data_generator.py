from pymongo import MongoClient
from faker import Faker
import random
import time

client = MongoClient("mongodb://localhost:27017/")
db = client["ecommerce_db"]

# DROP the old random data so we start fresh!
db.raw_logs.drop()
collection = db["raw_logs"]

fake = Faker()

def generate_smart_log():
    # 1. Base engagement metrics
    pages_visited = random.randint(1, 25)
    
    # Smart Correlation: Time spent now actually correlates to pages visited
    time_spent_seconds = pages_visited * random.randint(20, 60) 
    
    # Smart Correlation: Only engaged users bother adding things to the cart
    if pages_visited > 5 and time_spent_seconds > 300:
        cart_additions = random.randint(0, 5)
    else:
        cart_additions = random.randint(0, 1)

    # 2. Calculate the Hidden "Intent Score"
    # The ML model will try to mathematically discover these exact weights!
    intent_score = (pages_visited * 0.5) + (time_spent_seconds * 0.01) + (cart_additions * 15)
    
    # Add a random noise factor to simulate real-world human unpredictability
    random_noise = random.uniform(0, 20)
    final_score = intent_score + random_noise

    # 3. The Purchase Threshold
    # If their score breaks 45, they buy. 
    purchased = bool(final_score > 45)

    return {
        "user_id": fake.uuid4(),
        "ip_address": fake.ipv4(),
        "timestamp": fake.iso8601(),
        "pages_visited": pages_visited,
        "time_spent_seconds": time_spent_seconds,
        "cart_additions": cart_additions,
        "purchased": purchased
    }

print("Generating 10,000 SMART user session logs...")
start_time = time.time()

logs = [generate_smart_log() for _ in range(10000)]
collection.insert_many(logs)

# Calculate and print the new conversion rate
purchases = sum(1 for log in logs if log['purchased'])
print(f"Data loaded! Generated {purchases} purchases ({(purchases/10000)*100}% conversion rate).")

end_time = time.time()
print(f"Time taken: {round(end_time - start_time, 2)} seconds!")