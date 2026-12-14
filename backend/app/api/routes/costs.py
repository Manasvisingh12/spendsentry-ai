
import pandas as pd

from uuid import UUID

from fastapi import APIRouter, HTTPException, Query

from app.config import PROCESSED_DATA_DIR

from app.services.cost_analysis import (
    get_cost_summary,
    get_service_breakdown,
    get_monthly_trends,
    generate_cost_analysis
)

from app.services.anomaly_detection import (
    generate_anomaly_report
)


router = APIRouter(
    prefix="/api/v1/costs",
    tags=["Cost Analysis"]
)


def load_billing_data(upload_id: str):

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


@router.get("/summary")
def cost_summary(upload_id: str = Query(...)):

    df = load_billing_data(upload_id)

    return {
        "upload_id": upload_id,
        "summary": get_cost_summary(df)
    }


@router.get("/services")
def service_costs(upload_id: str = Query(...)):

    df = load_billing_data(upload_id)

    return {
        "upload_id": upload_id,
        "services": get_service_breakdown(df)
    }


@router.get("/trends")
def monthly_cost_trends(upload_id: str = Query(...)):

    df = load_billing_data(upload_id)

    return {
        "upload_id": upload_id,
        "trends": get_monthly_trends(df)
    }


@router.get("/analysis")
def complete_cost_analysis(upload_id: str = Query(...)):

    df = load_billing_data(upload_id)

    return {
        "upload_id": upload_id,
        "analysis": generate_cost_analysis(df)
    }


@router.get("/anomalies")
def cost_anomalies(upload_id: str = Query(...)):

    df = load_billing_data(upload_id)

    return {
        "upload_id": upload_id,
        "anomaly_report": generate_anomaly_report(df)
    }
