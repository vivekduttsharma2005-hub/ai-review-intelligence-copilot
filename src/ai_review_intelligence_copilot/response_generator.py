
import os
from dotenv import load_dotenv

load_dotenv()


def generate_reply(review_text, analysis):

    issues = [
        item["category"]
        for item in analysis["issues"]
    ]

    issue_text = ", ".join(issues) if issues else "your feedback"

    # Default fallback response
    reply = (
        f"We sincerely apologize for your experience. "
        f"We understand your concern regarding {issue_text}. "
        f"Our team will investigate this matter and work "
        f"towards resolving it. Thank you for your feedback."
    )

    action = (
        f"Investigate the reported issue(s): {issue_text}. "
        f"Assign the concern to the responsible branch team "
        f"and record the corrective action."
    )

    # Optional Groq integration
    api_key = os.getenv("GROQ_API_KEY")

    if api_key:
        try:
            from groq import Groq

            client = Groq(api_key=api_key)

            response = client.chat.completions.create(
                model="openai/gpt-oss-120b",
                messages=[
                    {
                        "role": "system",
                        "content": (
                            "You are a professional customer "
                            "support assistant. Generate a polite "
                            "reply and one practical internal action. "
                            "Never claim that a refund or repair "
                            "has already happened. Return reply and "
                            "action on separate lines."
                        )
                    },
                    {
                        "role": "user",
                        "content": (
                            f"Customer review: {review_text}\n"
                            f"Detected issues: {issue_text}\n"
                            f"Urgency: {analysis['urgency']}"
                        )
                    }
                ],
                temperature=0.3
            )

            generated = response.choices[0].message.content

            lines = generated.strip().split("\n")

            if len(lines) >= 2:
                reply = lines[0].replace("Reply:", "").strip()
                action = lines[1].replace("Action:", "").strip()

        except Exception as error:
            print("Groq unavailable. Using fallback:", error)

    return {
        "reply": reply,
        "action": action,
        "status": "Pending Approval"
    }
