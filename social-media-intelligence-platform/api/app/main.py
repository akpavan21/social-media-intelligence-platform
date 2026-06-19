from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from collections import Counter
from typing import List
from pydantic import BaseModel

app = FastAPI(title="Social Media Intelligence API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

POSTS = [
    {"platform": "twitter", "text": "AI banking app is fast and helpful #banking", "sentiment": "positive", "keyword": "banking"},
    {"platform": "reddit", "text": "Cloud migration issue is slow #cloud", "sentiment": "negative", "keyword": "cloud"},
    {"platform": "youtube", "text": "Retail customer experience is excellent #retail", "sentiment": "positive", "keyword": "retail"},
]


class SocialPost(BaseModel):
    platform: str
    text: str
    keyword: str


def classify_sentiment(text: str) -> str:
    positive_words = {"great", "fast", "helpful", "excellent", "easy", "good"}
    negative_words = {"bad", "slow", "issue", "failed", "expensive", "problem"}
    words = set(text.lower().split())
    if words & positive_words:
        return "positive"
    if words & negative_words:
        return "negative"
    return "neutral"


@app.get("/health")
def health():
    return {"status": "healthy", "service": "social-media-intelligence"}


@app.post("/api/posts")
def add_post(post: SocialPost):
    item = post.model_dump()
    item["sentiment"] = classify_sentiment(post.text)
    POSTS.append(item)
    return item


@app.get("/api/analytics/summary")
def analytics_summary():
    sentiment_counts = Counter(post["sentiment"] for post in POSTS)
    keyword_counts = Counter(post["keyword"] for post in POSTS)
    platform_counts = Counter(post["platform"] for post in POSTS)
    return {
        "total_posts": len(POSTS),
        "sentiment_counts": dict(sentiment_counts),
        "top_keywords": keyword_counts.most_common(5),
        "platform_counts": dict(platform_counts),
        "business_insight": build_business_insight(sentiment_counts, keyword_counts),
    }


def build_business_insight(sentiment_counts: Counter, keyword_counts: Counter) -> str:
    top_keyword = keyword_counts.most_common(1)[0][0] if keyword_counts else "unknown"
    negative = sentiment_counts.get("negative", 0)
    positive = sentiment_counts.get("positive", 0)
    if negative > positive:
        return f"Negative sentiment is rising around {top_keyword}. Prioritize root-cause analysis and customer response."
    return f"Positive sentiment is strongest around {top_keyword}. Use this trend for campaign and product messaging."
