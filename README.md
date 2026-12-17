# AI Review Intelligence Copilot
### Complaint se Fix Tak — AI-Powered Review Analysis & Corrective Action Tracking

An AI-powered review intelligence prototype that transforms customer feedback into actionable business insights. It analyzes customer reviews, detects recurring issues, prioritizes complaints, generates response drafts, and tracks corrective actions with human approval.

## Overview

Businesses receive customer reviews across multiple branches, but identifying recurring problems and ensuring corrective action can be difficult.

AI Review Intelligence Copilot helps bridge this gap by converting unstructured customer feedback into structured operational insights.

The system supports review analysis, issue detection, urgency classification, AI-assisted response generation, human approval, and action tracking.

## Key Features

- **Sentiment Analysis:** Classifies reviews as Positive, Negative, or Neutral.
- **Multi-Label Issue Detection:** Identifies Maintenance, Cleanliness, Staff Behaviour, Food Quality, Delivery, Payment / Fraud, and Internet issues.
- **Evidence Extraction:** Shows the review text supporting each detected issue.
- **Urgency Classification:** Assigns High, Medium, or Low priority.
- **AI Response Generation:** Generates customer reply and internal corrective action drafts.
- **Human-in-the-Loop Approval:** Allows users to approve, edit, or reject generated suggestions.
- **Business Action Tracker:** Tracks corrective actions through Pending, In Progress, and Completed.
- **Branch-Level Analytics:** Displays review trends and complaint patterns across branches.
- **Impact Measurement:** Compares complaint share before and after a completed action using 14-day windows.
- **CSV Export:** Exports action tracking data for reporting.
## Application Screenshots

### 1. Main Dashboard
![Main Dashboard](screenshots/01_dashboard.webp)

### 2. Review Analysis
![Review Analysis](screenshots/04_review_analysis.webp)

### 3. AI Response & Human Approval
![AI Response and Approval](screenshots/02_ai_response_approval.webp)

### 4. Business Action Tracker
![Business Action Tracker](screenshots/03_action_tracker.webp)


  

## System Architecture

```text
Customer Reviews (CSV)
          |
          v
     Data Validation
          |
          v
    Review Analyzer
    /      |       \
Sentiment Issues  Urgency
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
   Business Action Tracker
          |
          v
  14-Day Impact Comparison
          |
          v
     Dashboard & Reports
```

## Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python 3.13 |
| User Interface | Streamlit |
| Data Processing | Pandas |
| Visualization | Plotly |
| NLP Prototype | Rule-Based Keyword Matching |
| AI Response Generation | Groq API (Optional) |
| Environment Management | uv |
| Version Control | Git & GitHub |

## Project Structure

```text
ai-review-intelligence-copilot/
│
├── app.py
├── data/
│   └── sample_reviews.csv
│
├── src/
│   └── ai_review_intelligence_copilot/
│       ├── __init__.py
│       ├── analyzer.py
│       └── response_generator.py
│
├── test_analyzer.py
├── test_dataset.py
├── test_response.py
│
├── README.md
├── pyproject.toml
├── uv.lock
└── .gitignore
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/vivekduttsharma2005-hub/ai-review-intelligence-copilot.git
cd ai-review-intelligence-copilot
```

### 2. Install dependencies

Install Python 3.13 and uv, then run:

```bash
uv sync
```

### 3. Run the application

```bash
uv run streamlit run app.py
```

Open the local URL displayed in your terminal.

## Optional Groq API Configuration

The application supports optional AI-assisted response generation through Groq.

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key
```

Without an API key, the application uses its built-in fallback response generator.

**Security:** Never commit your `.env` file or expose API keys publicly.

## Input Dataset

The sample CSV dataset contains the following columns:

| Column | Description |
|---|---|
| review_id | Unique review identifier |
| branch | Branch associated with the review |
| review_date | Date of customer review |
| rating | Customer rating |
| review_text | Written customer feedback |

The repository includes a small synthetic dataset for demonstration and testing.

## Impact Measurement

The prototype compares complaint share in two 14-day periods:

**Complaint Share**

`(Issue-related reviews / Total reviews) × 100`

**Improvement**

`Before Complaint Share − After Complaint Share`

The comparison is available only when at least five reviews exist in each period.

This is an observational comparison and does not establish that the corrective action caused the change.

## Testing

Run the included test scripts:

```bash
uv run python test_analyzer.py
uv run python test_dataset.py
uv run python test_response.py
```

## Current Limitations

- Issue and sentiment detection currently use rule-based logic rather than a trained NLP model.
- The included dataset is synthetic and small.
- Application actions and approvals are stored in Streamlit session state.
- No production authentication or role-based access control is implemented.
- Before-and-after comparison does not prove causation.
- Multilingual understanding is limited by the current keyword rules.

## Future Improvements

- Multilingual NLP using transformer-based models.
- RAG-based business knowledge integration.
- Persistent PostgreSQL storage.
- User authentication and role-based access control.
- Advanced branch-level analytics.
- Automated issue assignment and notifications.
- Improved evaluation using real-world review datasets.

## Project Status

**Working Proof of Concept (POC)**

Developed as an AI/ML engineering project to explore how customer feedback can be converted into measurable business actions through AI-assisted workflows and human oversight.

## Author

**Vivek Dutt Sharma**

GitHub: https://github.com/vivekduttsharma2005-hub

---

*Built with Python, Streamlit, Pandas, and Groq.*
