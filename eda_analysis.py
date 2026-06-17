import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import warnings
warnings.filterwarnings('ignore')

plt.rcParams.update({
    'figure.facecolor': '#0f1117',
    'axes.facecolor':   '#1a1d27',
    'axes.edgecolor':   '#3a3f52',
    'axes.labelcolor':  '#c8cad8',
    'xtick.color':      '#9096b0',
    'ytick.color':      '#9096b0',
    'text.color':       '#e2e4ef',
    'grid.color':       '#2a2f42',
    'grid.linewidth':   0.6,
    'font.family':      'DejaVu Sans',
    'axes.titlesize':   13,
    'axes.labelsize':   11,
    'xtick.labelsize':  9,
    'ytick.labelsize':  9,
})

PALETTE = ['#7c6af5','#f56a6a','#56d1b0','#f5a623','#5bc0eb','#f56fc1',
           '#a1e44d','#e8b86d','#8be9fd','#ff9580']
ACCENT = '#7c6af5'

df = pd.read_csv('data/social_media_trends.csv')
df['date'] = pd.to_datetime(df['date'])
df['week'] = df['date'].dt.isocalendar().week.astype(int)

print(f"Dataset: {df.shape[0]} rows x {df.shape[1]} columns")

SAVE = 'images/'

# FIGURE 1 - Overview
fig, axes = plt.subplots(2, 2, figsize=(14, 10))
fig.patch.set_facecolor('#0f1117')
fig.suptitle('Social Media Trend Analysis - Dataset Overview', fontsize=16, color='#e2e4ef', fontweight='bold', y=0.98)

ax = axes[0, 0]
counts = df['platform'].value_counts()
bars = ax.barh(counts.index, counts.values, color=PALETTE[:len(counts)], edgecolor='none', height=0.65)
ax.set_title('Posts per Platform', color='#e2e4ef')
ax.set_xlabel('Number of Posts')
ax.invert_yaxis()
ax.grid(axis='x', alpha=0.4)
for bar, val in zip(bars, counts.values):
    ax.text(val + 5, bar.get_y() + bar.get_height()/2, str(val), va='center', fontsize=9, color='#9096b0')

ax = axes[0, 1]
sent_counts = df['sentiment'].value_counts()
colors_sent = {'Positive': '#56d1b0', 'Neutral': '#f5a623', 'Negative': '#f56a6a'}
wedges, texts, autotexts = ax.pie(sent_counts.values, labels=sent_counts.index, autopct='%1.1f%%',
    colors=[colors_sent[s] for s in sent_counts.index], startangle=140,
    wedgeprops={'edgecolor': '#0f1117', 'linewidth': 2})
for t in texts:
    t.set_color('#c8cad8')
for at in autotexts:
    at.set_color('#0f1117')
    at.set_fontsize(10)
ax.set_title('Sentiment Distribution', color='#e2e4ef')

ax = axes[1, 0]
topic_counts = df['topic'].value_counts()
ax.barh(topic_counts.index, topic_counts.values, color=PALETTE[:len(topic_counts)], edgecolor='none', height=0.6)
ax.set_title('Posts by Topic', color='#e2e4ef')
ax.set_xlabel('Number of Posts')
ax.invert_yaxis()
ax.grid(axis='x', alpha=0.4)

ax = axes[1, 1]
ct = df['content_type'].value_counts()
bars = ax.bar(ct.index, ct.values, color=PALETTE[:len(ct)], edgecolor='none', width=0.65)
ax.set_title('Content Type Distribution', color='#e2e4ef')
ax.set_xlabel('Content Type')
ax.set_ylabel('Count')
ax.grid(axis='y', alpha=0.4)
ax.tick_params(axis='x', rotation=30)
for bar in bars:
    ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 3,
            str(int(bar.get_height())), ha='center', fontsize=8, color='#9096b0')

plt.tight_layout()
plt.savefig(SAVE + '01_overview.png', dpi=150, bbox_inches='tight', facecolor='#0f1117')
plt.close()
print("Fig 1 saved")

# FIGURE 2 - Engagement
fig, axes = plt.subplots(2, 2, figsize=(14, 10))
fig.patch.set_facecolor('#0f1117')
fig.suptitle('Engagement Deep Dive', fontsize=16, color='#e2e4ef', fontweight='bold', y=0.98)

