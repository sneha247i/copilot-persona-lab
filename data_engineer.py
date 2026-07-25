import argparse
from pathlib import Path

import pandas as pd


def validate_users_dataframe(df: pd.DataFrame) -> pd.DataFrame:
    """Validate a batch of users using legacy-style rules with vectorized operations."""
    if df is None:
        raise ValueError("A pandas DataFrame is required")

    validated_df = df.copy()

    if "email" in validated_df.columns:
        email_series = validated_df["email"].astype("string")
        email_valid = email_series.notna() & email_series.str.contains("@", na=False)
    else:
        email_valid = pd.Series(False, index=validated_df.index, dtype=bool)

    if "age" in validated_df.columns:
        numeric_age = pd.to_numeric(validated_df["age"], errors="coerce")
        age_valid = numeric_age.notna() & (numeric_age % 1 == 0) & (numeric_age >= 18)
    else:
        age_valid = pd.Series(False, index=validated_df.index, dtype=bool)

    if "username" in validated_df.columns:
        username_series = validated_df["username"].astype("string")
        username_valid = username_series.notna() & username_series.str.isalnum()
    else:
        username_valid = pd.Series(True, index=validated_df.index, dtype=bool)

    validated_df["is_valid"] = email_valid & age_valid & username_valid
    return validated_df


def validate_users_from_csv(input_csv: str, output_csv: str | None = None) -> pd.DataFrame:
    """Read users from a CSV file, validate them, and write the result back to disk."""
    input_path = Path(input_csv)
    if not input_path.exists():
        raise FileNotFoundError(f"Input CSV not found: {input_csv}")

    users_df = pd.read_csv(input_path)
    validated_df = validate_users_dataframe(users_df)

    if output_csv is None:
        output_path = input_path.with_name(f"{input_path.stem}_validated{input_path.suffix}")
    else:
        output_path = Path(output_csv)

    validated_df.to_csv(output_path, index=False)
    return validated_df


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Validate users from a CSV file")
    parser.add_argument("input_csv", help="Path to the input CSV file")
    parser.add_argument("output_csv", nargs="?", help="Optional path for the validated CSV output")
    args = parser.parse_args()

    validate_users_from_csv(args.input_csv, args.output_csv)
