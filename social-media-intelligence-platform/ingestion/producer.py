import json
import random
import time
from datetime import datetime, timezone
from kafka import KafkaProducer
from faker import Faker

fake = Faker()
TOPIC = "social-posts"
KEYWORDS = ["banking", "ai", "cloud", "travel", "retail", "insurance", "fraud", "customer experience"]
POSITIVE = ["great", "fast", "helpful", "excellent", "easy"]
NEGATIVE = ["bad", "slow", "issue", "failed", "expensive"]

producer = KafkaProducer(
    bootstrap_servers="localhost:9092",
    value_serializer=lambda value: json.dumps(value).encode("utf-8"),
)

print("Producing social media events. Press Ctrl+C to stop.")
while True:
    sentiment_word = random.choice(POSITIVE + NEGATIVE)
    keyword = random.choice(KEYWORDS)
    event = {
        "platform": random.choice(["reddit", "twitter", "youtube"]),
        "author": fake.user_name(),
        "text": f"{fake.sentence()} {keyword} {sentiment_word} #{keyword.replace(' ', '')}",
        "keyword": keyword,
        "created_at": datetime.now(timezone.utc).isoformat(),
    }
    producer.send(TOPIC, event)
    print(event)
    time.sleep(2)
