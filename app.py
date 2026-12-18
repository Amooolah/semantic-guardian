import plotly.graph_objects as go
import io
import pandas as pd
import streamlit as st

from src.pipeline import run_pipeline


# ==============================
# Page Configuration
# ==============================

st.set_page_config(
    page_title="Semantic Guardian",
    page_icon="🛡️",
    layout="wide"
)


# ==============================
# Session State
# ==============================

if "analysis_results" not in st.session_state:
    st.session_state.analysis_results = None


# ==============================
# Custom Design
# ==============================

st.markdown("""
<style>
.stApp {
    background-color: #142D4E;
    color: #F5F8FF;
}

h1, h2, h3 {
    color: #FFFFFF !important;
}

p, label, span, div {
    color: #F0F4FC;
}

[data-testid="stMetric"] {
    background-color: #24466D;
    padding: 18px;
    border-radius: 12px;
    border: 1px solid #547BA5;
}

[data-testid="stMetricLabel"],
[data-testid="stMetricValue"] {
    color: #FFFFFF !important;
}

.stButton > button {
    background-color: #4A90E2;
    color: #FFFFFF !important;
    border-radius: 10px;
    border: none;
    font-weight: bold;
}

.stButton > button:hover {
    background-color: #75AEF0;
    color: #142D4E !important;
}

[data-testid="stDataFrame"] {
    background-color: #24466D;
    border: 1px solid #547BA5;
    border-radius: 10px;
}

[data-testid="stDataFrame"] * {
    color: #F5F8FF !important;
}
</style>
""", unsafe_allow_html=True)


# ==============================
# Application Header
# ==============================

st.title("🛡️ Semantic Guardian")

st.subheader(
    "AI-Powered Data Quality and Anomaly Detection"
)

st.write(
    "An intelligent system for detecting data quality issues "
    "using rule-based validation and machine learning."
)


# ==============================
# Data Validation Rules
# ==============================

st.subheader("Data Validation Rules")

with st.expander("View Validation Rules"):

    st.markdown("""
    **1. Missing Values**
    - Required fields must not be empty.

    **2. Duplicate Records**
    - Duplicate records are detected.

    **3. Age Validation**
    - Age must be greater than zero.

    **4. Experience Validation**
    - Years of experience cannot be negative.
    - Experience is checked against age.

    **5. Record ID Validation**
    - Record ID must not be empty.

    **6. Machine Learning**
    - Unusual patterns are detected using Isolation Forest.
    """)


# ==============================
# Upload Dataset
# ==============================

st.subheader("Upload Your Dataset")

uploaded_file = st.file_uploader(
    "Choose a CSV or Excel file",
    type=["csv", "xlsx"]
)

uploaded_df = None

if uploaded_file is not None:

    try:

        if uploaded_file.name.endswith(".csv"):
            uploaded_df = pd.read_csv(uploaded_file)

        else:
            uploaded_df = pd.read_excel(uploaded_file)

        required_columns = [
            "record_id",
            "age",
            "years_experience",
            "education_level",
            "employment_status"
        ]

        missing_columns = [
            col for col in required_columns
            if col not in uploaded_df.columns
        ]

        if missing_columns:

            st.error(
                f"Missing required columns: {missing_columns}"
            )

            uploaded_df = None

        else:

            st.success("File uploaded successfully!")

            st.subheader("Uploaded Dataset Preview")

            st.dataframe(
                uploaded_df.head(10),
                use_container_width=True
            )

            st.write("Uploaded rows:", len(uploaded_df))

    except Exception as e:

        st.error(f"Error reading file: {e}")


# ==============================
# Run Analysis
# ==============================

if st.button("Run Data Quality Analysis"):

    if uploaded_df is None:

        st.warning("Please upload a valid dataset first.")

    else:

        try:

            with st.spinner("Analyzing dataset..."):

                df, issues, anomalies, report = run_pipeline(
                    uploaded_df
                )

                st.session_state.analysis_results = {
                    "df": df,
                    "issues": issues,
                    "anomalies": anomalies,
                    "report": report
                }

            st.success("Analysis completed successfully!")

        except Exception as e:

            st.error(f"Analysis error: {e}")


