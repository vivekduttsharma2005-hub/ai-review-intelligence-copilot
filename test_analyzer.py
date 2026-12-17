from ai_review_intelligence_copilot.analyzer import analyze_review

review = "AC was not working, bathroom was dirty and staff was rude."

result = analyze_review(review, 1)

print("Sentiment:", result["sentiment"])
print("Urgency:", result["urgency"])
print("Reason:", result["urgency_reason"])

print("\nDetected Issues:")

for issue in result["issues"]:
    print("Category:", issue["category"])
    print("Evidence:", issue["evidence"])