ax = axes[0, 0]
platform_order = df.groupby('platform')['total_engagement'].median().sort_values(ascending=False).index
data_bp = [df[df['platform'] == p]['total_engagement'].values for p in platform_order]
bp = ax.boxplot(data_bp, tick_labels=platform_order, patch_artist=True, medianprops={'color':'white','linewidth':2})
for patch, color in zip(bp['boxes'], PALETTE):
    patch.set_facecolor(color)
    patch.set_alpha(0.7)
for whisker in bp['whiskers']:
    whisker.set_color('#5a5f7a')
for cap in bp['caps']:
    cap.set_color('#5a5f7a')
for flier in bp['fliers']:
    flier.set(marker='.', markerfacecolor='#5a5f7a', alpha=0.3, markersize=4)
ax.set_title('Engagement Distribution by Platform', color='#e2e4ef')
ax.set_ylabel('Total Engagement')
ax.tick_params(axis='x', rotation=25)
ax.set_yscale('log')
ax.grid(axis='y', alpha=0.4)

ax = axes[0, 1]
topic_eng = df.groupby('topic')['total_engagement'].mean().sort_values(ascending=True)
bars = ax.barh(topic_eng.index, topic_eng.values, color=PALETTE[:len(topic_eng)], edgecolor='none', height=0.65)
ax.set_title('Average Engagement by Topic', color='#e2e4ef')
ax.set_xlabel('Avg Total Engagement')
ax.grid(axis='x', alpha=0.4)
for bar, val in zip(bars, topic_eng.values):
    ax.text(val + 50, bar.get_y() + bar.get_height()/2, f'{val:.0f}', va='center', fontsize=8, color='#9096b0')

ax = axes[1, 0]
hourly = df.groupby('hour_posted')['total_engagement'].mean().reset_index()
ax.fill_between(hourly['hour_posted'], hourly['total_engagement'], alpha=0.3, color=ACCENT)
ax.plot(hourly['hour_posted'], hourly['total_engagement'], color=ACCENT, linewidth=2, marker='o', markersize=4)
ax.set_title('Avg Engagement by Hour of Day', color='#e2e4ef')
ax.set_xlabel('Hour (0 = midnight)')
ax.set_ylabel('Avg Total Engagement')
ax.grid(alpha=0.4)
ax.set_xticks(range(0, 24, 2))

ax = axes[1, 1]
viral_data = df[df['went_viral'] == True]['total_engagement']
nonviral_data = df[df['went_viral'] == False]['total_engagement']
ax.hist(np.log1p(viral_data), bins=30, alpha=0.7, label='Viral', color='#56d1b0', edgecolor='none')
ax.hist(np.log1p(nonviral_data), bins=30, alpha=0.7, label='Non-viral', color='#f56a6a', edgecolor='none')
ax.set_title('Engagement: Viral vs Non-Viral (log scale)', color='#e2e4ef')
ax.set_xlabel('log(Total Engagement + 1)')
ax.set_ylabel('Count')
ax.legend(facecolor='#1a1d27', edgecolor='#3a3f52', labelcolor='#c8cad8')
ax.grid(alpha=0.4)

plt.tight_layout()
plt.savefig(SAVE + '02_engagement.png', dpi=150, bbox_inches='tight', facecolor='#0f1117')
plt.close()
print("Fig 2 saved")

# FIGURE 3 - Sentiment
fig, axes = plt.subplots(1, 3, figsize=(16, 6))
fig.patch.set_facecolor('#0f1117')
fig.suptitle('Sentiment Analysis Across Platforms & Topics', fontsize=16, color='#e2e4ef', fontweight='bold', y=1.02)

colors_s = {'Positive':'#56d1b0','Neutral':'#f5a623','Negative':'#f56a6a'}

ax = axes[0]
sent_plat = df.groupby(['platform','sentiment']).size().unstack(fill_value=0)
sent_plat_pct = sent_plat.div(sent_plat.sum(axis=1), axis=0) * 100
sent_pct_sorted = sent_plat_pct.sort_values('Negative', ascending=False)
bottom = np.zeros(len(sent_pct_sorted))
for sentiment in ['Negative','Neutral','Positive']:
    if sentiment in sent_pct_sorted.columns:
        vals = sent_pct_sorted[sentiment].values
        ax.barh(sent_pct_sorted.index, vals, left=bottom, label=sentiment,
                color=colors_s[sentiment], edgecolor='none', height=0.65)
        bottom += vals
