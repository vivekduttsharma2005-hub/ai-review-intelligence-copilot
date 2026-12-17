
from datetime import timedelta, date

import streamlit as st
import pandas as pd

from ai_review_intelligence_copilot.analyzer import analyze_review
from ai_review_intelligence_copilot.response_generator import generate_reply


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="AI Review Intelligence Copilot",
    page_icon="📊",
    layout="wide"
)

st.title("AI Review Intelligence Copilot")
st.caption("Complaint se fix tak | Multi-branch review intelligence")


# --------------------------------------------------
# SESSION STATE
# --------------------------------------------------

if "review_actions" not in st.session_state:
    st.session_state.review_actions = {}

if "action_tracker" not in st.session_state:
    st.session_state.action_tracker = {}


# --------------------------------------------------
# CSV UPLOAD
# --------------------------------------------------

uploaded_file = st.file_uploader(
    "Upload customer reviews CSV",
    type=["csv"]
)

try:
    if uploaded_file is not None:
        df = pd.read_csv(uploaded_file)
    else:
        df = pd.read_csv("data/sample_reviews.csv")

except Exception as error:
    st.error(f"Unable to read CSV: {error}")
    st.stop()


required_columns = [
    "review_id",
    "branch",
    "review_date",
    "rating",
    "review_text"
]

if not all(col in df.columns for col in required_columns):
    st.error(f"CSV must contain: {required_columns}")
    st.stop()

if df.empty:
    st.warning("No reviews found in the dataset.")
    st.stop()

df["review_date"] = pd.to_datetime(
    df["review_date"],
    errors="coerce"
).dt.date

df["rating"] = pd.to_numeric(
    df["rating"],
    errors="coerce"
)

df = df.dropna(
    subset=["review_id", "branch", "rating", "review_text"]
).copy()

if df.empty:
    st.error("No valid reviews available.")
    st.stop()


# --------------------------------------------------
# REVIEW ANALYSIS
# --------------------------------------------------

df["analysis"] = df.apply(
    lambda row: analyze_review(
        row["review_text"],
        row["rating"]
    ),
    axis=1
)

df["sentiment"] = df["analysis"].apply(
    lambda x: x["sentiment"]
)

df["urgency"] = df["analysis"].apply(
    lambda x: x["urgency"]
)


# --------------------------------------------------
# BUSINESS OVERVIEW
# --------------------------------------------------

st.header("Business Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Reviews", len(df))

col2.metric(
    "Negative Reviews",
    int((df["sentiment"] == "Negative").sum())
)

col3.metric(
    "High Urgency",
    int((df["urgency"] == "High").sum())
)

col4.metric(
    "Branches",
    df["branch"].nunique()
)


# --------------------------------------------------
# DASHBOARD CHARTS
# --------------------------------------------------

st.header("Review Insights")

chart1, chart2 = st.columns(2)

with chart1:
    st.write("Sentiment Distribution")
    st.bar_chart(df["sentiment"].value_counts())

with chart2:
    st.write("Branch-wise Reviews")
    st.bar_chart(df.groupby("branch").size())


# --------------------------------------------------
# CUSTOMER REVIEWS
# --------------------------------------------------

st.header("Customer Reviews")

st.dataframe(
    df[
        [
            "review_id",
            "branch",
            "rating",
            "sentiment",
            "urgency",
            "review_text"
        ]
    ],
    width="stretch"
)


# --------------------------------------------------
# REVIEW INVESTIGATION
# --------------------------------------------------

st.header("Review Investigation")

review_ids = df["review_id"].astype(str).tolist()

selected_id = st.selectbox(
    "Select a review",
    review_ids
)

selected_row = df[
    df["review_id"].astype(str) == selected_id
].iloc[0]

analysis = selected_row["analysis"]

st.write("**Customer Review:**")
st.write(selected_row["review_text"])

st.write("**Sentiment:**", analysis["sentiment"])
st.write("**Urgency:**", analysis["urgency"])
st.write("**Urgency Reason:**", analysis["urgency_reason"])

st.write("**Detected Issues:**")

if analysis["issues"]:
    for issue in analysis["issues"]:
        st.write(f"- {issue['category']}")

        for evidence in issue["evidence"]:
            st.caption(f"Evidence: {evidence}")
