import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random

np.random.seed(42)
random.seed(42)

n = 2000

platforms = ['Twitter/X', 'Instagram', 'YouTube', 'LinkedIn', 'Reddit', 'TikTok']
platform_weights = [0.25, 0.22, 0.15, 0.13, 0.12, 0.13]

topics = ['AI & Machine Learning', 'Climate Change', 'Crypto & Web3', 'Pop Culture',
          'Politics', 'Sports', 'Tech Products', 'Mental Health', 'Gaming', 'Finance']

sentiments = ['Positive', 'Neutral', 'Negative']
content_types = ['Video', 'Image', 'Text', 'Reel/Short', 'Article', 'Thread']
regions = ['North America', 'Europe', 'South Asia', 'Southeast Asia', 'East Asia',
           'Middle East', 'Latin America', 'Africa']

start_date = datetime(2024, 1, 1)

platform_engagement = {
    'Twitter/X': (500, 8000), 'Instagram': (1000, 30000),
    'YouTube': (2000, 100000), 'LinkedIn': (300, 5000),
    'Reddit': (100, 15000), 'TikTok': (5000, 200000)
}

topic_sentiment_bias = {
    'AI & Machine Learning': [0.45, 0.35, 0.20],
    'Climate Change': [0.20, 0.30, 0.50],
    'Crypto & Web3': [0.35, 0.25, 0.40],
    'Pop Culture': [0.50, 0.35, 0.15],
    'Politics': [0.15, 0.25, 0.60],
    'Sports': [0.55, 0.30, 0.15],
    'Tech Products': [0.40, 0.40, 0.20],
    'Mental Health': [0.50, 0.40, 0.10],
    'Gaming': [0.48, 0.32, 0.20],
    'Finance': [0.30, 0.40, 0.30],
}

rows = []
for i in range(n):
    platform = np.random.choice(platforms, p=platform_weights)
    topic = np.random.choice(topics)
    lo, hi = platform_engagement[platform]
    base_engagement = int(np.random.lognormal(np.log((lo+hi)/2), 0.8))
    base_engagement = max(lo, min(hi, base_engagement))

    date = start_date + timedelta(days=np.random.randint(0, 365))
    weights = np.array([1,1,1,1,1,1,2,3,4,5,5,4,4,5,5,5,6,6,7,7,6,5,4,2], dtype=float)
    hour = np.random.choice(range(24), p=weights / weights.sum())

    likes = int(base_engagement * np.random.uniform(0.4, 1.0))
    shares = int(base_engagement * np.random.uniform(0.05, 0.25))
    comments = int(base_engagement * np.random.uniform(0.03, 0.20))
    views = int(base_engagement * np.random.uniform(3, 20))

    sentiment_probs = topic_sentiment_bias[topic]
    sentiment = np.random.choice(sentiments, p=sentiment_probs)

    verified = np.random.choice([True, False], p=[0.3, 0.7])
    viral = base_engagement > (hi * 0.6)
    content_type = np.random.choice(content_types)
    region = np.random.choice(regions)
    hashtag_count = np.random.randint(0, 12)

    rows.append({
        'post_id': f'P{i+1:05d}',
        'platform': platform,
        'topic': topic,
        'date': date.strftime('%Y-%m-%d'),
        'hour_posted': hour,
        'day_of_week': date.strftime('%A'),
        'month': date.strftime('%B'),
        'likes': likes,
        'shares': shares,
        'comments': comments,
        'views': views,
        'total_engagement': likes + shares + comments,
        'sentiment': sentiment,
        'content_type': content_type,
        'region': region,
        'verified_account': verified,
        'went_viral': viral,
        'hashtag_count': hashtag_count,
    })

df = pd.DataFrame(rows)
df.to_csv('data/social_media_trends.csv', index=False)
print(f"Dataset created: {df.shape}")
print(df.head(3))
