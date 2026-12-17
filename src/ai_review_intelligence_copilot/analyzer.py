
import re

ISSUE_KEYWORDS = {
    "Maintenance": [
        "ac", "not working", "broken", "repair",
        "electricity", "wiring"
    ],
    "Cleanliness": [
        "dirty", "ganda", "hygiene",
        "unhygienic", "not clean", "bad smell"
    ],
    "Staff Behaviour": [
        "rude", "bad behaviour", "bad behavior",
        "unhelpful", "misbehaved", "did not help"
    ],
    "Food Quality": [
        "food was cold", "bad food", "bad taste",
        "food quality", "wrong food", "tasteless"
    ],
    "Delivery": [
        "late", "delay", "delivery", "der"
    ],
    "Payment / Fraud": [
        "payment", "refund", "deducted",
        "fraud", "unauthorized"
    ],
    "Internet": [
        "wifi", "internet", "connection",
        "disconnect", "slow"
    ],
}

HIGH_RISK_KEYWORDS = [
    "safety", "fraud", "legal", "unsafe",
    "unauthorized", "electrical wiring"
]


def analyze_review(review_text, rating):

    text = str(review_text).lower()

    sentences = re.split(r"[.!?]+", text)

    detected_issues = []

    for category, keywords in ISSUE_KEYWORDS.items():

        evidence = []

        for sentence in sentences:

            for keyword in keywords:

                pattern = (
                    r"(?<!\w)"
                    + re.escape(keyword)
                    + r"(?!\w)"
                )

                if re.search(pattern, sentence):
                    evidence.append(sentence.strip())
                    break

        if evidence:
            detected_issues.append({
                "category": category,
                "evidence": evidence
            })

    # Rating-based sentiment baseline
    if rating >= 4:
        sentiment = "Positive"
    elif rating <= 2:
        sentiment = "Negative"
    else:
        sentiment = "Neutral"

    # Risk-based urgency
    if any(keyword in text for keyword in HIGH_RISK_KEYWORDS):

        urgency = "High"
        reason = "Safety, fraud or legal risk detected."

    elif sentiment == "Negative" and (
        rating <= 2 or len(detected_issues) >= 2
    ):

        urgency = "Medium"
        reason = "Negative review with low rating or multiple issues."

    elif sentiment == "Negative":

        urgency = "Low"
        reason = "Negative review without multiple detected issues."

    else:

        urgency = "Low"
        reason = "No critical complaint detected."

    return {
        "sentiment": sentiment,
        "issues": detected_issues,
        "urgency": urgency,
        "urgency_reason": reason
    }
