
import pandas as pd

from uuid import UUID

from fastapi import APIRouter, HTTPException, Query

from app.config import PROCESSED_DATA_DIR

from app.services.cost_analysis import (
    get_cost_summary,
    get_service_breakdown,
    get_monthly_trends
)


router = APIRouter(
    prefix="/api/v1/costs",
    tags=["Cost Analysis"]
)


def load_billing_data(upload_id: str):

    # Validate upload ID format.
    try:
        safe_id = str(UUID(upload_id))

    except ValueError:

        raise HTTPException(
            status_code=400,
            detail="Invalid upload ID."
        )

    filepath = PROCESSED_DATA_DIR / f"{safe_id}.csv"

    if not filepath.is_file():

        raise HTTPException(
            status_code=404,
            detail="Billing upload not found."
        )

    try:
        return pd.read_csv(filepath)

    except Exception:

        raise HTTPException(
            status_code=500,
            detail="Unable to read processed billing data."
        )


# -----------------------------------------
# 1. TOTAL COST SUMMARY
# -----------------------------------------

@router.get("/summary")
def cost_summary(
    upload_id: str = Query(...)
):

    df = load_billing_data(upload_id)

    return {
        "upload_id": upload_id,
        "summary": get_cost_summary(df)
    }


# -----------------------------------------
# 2. SERVICE-WISE COST BREAKDOWN
# -----------------------------------------

@router.get("/services")
def service_costs(
    upload_id: str = Query(...)
):

    df = load_billing_data(upload_id)

    return {
        "upload_id": upload_id,
        "services": get_service_breakdown(df)
    }


# -----------------------------------------
# 3. MONTHLY COST TRENDS
# -----------------------------------------

@router.get("/trends")
def monthly_cost_trends(
    upload_id: str = Query(...)
):

    df = load_billing_data(upload_id)

    return {
        "upload_id": upload_id,
        "trends": get_monthly_trends(df)
    }
