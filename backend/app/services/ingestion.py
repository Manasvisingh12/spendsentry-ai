
import io
import pandas as pd

from fastapi import UploadFile

from app.config import MAX_UPLOAD_SIZE


# Required billing columns
REQUIRED_COLUMNS = {
    "billing_period",
    "usage_date",
    "service",
    "region",
    "usage_type",
    "usage_quantity",
    "usage_unit",
    "cost",
    "currency",
}


class BillingValidationError(Exception):
    """Raised when uploaded billing data is invalid."""
    pass


async def process_billing_csv(file: UploadFile):

    # -----------------------------------------
    # 1. Validate file extension
    # -----------------------------------------

    if not file.filename:
        raise BillingValidationError("Filename is missing.")

    if not file.filename.lower().endswith(".csv"):
        raise BillingValidationError(
            "Only CSV files are supported."
        )

    # -----------------------------------------
    # 2. Read uploaded file
    # -----------------------------------------

    contents = await file.read()

    if not contents:
        raise BillingValidationError(
            "Uploaded file is empty."
        )

    # -----------------------------------------
    # 3. Validate file size
    # -----------------------------------------

    if len(contents) > MAX_UPLOAD_SIZE:
        raise BillingValidationError(
            "File exceeds the maximum size of 10 MB."
        )

    # -----------------------------------------
    # 4. Read CSV using Pandas
    # -----------------------------------------

    try:
        df = pd.read_csv(
            io.BytesIO(contents),
            encoding="utf-8-sig"
        )

    except Exception as exc:
        raise BillingValidationError(
            f"Unable to read CSV file: {exc}"
        )

    # -----------------------------------------
    # 5. Validate columns
    # -----------------------------------------

    df.columns = df.columns.str.strip()

    missing_columns = REQUIRED_COLUMNS - set(df.columns)

    if missing_columns:
        raise BillingValidationError(
            f"Missing required columns: "
            f"{sorted(missing_columns)}"
        )

    # Keep only the supported billing columns.
    # Extra columns are ignored in this MVP.

    df = df[list(REQUIRED_COLUMNS)].copy()

    # Restore a predictable column order.

    column_order = [
        "billing_period",
        "usage_date",
        "service",
        "region",
        "usage_type",
        "usage_quantity",
        "usage_unit",
        "cost",
        "currency"
    ]

    df = df[column_order]

    # -----------------------------------------
    # 6. Validate empty values
    # -----------------------------------------

    text_columns = [
        "billing_period",
        "usage_date",
        "service",
        "region",
        "usage_type",
        "usage_unit",
        "currency"
    ]

    for column in text_columns:

        df[column] = df[column].astype("string").str.strip()

        if df[column].isna().any() or (
            df[column] == ""
        ).any():

            raise BillingValidationError(
                f"Column '{column}' contains missing values."
            )

    if df[["usage_quantity", "cost"]].isna().any().any():
        raise BillingValidationError(
            "Usage quantity and cost cannot be empty."
        )

    # -----------------------------------------
    # 7. Validate billing period
    # -----------------------------------------

    if not df["billing_period"].str.match(
        r"^\d{4}-(0[1-9]|1[0-2])$"
    ).all():

        raise BillingValidationError(
            "billing_period must use YYYY-MM format."
        )

    # -----------------------------------------
    # 8. Validate usage dates
    # -----------------------------------------

    try:

        parsed_dates = pd.to_datetime(
            df["usage_date"],
            format="%Y-%m-%d",
            errors="raise"
        )

    except Exception:

        raise BillingValidationError(
            "usage_date must use YYYY-MM-DD format."
        )

    df["usage_date"] = parsed_dates.dt.strftime(
        "%Y-%m-%d"
    )

    # Billing period must match usage date month.

    date_periods = parsed_dates.dt.strftime("%Y-%m")

    if not (df["billing_period"] == date_periods).all():

        raise BillingValidationError(
            "billing_period must match the month of usage_date."
        )

    # -----------------------------------------
    # 9. Convert numeric columns
    # -----------------------------------------

    try:

        df["usage_quantity"] = pd.to_numeric(
            df["usage_quantity"],
            errors="raise"
        )

        df["cost"] = pd.to_numeric(
            df["cost"],
            errors="raise"
        )

    except Exception:

        raise BillingValidationError(
            "Usage quantity and cost must be numeric."
        )

    # -----------------------------------------
    # 10. Validate numeric values
    # -----------------------------------------

    if not df["usage_quantity"].map(
        lambda value: pd.notna(value) and abs(value) != float("inf")
    ).all():

        raise BillingValidationError(
            "Usage quantity contains invalid numeric values."
        )

    if not df["cost"].map(
        lambda value: pd.notna(value) and abs(value) != float("inf")
    ).all():

        raise BillingValidationError(
            "Cost contains invalid numeric values."
        )

    if (df["usage_quantity"] < 0).any():

        raise BillingValidationError(
            "Usage quantity cannot be negative."
        )

    if (df["cost"] < 0).any():

        raise BillingValidationError(
            "Negative costs are not supported in this MVP. "
            "Credits and refunds require explicit adjustment handling."
        )

    # -----------------------------------------
    # 11. Validate currency
    # -----------------------------------------

    if not df["currency"].str.match(
        r"^[A-Z]{3}$"
    ).all():

        raise BillingValidationError(
            "Currency must be a three-letter uppercase code."
        )

    if df["currency"].nunique() != 1:

        raise BillingValidationError(
            "All records must use the same currency."
        )

    # -----------------------------------------
    # 12. Validate duplicate records
    # -----------------------------------------

    if df.duplicated().any():

        raise BillingValidationError(
            "Duplicate billing records detected."
        )

    # -----------------------------------------
    # 13. Final validation result
    # -----------------------------------------

    return df
