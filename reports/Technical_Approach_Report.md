# Technical Approach Report
## AI Review Intelligence Copilot — Complaint se Fix Tak

**Prepared by:** Vivek Dutt Sharma  
**Project Type:** AI/ML Engineering Proof of Concept  
**Language:** Python 3.13  
**Status:** Working Prototype

---

## 1. Introduction

AI Review Intelligence Copilot is a Python-based application that processes customer reviews and converts them into structured business insights.

The application follows a modular approach that separates review analysis, response generation, dashboard presentation and corrective action tracking.

The main objective is to demonstrate an end-to-end workflow connecting customer feedback with human-reviewed operational actions.

## 2. System Architecture

The application follows this workflow:

```text
Customer Reviews (CSV)
          |
          v
     Data Validation
          |
          v
    Review Analyzer
          |
     +----+-----+
     |    |     |
 Sentiment Issues Urgency
     |    |     |
     +----+-----+
          |
          v
   Evidence Extraction
          |
          v
  AI Reply & Action Draft
          |
          v
 Human Approval / Rejection
          |
          v
   Corrective Action Tracker
          |
          v
  14-Day Impact Comparison
          |
          v
    Streamlit Dashboard
```

## 3. Technology Stack

| Component | Technology | Purpose |
|---|---|---|
| Programming | Python 3.13 | Application logic |
| Interface | Streamlit | Interactive dashboard |
| Data Processing | Pandas | CSV handling and analysis |
| Visualization | Plotly | Charts and analytics |
| NLP Prototype | Python Regex | Keyword-based issue detection |
| AI Generation | Groq API | Optional response generation |
| Environment | uv | Dependency management |
| Version Control | Git | Source code management |
| Hosting (development) | Local Streamlit server | Running the prototype |

## 4. Data Ingestion and Validation

The application accepts customer review data through CSV upload and also provides a sample dataset.

Expected input columns:

- `review_id`
- `branch`
- `review_date`
- `rating`
- `review_text`

Pandas is used to load and process the dataset.

Validation includes checking required columns, converting review dates, handling numeric ratings and removing rows with missing required values.

This helps maintain a consistent input structure for downstream analysis.

## 5. Sentiment Classification

The current prototype uses customer ratings to classify sentiment.

| Rating | Sentiment |
|---|---|
| 4–5 | Positive |
| 3 | Neutral |
| 1–2 | Negative |

This approach is computationally inexpensive and easy to interpret.

**Trade-off:** Rating-based sentiment does not fully understand the emotional meaning of review text. A customer may give a high rating while describing a problem.

## 6. Multi-Label Issue Detection

A single review may contain multiple operational complaints.

For example:

"AC was not working, bathroom was dirty and staff was rude."

The analyzer identifies:

- Maintenance
- Cleanliness
- Staff Behaviour

The current prototype uses predefined keyword dictionaries and regular-expression matching.

### Supported Issue Categories

1. Maintenance
2. Cleanliness
3. Staff Behaviour
4. Food Quality
5. Delivery
6. Payment / Fraud
7. Internet

### Why Multi-Label Classification?

Traditional single-label classification assigns only one category to a review.

However, real customer feedback often describes multiple problems. Multi-label detection allows the system to identify several issues from the same review.

## 7. Evidence Extraction

The analyzer identifies sentences containing matching issue keywords.

These sentences are displayed alongside the detected categories.

This improves transparency because managers can inspect the evidence behind an automated classification.

The current implementation uses sentence splitting and keyword matching, not semantic evidence extraction.

## 8. Urgency Classification

The application assigns one of three urgency levels.

| Urgency | General Logic |
|---|---|
| High | Explicit safety, fraud or legal risk indicators |
| Medium | Negative sentiment with low rating or multiple detected issues |
| Low | Other complaints and non-critical feedback |

The analyzer uses predefined high-risk keywords for critical indicators.

This is a prototype rule system and requires further validation before real operational use.

## 9. AI-Assisted Response Generation

The response generator creates two outputs:

1. Customer-facing reply.
2. Internal corrective action.

### Optional Groq Integration

When a Groq API key is configured, the application attempts to generate responses using the configured LLM.

The prompt instructs the model to generate professional communication and practical actions without falsely claiming that an issue has already been resolved.

### Fallback Mechanism

If the API key is missing or the API call fails, the application uses predefined template-based responses.

This keeps the prototype functional without requiring an external LLM service.

## 10. Human-in-the-Loop Workflow

AI-generated suggestions are not automatically published.

The manager can:

- Review the generated response.
- Edit the response.
- Approve the suggestion.
- Reject the suggestion.

Approved corrective actions are added to the action tracker.

This design provides human oversight and reduces the risk of automatically sending inaccurate customer communications.

## 11. Corrective Action Tracking

Approved actions are tracked using three statuses:

- Pending
- In Progress
- Completed

The tracker maintains relevant information such as branch, issue category, action description and completion date.

The current implementation uses Streamlit session state, so records are temporary and are not stored permanently.

## 12. Complaint Impact Measurement

The prototype supports a before-and-after comparison around a completed corrective action.

It evaluates two 14-day windows:

- Before the action completion date.
-