else:
    st.write("No specific issue detected.")


# --------------------------------------------------
# AI REPLY GENERATION
# --------------------------------------------------

if st.button("Generate AI Reply & Action"):

    result = generate_reply(
        selected_row["review_text"],
        analysis
    )

    st.session_state.review_actions[selected_id] = {
        "reply": result["reply"],
        "action": result["action"],
        "status": "Pending Approval"
    }


record = st.session_state.review_actions.get(selected_id)

if record:

    st.divider()
    st.subheader("AI-Generated Response")

    edited_reply = st.text_area(
        "Customer Reply (editable)",
        value=record["reply"],
        key=f"reply_{selected_id}"
    )

    edited_action = st.text_area(
        "Internal Action (editable)",
        value=record["action"],
        key=f"action_{selected_id}"
    )

    st.write("Approval Status:", record["status"])

    approve_col, reject_col = st.columns(2)

    with approve_col:

        if st.button(
            "Approve",
            key=f"approve_{selected_id}"
        ):

            record["reply"] = edited_reply
            record["action"] = edited_action
            record["status"] = "Approved"

            # Create a business action task
            st.session_state.action_tracker[selected_id] = {
                "branch": selected_row["branch"],
                "issue": ", ".join(
                    item["category"]
                    for item in analysis["issues"]
                ) or "General Feedback",
                "action": edited_action,
                "status": "Pending",
                "completion_date": None
            }

            st.rerun()

    with reject_col:

        if st.button(
            "Reject",
            key=f"reject_{selected_id}"
        ):

            record["status"] = "Rejected"
            st.rerun()

    if record["status"] == "Approved":
        st.success("Reply and action approved by manager.")

    elif record["status"] == "Rejected":
        st.error("AI-generated response rejected.")

    else:
        st.warning("Waiting for manager approval.")


# --------------------------------------------------
# APPROVAL SUMMARY
# --------------------------------------------------

st.divider()
st.header("Approval Summary")

if st.session_state.review_actions:

    approval_df = pd.DataFrame([
        {
            "Review ID": review_id,
            "Status": item["status"],
            "Internal Action": item["action"]
        }
        for review_id, item
        in st.session_state.review_actions.items()
    ])

    st.dataframe(
        approval_df,
        width="stretch"
    )

else:
    st.info("No AI responses generated yet.")


# --------------------------------------------------
# BUSINESS ACTION TRACKER
# --------------------------------------------------

st.divider()
st.header("Business Action Tracker")

st.caption(
    "Track corrective actions from approval to completion."
)

if st.session_state.action_tracker:

    for review_id, task in st.session_state.action_tracker.items():

        with st.expander(
            f"{review_id} | {task['branch']} | {task['status']}"
        ):

            st.write("**Branch:**", task["branch"])
            st.write("**Issue:**", task["issue"])
            st.write("**Corrective Action:**", task["action"])

            status_options = [
                "Pending",
                "In Progress",
                "Completed"
            ]

            new_status = st.selectbox(
                "Update task status",
                status_options,
                index=status_options.index(task["status"]),
                key=f"task_status_{review_id}"
            )

            if new_status == "Completed":

                completion_date = st.date_input(
                    "Actual completion date",
                    value=(
                        task["completion_date"]
                        if task["completion_date"]
                        else date.today()
                    ),
                    key=f"completion_{review_id}"
                )

            else:
                completion_date = None

            if st.button(
                "Save Task",
                key=f"save_task_{review_id}"
            ):

                task["status"] = new_status

                task["completion_date"] = (
                    completion_date
                    if new_status == "Completed"
                    else None
                )

                st.success("Task updated successfully!")
                st.rerun()

else:
    st.info("No approved actions yet. Approve a review to create a task.")


# --------------------------------------------------
# ACTION TRACKER SUMMARY
# --------------------------------------------------

