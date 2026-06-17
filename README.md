# 📊 Social Media Trend Analysis — Exploratory Data Analysis

> **CodeAlpha Data Science Internship — Task 1**  
> A comprehensive EDA on social media engagement patterns, sentiment trends, and viral content analysis across 6 major platforms in 2024.

---

## 🖼️ Project Snapshots

### Dataset Overview
![Overview](images/01_overview.png)

### Engagement Analysis
![Engagement](images/02_engagement.png)

### Sentiment Analysis
![Sentiment](images/03_sentiment.png)

### Trends Over Time
![Trends](images/04_trends.png)

### Correlation & Hashtag Impact
![Correlation](images/05_correlation.png)

### Regional & Verified Account Analysis
![Regional](images/06_regional.png)

---

## 🎯 Project Objective

Perform end-to-end Exploratory Data Analysis on a social media dataset to uncover:
- Which platforms and topics drive the most engagement
- How sentiment varies across platforms and topics
- What factors predict viral content
- Time-based patterns in posting behaviour
- The impact of hashtags, verified accounts, and region on reach

---

## 📁 Project Structure

```
social_media_eda/
│
├── data/
│   └── social_media_trends.csv      # Dataset (2000 posts, 18 features)
│
├── images/
│   ├── 01_overview.png              # Platform, topic & content distribution
│   ├── 02_engagement.png            # Engagement deep dive
│   ├── 03_sentiment.png             # Sentiment analysis
│   ├── 04_trends.png                # Time series trends
│   ├── 05_correlation.png           # Correlation & hashtag analysis
│   └── 06_regional.png              # Regional & verified account analysis
│
├── notebooks/
│   └── Social_Media_EDA.ipynb       # Full Jupyter notebook with insights
│
├── generate_data.py                 # Dataset generation script
├── eda_analysis.py                  # Full EDA Python script
├── requirements.txt                 # Dependencies
└── README.md                        # This file
```

---

## 📊 Dataset Overview

| Feature | Description |
|---|---|
| `platform` | Social media platform (Twitter/X, Instagram, YouTube, LinkedIn, Reddit, TikTok) |
| `topic` | Content topic (AI/ML, Sports, Politics, Gaming, etc.) |
| `date` / `hour_posted` | Timestamp of post |
| `likes`, `shares`, `comments`, `views` | Engagement metrics |
| `total_engagement` | likes + shares + comments |
| `sentiment` | Positive / Neutral / Negative |
| `content_type` | Video, Image, Text, Reel, Article, Thread |
| `region` | Geographic region of origin |
| `verified_account` | Whether posted by a verified account |
| `went_viral` | Whether post exceeded platform viral threshold |
| `hashtag_count` | Number of hashtags used |

---

## 🔍 Key Findings

| Finding | Insight |
|---|---|
| 🏆 Top platform for engagement | **TikTok** — by a large margin |
| 🕐 Best time to post | **6 PM – 9 PM** |
| 💬 Most discussed topic | **AI & Machine Learning** |
| 😡 Most negative topic | **Politics** (60% negative posts) |
| 😊 Most positive topic | **Sports** (55% positive posts) |
| 🔖 Optimal hashtag count | **3–6 hashtags** |
| 🌍 Highest engagement region | **Southeast Asia** |
| 🔥 What drives virality | **Gaming & Pop Culture** content |

---

## 🛠️ Tech Stack

- **Python 3.10+**
- **Pandas** — data manipulation
- **NumPy** — numerical operations
- **Matplotlib** — visualizations
- **Seaborn** — statistical plots

---

## 🚀 How to Run

```bash
# 1. Clone the repo
git clone https://github.com/YOUR_USERNAME/social-media-eda.git
cd social-media-eda

# 2. Install dependencies
pip install -r requirements.txt

# 3. Generate the dataset
python generate_data.py

# 4. Run the full EDA
python eda_analysis.py

# 5. Or open the notebook
jupyter notebook notebooks/Social_Media_EDA.ipynb
```

---

## 🔮 Future Work

- [ ] Sentiment Classification using NLP (BERT, TextBlob, VADER)
- [ ] Engagement Prediction using ML regression models
- [ ] Topic Modelling using LDA on actual post text
- [ ] Virality Prediction — binary classification model
- [ ] Time Series Forecasting of weekly engagement trends

---

## 🏢 About This Project

This project was completed as **Task 1** of the **CodeAlpha Data Science Internship**.  
It demonstrates proficiency in data cleaning, statistical analysis, and data visualization — foundational skills for ML and AI roles.

---

*⭐ If you found this useful, consider starring the repo!*
