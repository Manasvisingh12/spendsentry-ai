
import pandas as pd


def get_cost_summary(df: pd.DataFrame):

    total_cost = round(float(df["cost"].sum()), 2)

    total_records = int(len(df))

    total_services = int(df["service"].nunique())

    currency = str(df["currency"].iloc[0])

    return {
        "total_cost": total_cost,
        "currency": currency,
        "total_records": total_records,
        "total_services": total_services
    }


def get_service_breakdown(df: pd.DataFrame):

    result = (
        df.groupby("service", as_index=False)["cost"]
        .sum()
        .sort_values("cost", ascending=False)
    )

    return [
        {
            "service": str(row["service"]),
            "cost": round(float(row["cost"]), 2)
        }
        for _, row in result.iterrows()
    ]


def get_monthly_trends(df: pd.DataFrame):

    result = (
        df.groupby("billing_period", as_index=False)["cost"]
        .sum()
        .sort_values("billing_period")
    )

    return [
        {
            "billing_period": str(row["billing_period"]),
            "total_cost": round(float(row["cost"]), 2)
        }
        for _, row in result.iterrows()
    ]
