
from src.data_loader import load_data
from src.validation import validate_data
from src.anomaly_detection import detect_anomalies


def run_pipeline(uploaded_df=None):

    if uploaded_df is not None:
        df = uploaded_df.copy()
    else:
        df = load_data()

    df = df.reset_index(drop=True)

    issues = validate_data(df)

    anomalies = detect_anomalies(df)

    report = df[["record_id"]].copy()

    report.insert(
        0,
        "row_number",
        range(1, len(report) + 1)
    )

    # Count issues by row index
    report["rule_issues"] = 0

    if not issues.empty:

        issue_counts = issues.groupby("row_index").size()

        report["rule_issues"] = (
            report.index
            .map(issue_counts)
            .fillna(0)
            .astype(int)
        )

    report["ml_status"] = anomalies["status"].values

    report["final_status"] = "Normal"

    report.loc[
        (report["rule_issues"] > 0) |
        (report["ml_status"] == "Anomaly"),
        "final_status"
    ] = "Needs Review"

    # Calculate Data Quality Score
    total_records = len(df)

    records_with_issues = (
        report["rule_issues"] > 0
    ).sum()

    if total_records > 0:
        quality_score = (
            (total_records - records_with_issues)
            / total_records
        ) * 100
    else:
        quality_score = 100

    report["quality_score"] = round(quality_score, 2)
    
    return df, issues, anomalies, report
