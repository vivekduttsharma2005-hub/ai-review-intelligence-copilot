
from ai_review_intelligence_copilot.analyzer import analyze_review
from ai_review_intelligence_copilot.response_generator import generate_reply

review = "AC was not working and staff did not help."

analysis = analyze_review(review, 1)

result = generate_reply(review, analysis)

print("CUSTOMER REPLY:")
print(result["reply"])

print("\nINTERNAL ACTION:")
print(result["action"])

print("\nSTATUS:")
print(result["status"])