ax.set_title('Sentiment by Platform (%)', color='#e2e4ef')
ax.set_xlabel('Percentage (%)')
ax.legend(facecolor='#1a1d27', edgecolor='#3a3f52', labelcolor='#c8cad8', loc='lower right')
ax.grid(axis='x', alpha=0.4)

ax = axes[1]
sent_topic = df.groupby(['topic','sentiment']).size().unstack(fill_value=0)
sent_topic_pct = sent_topic.div(sent_topic.sum(axis=1), axis=0) * 100
im = ax.imshow(sent_topic_pct.values, cmap='RdYlGn', aspect='auto', vmin=0, vmax=80)
ax.set_xticks(range(len(sent_topic_pct.columns)))
ax.set_xticklabels(sent_topic_pct.columns, rotation=30, ha='right')
ax.set_yticks(range(len(sent_topic_pct.index)))
ax.set_yticklabels(sent_topic_pct.index, fontsize=8)
ax.set_title('Sentiment % Heatmap by Topic', color='#e2e4ef')
for i in range(len(sent_topic_pct.index)):
    for j in range(len(sent_topic_pct.columns)):
        ax.text(j, i, f'{sent_topic_pct.values[i,j]:.0f}%',
                ha='center', va='center', fontsize=7, color='#0f1117', fontweight='bold')
plt.colorbar(im, ax=ax, shrink=0.8)

ax = axes[2]
sent_eng = df.groupby('sentiment')['total_engagement'].mean()
bars = ax.bar(sent_eng.index, sent_eng.values, color=[colors_s[s] for s in sent_eng.index],
              edgecolor='none', width=0.55)
ax.set_title('Avg Engagement per Sentiment', color='#e2e4ef')
ax.set_ylabel('Avg Total Engagement')
ax.grid(axis='y', alpha=0.4)
for bar in bars:
    ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 50,
            f'{bar.get_height():.0f}', ha='center', fontsize=10, color='#e2e4ef', fontweight='bold')

plt.tight_layout()
plt.savefig(SAVE + '03_sentiment.png', dpi=150, bbox_inches='tight', facecolor='#0f1117')
plt.close()
print("Fig 3 saved")

# FIGURE 4 - Trends
fig, axes = plt.subplots(2, 1, figsize=(14, 10))
fig.patch.set_facecolor('#0f1117')
fig.suptitle('Trends Over Time (2024)', fontsize=16, color='#e2e4ef', fontweight='bold', y=0.98)

ax = axes[0]
weekly_plat = df.groupby(['week','platform']).size().unstack(fill_value=0)
for i, platform in enumerate(weekly_plat.columns):
    ax.plot(weekly_plat.index, weekly_plat[platform], label=platform,
            color=PALETTE[i], linewidth=1.8, alpha=0.85)
ax.set_title('Weekly Post Volume by Platform', color='#e2e4ef')
ax.set_xlabel('Week of Year')
ax.set_ylabel('Number of Posts')
ax.legend(facecolor='#1a1d27', edgecolor='#3a3f52', labelcolor='#c8cad8', ncol=3, loc='upper left', fontsize=8)
ax.grid(alpha=0.4)

ax = axes[1]
df['month_num'] = df['date'].dt.month
top_topics = df['topic'].value_counts().head(5).index
month_topic = df[df['topic'].isin(top_topics)].groupby(['month_num','topic'])['total_engagement'].mean().unstack(fill_value=0)
month_names = ['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec']
for i, topic in enumerate(top_topics):
    if topic in month_topic.columns:
        ax.plot(month_topic.index, month_topic[topic], label=topic,
                color=PALETTE[i], linewidth=2, marker='o', markersize=4, alpha=0.85)
ax.set_title('Monthly Avg Engagement - Top 5 Topics', color='#e2e4ef')
ax.set_xlabel('Month')
ax.set_ylabel('Avg Total Engagement')
ax.set_xticks(range(1,13))
ax.set_xticklabels(month_names)
ax.legend(facecolor='#1a1d27', edgecolor='#3a3f52', labelcolor='#c8cad8', fontsize=8)
ax.grid(alpha=0.4)

plt.tight_layout()
plt.savefig(SAVE + '04_trends.png', dpi=150, bbox_inches='tight', facecolor='#0f1117')
plt.close()
print("Fig 4 saved")