if st.session_state.action_tracker:

    tracker_summary = pd.DataFrame([
        {
            "Review ID": review_id,
            "Branch": task["branch"],
            "Issue": task["issue"],
            "Status": task["status"],
            "Completion Date": task["completion_date"]
        }
        for review_id, task
        in st.session_state.action_tracker.items()
    ])

    st.subheader("Action Summary")

    st.dataframe(
        tracker_summary,
        width="stretch"
    )

    csv_data = tracker_summary.to_csv(
        index=False
    ).encode("utf-8")

    st.download_button(
        "Download Action Report CSV",
        data=csv_data,
        file_name="action_tracker_report.csv",
        mime="text/csv"
    )


# --------------------------------------------------
# 14-DAY BEFORE VS AFTER FIX TRACKER
# --------------------------------------------------

st.divider()
st.header("14-Day Before vs After Fix Tracker")

st.write(
    "Compare complaint share before and after "
    "a completed corrective action."
)

completed_tasks = {
    review_id: task
    for review_id, task
    in st.session_state.action_tracker.items()
    if task["status"] == "Completed"
    and task["completion_date"] is not None
}

if completed_tasks:

    selected_task_id = st.selectbox(
        "Select completed corrective action",
        list(completed_tasks.keys()),
        format_func=lambda key: (
            f"{key} | "
            f"{completed_tasks[key]['branch']} | "
            f"{completed_tasks[key]['issue']}"
        )
    )

    selected_task = completed_tasks[selected_task_id]

    selected_branch = selected_task["branch"]
    selected_issue = selected_task["issue"]
    action_date = selected_task["completion_date"]

    st.write("**Branch:**", selected_branch)
    st.write("**Issue:**", selected_issue)
    st.write("**Completed on:**", action_date)

    before_start = action_date - timedelta(days=14)
    before_end = action_date

    after_start = action_date
    after_end = action_date + timedelta(days=14)

    branch_df = df[
        (df["branch"] == selected_branch)
        & df["review_date"].notna()
    ].copy()

    before_df = branch_df[
        (branch_df["review_date"] >= before_start)
        & (branch_df["review_date"] < before_end)
    ]

    after_df = branch_df[
        (branch_df["review_date"] >= after_start)
        & (branch_df["review_date"] < after_end)
    ]

    # Match the selected issue category
    def count_issue_reviews(data, category):

        return data["analysis"].apply(
            lambda result: any(
                issue["category"] == category
                for issue in result["issues"]
            )
        ).sum()

    before_total = len(before_df)
    after_total = len(after_df)

    before_issues = count_issue_reviews(
        before_df,
        selected_issue
    )

    after_issues = count_issue_reviews(
        after_df,
        selected_issue
    )

    st.subheader("Comparison Results")

    col1, col2 = st.columns(2)

    col1.metric("Before: Total Reviews", before_total)
    col2.metric("After: Total Reviews", after_total)

    st.write(
        f"Before: {before_start} to "
        f"{before_end - timedelta(days=1)}"
    )

    st.write(
        f"After: {after_start} to "
        f"{after_end - timedelta(days=1)}"
    )

    minimum_reviews = 5

    if (
        before_total < minimum_reviews
        or after_total < minimum_reviews
    ):

        st.warning(
            "Not enough data. At least 5 reviews "
            "are required in EACH 14-day period."
        )

    else:

        before_share = (
            before_issues / before_total
        ) * 100

        after_share = (
            after_issues / after_total
        ) * 100

        improvement = before_share - after_share

        result1, result2, result3 = st.columns(3)

        result1.metric(
            "Before Complaint Share",
            f"{before_share:.1f}%"
        )

        result2.metric(
            "After Complaint Share",
            f"{after_share:.1f}%"
        )

        result3.metric(
            "Change",
            f"{improvement:.1f} pp"
        )

        if improvement > 0:

            st.success(
                "Complaint share decreased after the action."
            )

        elif improvement < 0:

            st.error(
                "Complaint share increased after the action."
            )

        else:

            st.info(
                "Complaint share remained unchanged."
            )

        st.caption(
            "This is an observational comparison, "
            "not proof that the corrective action caused the change."
        )

else:

    st.info(
        "Complete at least one approved action to enable "
        "the impact tracker."
    )


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.divider()

st.caption(
    "AI Review Intelligence Copilot | "
    "Human-in-the-loop decision support | "
    "Prototype version"
)

