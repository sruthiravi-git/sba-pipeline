import pandas as pd
import pytest

df = pd.read_csv("SBA_loans_project_1.csv")

def test_row_count():
    assert len(df) > 800000, "Row count too low"

def test_required_columns():
    required = ["MIS_Status", "DisbursementGross", "GrAppv", "SBA_Appv", "NoEmp"]
    for col in required:
        assert col in df.columns, f"Missing column: {col}"

def test_no_nulls_in_target():
    assert df["MIS_Status"].isnull().sum() == 0, "Nulls found in target column"

def test_loan_amounts_positive():
    assert (df["DisbursementGross"] >= 0).all(), "Negative loan amounts found"

def test_approval_ratio():
    ratio = df["SBA_Appv"] / df["GrAppv"]
    assert (ratio <= 1.0).all(), "SBA approval exceeds gross approval"