# ==============================
# Display Saved Analysis Results
# ==============================

if st.session_state.analysis_results is not None:

    df = st.session_state.analysis_results["df"]

    issues = st.session_state.analysis_results["issues"]

    anomalies = st.session_state.analysis_results["anomalies"]

    report = st.session_state.analysis_results["report"]


    # ==============================
    # Analysis Summary
    # ==============================

    # ==============================
    # Executive Summary
    # ==============================

    st.subheader("📋 Executive Summary")

    total_records = len(report)

    needs_review = (
        report["final_status"] == "Needs Review"
    ).sum()

    normal_records = (
        report["final_status"] == "Normal"
    ).sum()

    review_percentage = (
        needs_review / total_records * 100
        if total_records > 0 else 0
    )

    total_issues = len(issues)

    total_anomalies = (
        anomalies["status"] == "Anomaly"
    ).sum()

    st.info(
        f"""
        The analysis examined **{total_records} records**.

        - **Normal Records:** {normal_records}
        - **Records Requiring Review:** {needs_review}
        - **Review Rate:** {review_percentage:.1f}%
        - **Detected Rule-Based Issues:** {total_issues}
        - **ML Anomalies:** {total_anomalies}

        The results help identify data quality problems
        and unusual patterns that may require further investigation.
        """
    )

    st.subheader("Data Quality Summary")

    total_records = len(report)

    needs_review = (
        report["final_status"] == "Needs Review"
    ).sum()

    normal_records = (
        report["final_status"] == "Normal"
    ).sum()

    review_percentage = (
        needs_review / total_records * 100
        if total_records > 0 else 0
    )

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Records", total_records)

    col2.metric("Normal Records", normal_records)

    col3.metric("Needs Review", needs_review)

    col4.metric(
        "Review Rate",
        f"{review_percentage:.1f}%"
    )


    # ==============================
    # Data Quality Score
    # ==============================

    st.subheader("Data Quality Score")

    quality_score = (
        report["quality_score"].iloc[0]
        if not report.empty else 100
    )

    records_with_issues = (
        report["rule_issues"] > 0
    ).sum()

    col1, col2 = st.columns(2)

    col1.metric(
        "Overall Data Quality",
        f"{quality_score:.1f}%"
    )

    col2.metric(
        "Records with Issues",
        int(records_with_issues)
    )


    # Data Quality Gauge

   

    fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=quality_score,
        title={"text": "Overall Data Quality"},
        number={"suffix": "%"},
        gauge={
            "axis": {"range": [0, 100]},
            "bar": {"color": "#4A90E2"},
            "steps": [
                {"range": [0, 50], "color": "#F8D7DA"},
                {"range": [50, 75], "color": "#FFF3CD"},
                {"range": [75, 100], "color": "#D4EDDA"}
            ],
            "threshold": {
                "line": {"color": "#FFFFFF", "width": 4},
                "thickness": 0.75,
                "value": quality_score
            }
        }
    ))

    fig.update_layout(
        height=300,
        paper_bgcolor="#142D4E",
        font={"color": "#FFFFFF"}
    )

    st.plotly_chart(fig, use_container_width=True)

    # ==============================
    # Data Quality Report
    # ==============================

    st.subheader("Data Quality Report")

    st.dataframe(
        report,
        use_container_width=True
    )


    # ==============================
    # Record-Level Risk Assessment
    # ==============================

    st.subheader("🔎 Record-Level Risk Assessment")

    risk_report = report[
        [
            "row_number",
            "record_id",
            "rule_issues",
            "ml_status",
            "final_status"
        ]
    ].copy()
 

    # ==============================
    # Risk Assessment Summary
    # ==============================

    def classify_record(row):

        if row["rule_issues"] > 0 and row["ml_status"] == "Anomaly":
            return "Multiple Signals"

        elif row["rule_issues"] > 0:
            return "Rule-Based"

        elif row["ml_status"] == "Anomaly":
            return "ML-Based"

        else:
            return "No Issues Detected"

    risk_report["Detection Source"] = risk_report.apply(
        classify_record,
        axis=1
    )
    st.subheader("📊 Risk Assessment Summary")

    risk_counts = (
        risk_report["Detection Source"]
        .value_counts()
        .reindex(
            [
                "No Issues Detected",
                "Rule-Based",
                "ML-Based",
                "Multiple Signals"
            ],
            fill_value=0
        )
    )    # ==============================
    # Overall Risk Level
    # ==============================

    st.subheader("🚦 Overall Risk Level")

    review_rate = (
        (risk_report["final_status"] == "Needs Review").sum()
        / len(risk_report) * 100
        if len(risk_report) > 0 else 0
    )

    if review_rate < 20:
        risk_level = "Low"
        st.success(f"Overall Risk Level: {risk_level}")

    elif review_rate < 50:
        risk_level = "Medium"
        st.warning(f"Overall Risk Level: {risk_level}")

    else:
        risk_level = "High"
        st.error(f"Overall Risk Level: {risk_level}")

    st.write(f"Records requiring review: {review_rate:.1f}%")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "No Issues",
        int(risk_counts["No Issues Detected"])
    )

    col2.metric(
        "Rule-Based",
        int(risk_counts["Rule-Based"])
    )

    col3.metric(
        "ML-Based",
        int(risk_counts["ML-Based"])
    )

    col4.metric(
        "Multiple Signals",
        int(risk_counts["Multiple Signals"])
    )

    st.bar_chart(risk_counts)

   

    risk_report.rename(
        columns={
            "row_number": "Row Number",
            "record_id": "Record ID",
            "rule_issues": "Rule Issues",
            "ml_status": "ML Status",
            "final_status": "Final Status"
        },
        inplace=True
    )

    st.dataframe(
        risk_report,
        use_container_width=True
    )


    # ==============================
    # Data Quality Overview
    # ==============================

    st.subheader("Data Quality Overview")

    status_counts = report["final_status"].value_counts()

    st.bar_chart(status_counts)

    
    # ==============================
    # Data Quality Recommendations
    # ==============================

    st.subheader("💡 Data Quality Recommendations")

    if not issues.empty:

        recommendations = {
            "Missing Value": (
                "Review missing values and complete "
                "the required fields."
            ),

            "Duplicate Record": (
                "Review duplicate records and remove "
                "confirmed duplicates."
            ),

            "Logical Inconsistency": (
                "Verify the relationship between age "
                "and years of experience."
            ),

            "Invalid Age": (
                "Check age values and ensure they "
                "are greater than zero."
            ),

            "Invalid Experience": (
                "Review experience values and ensure "
                "they are not negative."
            )
        }

        for issue_type in issues["issue_type"].unique():

            matching_issues = issues[
                issues["issue_type"] == issue_type
            ]

            st.markdown(f"**{issue_type}**")

            st.info(
                recommendations.get(
                    issue_type,
                    "Review this issue and verify the affected records."
                )
            )

            st.caption(
                f"Affected records: {len(matching_issues)}"
            )

    else:

        st.success(
            "No recommendations needed. "
            "No rule-based issues were detected."
        )


    
    # ==============================
    # Machine Learning Recommendations
    # ==============================

    st.subheader("🤖 Machine Learning Recommendations")

    ml_anomalies = anomalies[
        anomalies["status"] == "Anomaly"
    ].copy()

    if not ml_anomalies.empty:

        st.warning(
            f"{len(ml_anomalies)} unusual records detected "
            "by the Machine Learning model."
        )

        st.info(
            "Review these records and investigate unusual "
            "patterns before making any data corrections."
        )

        st.dataframe(
            ml_anomalies,
            use_container_width=True
        )

    else:

        st.success(
            "No unusual patterns detected by the ML model."
        )


    # ==============================
    # Issues Distribution
    # ==============================

    st.subheader("Issues Distribution")

    if not issues.empty:

        issue_counts = issues["issue_type"].value_counts()

        st.bar_chart(issue_counts)

    else:

        st.success("No data quality issues detected!")


    # ==============================
    # Severity Distribution
    # ==============================

    st.subheader("Severity Distribution")

    if not issues.empty:

        severity_counts = (
            issues["severity"]
            .value_counts()
            .reindex(
                ["High", "Medium", "Low"],
                fill_value=0
            )
            .reset_index()
        )

        severity_counts.columns = [
            "Severity",
            "Count"
        ]

        st.bar_chart(
            severity_counts,
            x="Severity",
            y="Count",
            color="#4A90E2"
        )


        # ==============================
        # Severity Filter
        # ==============================

        st.subheader("Filter Issues by Severity")

        selected_severity = st.selectbox(
            "Select Severity Level",
            ["All", "High", "Medium", "Low"],
            key="severity_filter"
        )

        if selected_severity == "All":

            filtered_issues = issues

        else:

            filtered_issues = issues[
                issues["severity"] == selected_severity
            ]

        st.write(
            "Filtered Issues:",
            len(filtered_issues)
        )

        st.dataframe(
            filtered_issues,
            use_container_width=True
        )


        # ==============================
        # Download Filtered Issues CSV
        # ==============================

        issues_csv = filtered_issues.to_csv(
            index=False
        ).encode("utf-8-sig")

        # Recommendations Sheet

        recommendations_data = []

        recommendation_messages = {
            "Missing Value": (
                "Review missing values and complete "
                "the required fields."
            ),
            "Duplicate Record": (
                "Review duplicate records and remove "
                "confirmed duplicates."
            ),
            "Logical Inconsistency": (
                "Verify the relationship between age "
                "and years of experience."
            ),
            "Invalid Age": (
                "Check age values and ensure they "
                "are greater than zero."
            ),
            "Invalid Experience": (
                "Review experience values and ensure "
                "they are not negative."
            )
        }

        if not issues.empty:
            for issue_type in issues["issue_type"].unique():

                count = (
                    issues["issue_type"] == issue_type
                ).sum()

                recommendations_data.append({
                    "Issue Type": issue_type,
                    "Affected Records": int(count),
                    "Recommendation": recommendation_messages.get(
                        issue_type,
                        "Review and verify the affected records."
                    )
                })

        recommendations_df = pd.DataFrame(
            recommendations_data,
            columns=[
                "Issue Type",
                "Affected Records",
                "Recommendation"
            ]
        )
        
        st.download_button(
            label="Download Detected Issues CSV",
            data=issues_csv,
            file_name="semantic_guardian_issues.csv",
            mime="text/csv"
        )


        # ==============================
        # Download Filtered Issues Excel
        # ==============================

        filtered_excel = io.BytesIO()

        with pd.ExcelWriter(
            filtered_excel,
            engine="openpyxl"
        ) as writer:

            filtered_issues.to_excel(
                writer,
                index=False,
                sheet_name="Filtered Issues"
            )
             # Filtered Excel Formatting

            from openpyxl.styles import Font, PatternFill, Alignment

            worksheet = writer.sheets["Filtered Issues"]

            # Header Formatting
            for cell in worksheet[1]:
                cell.fill = PatternFill(
                    fill_type="solid",
                    fgColor="1F3A5F"
                )
                cell.font = Font(
                    name="Arial",
                    bold=True,
                    color="FFFFFF",
                    size=11
                )
                cell.alignment = Alignment(
                    horizontal="center",
                    vertical="center"
                )

            # Body Formatting
            for row in worksheet.iter_rows(min_row=2):
                for cell in row:
                    cell.font = Font(
                        name="Arial",
                        size=10,
                        color="1F3A5F"
                    )
                    cell.alignment = Alignment(
                        horizontal="center",
                        vertical="center"
                    )

            # Column Width
            for column_cells in worksheet.columns:
                max_length = max(
                    len(str(cell.value or ""))
                    for cell in column_cells
                )
                worksheet.column_dimensions[
                    column_cells[0].column_letter
                ].width = min(max_length + 4, 45)

            worksheet.freeze_panes = "A2"
            worksheet.row_dimensions[1].height = 25
        st.download_button(
            label="Download Filtered Report Excel",
            data=filtered_excel.getvalue(),
            file_name="filtered_issues_report.xlsx",
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
        )


                 # ==============================
        # Download Full CSV Report
        # ==============================

        csv_report = report.to_csv(
            index=False
        ).encode("utf-8-sig")

 

        # ==============================
        # Comprehensive Excel Report
        # ==============================

    st.subheader("Comprehensive Excel Report")

    excel_buffer = io.BytesIO()

    summary_data = pd.DataFrame({
        "Metric": [
            "Total Records",
            "Normal Records",
            "Needs Review",
            "Review Rate",
            "Data Quality Score",
            "Records with Rule Issues",
            "Detected Issues",
            "ML Anomalies"
        ],
        "Value": [
            total_records,
            normal_records,
            needs_review,
            f"{review_percentage:.1f}%",
            f"{quality_score:.1f}%",
            int(records_with_issues),
            len(issues),
            int((anomalies["status"] == "Anomaly").sum())
        ]
    })

    recommendation_messages = {
        "Missing Value": "Complete the missing required fields.",
        "Duplicate Record": "Review and remove confirmed duplicates.",
        "Logical Inconsistency": "Verify age and experience values.",
        "Invalid Age": "Check that age values are greater than zero.",
        "Invalid Experience": "Check that experience is not negative."
    }

    recommendations_data = []

    if not issues.empty:
        for issue_type in issues["issue_type"].unique():
            count = (
                issues["issue_type"] == issue_type
            ).sum()

            recommendations_data.append({
                "Issue Type": issue_type,
                "Affected Issues": int(count),
                "Recommendation": recommendation_messages.get(
                    issue_type,
                    "Review the affected records."
                )
            })

    recommendations_df = pd.DataFrame(
        recommendations_data,
        columns=[
            "Issue Type",
            "Affected Issues",
            "Recommendation"
        ]
    )

    with pd.ExcelWriter(
        excel_buffer,
        engine="openpyxl"
    ) as writer:

        summary_data.to_excel(
            writer,
            index=False,
            sheet_name="Summary"
        )

        report.to_excel(
            writer,
            index=False,
            sheet_name="Quality Report"
        )

        issues.to_excel(
            writer,
            index=False,
            sheet_name="Detected Issues"
        )

        anomalies.to_excel(
            writer,
            index=False,
            sheet_name="Anomaly Detection"
        )

        recommendations_df.to_excel(
            writer,
            index=False,
            sheet_name="Recommendations"
        )
    
            # ==============================
        # Excel Formatting
        # ==============================

        from openpyxl.styles import (
            Font,
            PatternFill,
            Alignment,
            Border,
            Side
        )

        for worksheet in writer.sheets.values():

            # Header Formatting
            for cell in worksheet[1]:
                cell.fill = PatternFill(
                    fill_type="solid",
                    fgColor="1F3A5F"
                )
                cell.font = Font(
                    name="Arial",
                    bold=True,
                    color="FFFFFF",
                    size=11
                )
                cell.alignment = Alignment(
                    horizontal="center",
                    vertical="center"
                )

            # Body Formatting
            for row in worksheet.iter_rows(min_row=2):
                for cell in row:
                    cell.font = Font(
                        name="Arial",
                        size=10,
                        color="1F3A5F"
                    )
                    cell.alignment = Alignment(
                        horizontal="center",
                        vertical="center"
                    )

            # Column Width
            for column_cells in worksheet.columns:
                max_length = max(
                    len(str(cell.value or ""))
                    for cell in column_cells
                )
                worksheet.column_dimensions[
                    column_cells[0].column_letter
                ].width = min(max_length + 4, 45)

            # Freeze Header
            worksheet.freeze_panes = "A2"

            # Header Height
            worksheet.row_dimensions[1].height = 25
    st.download_button(
        label="Download Comprehensive Excel Report",
        data=excel_buffer.getvalue(),
        file_name="semantic_guardian_comprehensive_report.xlsx",
        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    )
