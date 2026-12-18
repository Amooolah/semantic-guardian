
import pandas as pd
def validate_data(df):

    issues = []

    # 1. Missing Values
    for row_index, row in df.iterrows():

        for column in df.columns:

            if pd.isna(row[column]):

                issues.append({
                    "row_index": row_index,
                    "record_id": row["record_id"],
                    "issue_type": "Missing Value",
                    "severity": "Medium",
                    "column": column,
                    "description": f"{column} is missing"
                })

    # 2. Duplicate Records
    duplicate_rows = df[df.duplicated(keep="first")]

    for row_index, row in duplicate_rows.iterrows():

        issues.append({
            "row_index": row_index,
            "record_id": row["record_id"],
            "issue_type": "Duplicate Record",
            "severity": "Medium",
            "column": "All Columns",
            "description": "Duplicate record detected"
        })

    # 3. Age Validation
    for row_index, row in df.iterrows():

        age = row["age"]

        if pd.notna(age) and age <= 0:

            issues.append({
                "row_index": row_index,
                "record_id": row["record_id"],
                "issue_type": "Invalid Age",
                "severity": "High",
                "column": "age",
                "description": "Age must be greater than zero"
            })

    # 4. Experience Validation
    for row_index, row in df.iterrows():

        age = row["age"]
        experience = row["years_experience"]

        if pd.notna(experience):

            if experience < 0:

                issues.append({
                    "row_index": row_index,
                    "record_id": row["record_id"],
                    "issue_type": "Invalid Experience",
                    "severity": "High",
                    "column": "years_experience",
                    "description": "Years of experience cannot be negative"
                })

            elif pd.notna(age) and experience > age - 15:

                issues.append({
                    "row_index": row_index,
                    "record_id": row["record_id"],
                    "issue_type": "Logical Inconsistency",
                    "severity": "High",
                    "column": "years_experience",
                    "description": "Experience may be inconsistent with age"
                })

    return pd.DataFrame(issues)
