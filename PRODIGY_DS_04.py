import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns
import os

sns.set_style("whitegrid")

url = "https://raw.githubusercontent.com/Prodigy-InfoTech/data-science-datasets/main/Task%204/twitter_training.csv"
df = pd.read_csv(url, header=None, names=["ID", "Entity", "Sentiment", "Text"])

print("Shape:", df.shape)
print("\nFirst 5 rows:")
print(df.head())

print("\nMissing values:")
print(df.isnull().sum())

df = df.dropna()
df = df.drop_duplicates()
print("\nShape after cleaning:", df.shape)

print("\nSentiment distribution:")
print(df["Sentiment"].value_counts())

print("\nTop 10 entities:")
print(df["Entity"].value_counts().head(10))

fig, axes = plt.subplots(2, 2, figsize=(14, 10))

df["Sentiment"].value_counts().plot.pie(
    autopct="%1.1f%%", ax=axes[0, 0], colors=["#2ecc71", "#e74c3c", "#3498db", "#95a5a6"]
)
axes[0, 0].set_title("Sentiment Distribution")
axes[0, 0].set_ylabel("")

top_entities = df["Entity"].value_counts().head(10).index
df_top = df[df["Entity"].isin(top_entities)]
pd.crosstab(df_top["Entity"], df_top["Sentiment"]).plot.bar(stacked=True, ax=axes[0, 1])
axes[0, 1].set_title("Sentiment by Top 10 Entities")
axes[0, 1].tick_params(axis="x", rotation=45)
axes[0, 1].legend(title="Sentiment", bbox_to_anchor=(1.0, 1))

sns.countplot(data=df, y="Entity", hue="Sentiment", order=df["Entity"].value_counts().head(10).index, ax=axes[1, 0])
axes[1, 0].set_title("Sentiment Count by Entity")
axes[1, 0].legend(title="Sentiment", bbox_to_anchor=(1.0, 1))

entity_sentiment_pct = pd.crosstab(df_top["Entity"], df_top["Sentiment"], normalize="index") * 100
entity_sentiment_pct.plot(kind="barh", stacked=True, ax=axes[1, 1], color=["#e74c3c", "#95a5a6", "#3498db", "#2ecc71"])
axes[1, 1].set_title("Sentiment % by Entity")
axes[1, 1].set_xlabel("Percentage")
axes[1, 1].legend(title="Sentiment", bbox_to_anchor=(1.0, 1))

plt.tight_layout()
save_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "visualizations.png")
plt.savefig(save_path, dpi=200, bbox_inches="tight")
plt.close()
print(f"\nVisualizations saved at: {save_path}")

print("\n" + "-" * 40)
print("KEY FINDINGS")
print("-" * 40)
print(f"1. Total records after cleaning: {len(df)}")
print(f"2. Most common sentiment: {df['Sentiment'].value_counts().index[0]}")
print(f"3. Most discussed entity: {df['Entity'].value_counts().index[0]}")
