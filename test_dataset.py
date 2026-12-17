
import pandas as pd

from ai_review_intelligence_copilot.analyzer import analyze_review

# Load customer reviews
df = pd.read_csv("data/sample_reviews.csv")

# Apply our analyzer to every review
df["analysis"] = df.apply(
    lambda row: analyze_review(
        row["review_text"],
        row["rating"]
    ),
    axis=1
)

# Extract sentiment and urgency
df["sentiment"] = df["analysis"].apply(
    lambda result: result["sentiment"]
)

df["urgency"] = df["analysis"].apply(
    lambda result: result["urgency"]
)

# Display results
print("\nREVIEW ANALYSIS")
print(df[["review_id", "branch", "sentiment", "urgency"]])

print("\nSENTIMENT SUMMARY")
print(df["sentiment"].value_counts())

print("\nURGENCY SUMMARY")
print(df["urgency"].value_counts())

print("\nBRANCH-WISE REVIEW COUNT")
print(df.groupby("branch")["review_id"].count())
for _, row in df[df["urgency"] == "Medium"].iterrows():
    print("\nReview:", row["review_id"])
    print("Text:", row["review_text"])
    print("Detected issues:", row["analysis"]["issues"])