# FIGURE 5 - Correlation
fig, axes = plt.subplots(1, 2, figsize=(14, 7))
fig.patch.set_facecolor('#0f1117')
fig.suptitle('Correlation & Hashtag Impact', fontsize=16, color='#e2e4ef', fontweight='bold', y=1.01)

ax = axes[0]
num_cols = ['likes','shares','comments','views','total_engagement','hashtag_count','hour_posted']
corr = df[num_cols].corr()
im = ax.imshow(corr.values, cmap='coolwarm', vmin=-1, vmax=1, aspect='auto')
ax.set_xticks(range(len(num_cols)))
ax.set_xticklabels([c.replace('_',' ') for c in num_cols], rotation=40, ha='right', fontsize=8)
ax.set_yticks(range(len(num_cols)))
ax.set_yticklabels([c.replace('_',' ') for c in num_cols], fontsize=8)
for i in range(len(num_cols)):
    for j in range(len(num_cols)):
        ax.text(j, i, f'{corr.values[i,j]:.2f}', ha='center', va='center', fontsize=7.5,
                color='white' if abs(corr.values[i,j]) > 0.5 else '#c8cad8')
plt.colorbar(im, ax=ax, shrink=0.8)
ax.set_title('Feature Correlation Matrix', color='#e2e4ef')

ax = axes[1]
hashtag_eng = df.groupby('hashtag_count')['total_engagement'].mean().reset_index()
ax.scatter(df['hashtag_count'], df['total_engagement'], alpha=0.08, color=ACCENT, s=15, edgecolors='none')
ax.plot(hashtag_eng['hashtag_count'], hashtag_eng['total_engagement'],
        color='#f5a623', linewidth=2.5, marker='o', markersize=6, label='Mean engagement')
ax.set_title('Hashtag Count vs Engagement', color='#e2e4ef')
ax.set_xlabel('Number of Hashtags')
ax.set_ylabel('Total Engagement')
ax.set_yscale('log')
ax.legend(facecolor='#1a1d27', edgecolor='#3a3f52', labelcolor='#c8cad8')
ax.grid(alpha=0.4)

plt.tight_layout()
plt.savefig(SAVE + '05_correlation.png', dpi=150, bbox_inches='tight', facecolor='#0f1117')
plt.close()
print("Fig 5 saved")

# FIGURE 6 - Regional
fig, axes = plt.subplots(1, 2, figsize=(14, 6))
fig.patch.set_facecolor('#0f1117')
fig.suptitle('Regional & Account Type Analysis', fontsize=16, color='#e2e4ef', fontweight='bold', y=1.01)

ax = axes[0]
region_eng = df.groupby('region')['total_engagement'].mean().sort_values(ascending=True)
bars = ax.barh(region_eng.index, region_eng.values, color=PALETTE[:len(region_eng)], edgecolor='none', height=0.65)
ax.set_title('Avg Engagement by Region', color='#e2e4ef')
ax.set_xlabel('Avg Total Engagement')
ax.grid(axis='x', alpha=0.4)
for bar, val in zip(bars, region_eng.values):
    ax.text(val + 20, bar.get_y() + bar.get_height()/2, f'{val:.0f}', va='center', fontsize=8, color='#9096b0')

ax = axes[1]
verif = df.groupby(['platform','verified_account'])['total_engagement'].mean().unstack()
verif.columns = ['Non-Verified','Verified']
x = np.arange(len(verif))
w = 0.35
ax.bar(x - w/2, verif['Non-Verified'], w, label='Non-Verified', color='#7c6af5', alpha=0.85, edgecolor='none')
ax.bar(x + w/2, verif['Verified'], w, label='Verified', color='#56d1b0', alpha=0.85, edgecolor='none')
ax.set_xticks(x)
ax.set_xticklabels(verif.index, rotation=25)
ax.set_title('Verified vs Non-Verified Avg Engagement', color='#e2e4ef')
ax.set_ylabel('Avg Total Engagement')
ax.legend(facecolor='#1a1d27', edgecolor='#3a3f52', labelcolor='#c8cad8')
ax.grid(axis='y', alpha=0.4)
ax.set_yscale('log')

plt.tight_layout()
plt.savefig(SAVE + '06_regional.png', dpi=150, bbox_inches='tight', facecolor='#0f1117')
plt.close()
print("Fig 6 saved")

print("\nAll 6 figures saved to images/ folder!")
