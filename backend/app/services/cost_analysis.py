
import pandas as pd


def calculate_total_cost(df: pd.DataFrame):
    """Calculate total expenditure across all billing records."""

    return round(float(df["cost"].sum()), 2)


def calculate_monthly_costs(df: pd.DataFrame):
    """Calculate total expenditure for each billing month."""

    result = (
        df.groupby("billing_period")["cost"]
        .sum()
        .sort_index()
    )

    return [
        {
            "billing_period": str(period),
            "total_cost": round(float(cost), 2)
        }
        for period, cost in result.items()
    ]


def calculate_daily_costs(df: pd.DataFrame):
    """Calculate total expenditure for each usage date."""

    result = (
        df.groupby("usage_date")["cost"]
        .sum()
        .sort_index()
    )

    return [
        {
            "usage_date": str(date),
            "total_cost": round(float(cost), 2)
        }
        for date, cost in result.items()
    ]


def calculate_service_costs(df: pd.DataFrame):
    """Calculate expenditure for each cloud service."""

    result = (
        df.groupby("service")["cost"]
        .sum()
        .sort_values(ascending=False)
    )

    return [
        {
            "service": str(service),
            "total_cost": round(float(cost), 2)
        }
        for service, cost in result.items()
    ]


def calculate_region_costs(df: pd.DataFrame):
    """Calculate expenditure for each AWS region."""

    result = (
        df.groupby("region")["cost"]
        .sum()
        .sort_values(ascending=False)
    )

    return [
        {
            "region": str(region),
            "total_cost": round(float(cost), 2)
        }
        for region, cost in result.items()
    ]


def calculate_usage_type_costs(df: pd.DataFrame):
    """Calculate expenditure for each usage type."""

    result = (
        df.groupby("usage_type")["cost"]
        .sum()
        .sort_values(ascending=False)
    )

    return [
        {
            "usage_type": str(usage_type),
            "total_cost": round(float(cost), 2)
        }
        for usage_type, cost in result.items()
    ]


def calculate_month_over_month(df: pd.DataFrame):
    """Calculate changes between consecutive calendar months."""

    monthly = (
        df.groupby("billing_period")["cost"]
        .sum()
    )

    monthly.index = pd.PeriodIndex(monthly.index, freq="M")
    monthly = monthly.sort_index()

    results = []

    for i in range(1, len(monthly)):
        current_period = monthly.index[i]
        previous_period = current_period - 1

        current_cost = float(monthly.loc[current_period])

        if previous_period not in monthly.index:
            results.append({
                "current_period": str(current_period),
                "previous_period": str(previous_period),
                "current_cost": round(current_cost, 2),
                "previous_cost": None,
                "change_amount": None,
                "change_percentage": None,
                "status": "previous_period_missing"
            })
            continue

        previous_cost = float(monthly.loc[previous_period])
        change = current_cost - previous_cost

        if previous_cost == 0:
            percentage = None
            status = (
                "new_spending"
                if current_cost > 0
                else "no_spending_change"
            )
        else:
            percentage = round(
                (change / previous_cost) * 100, 2
            )
            status = "calculated"

        results.append({
            "current_period": str(current_period),
            "previous_period": str(previous_period),
            "current_cost": round(current_cost, 2),
            "previous_cost": round(previous_cost, 2),
            "change_amount": round(change, 2),
            "change_percentage": percentage,
            "status": status
        })

    return results


def calculate_service_contributions(df: pd.DataFrame):
    """Identify which services contributed to the latest monthly increase."""

    monthly_service = (
        df.groupby(["billing_period", "service"])["cost"]
        .sum()
        .unstack(fill_value=0)
    )

    monthly_service.index = pd.PeriodIndex(
        monthly_service.index,
        freq="M"
    )

    monthly_service = monthly_service.sort_index()

    if len(monthly_service) < 2:
        return {
            "status": "insufficient_periods",
            "contributions": []
        }

    current_period = monthly_service.index[-1]
    previous_period = current_period - 1

    if previous_period not in monthly_service.index:
        return {
            "status": "previous_period_missing",
            "contributions": []
        }

    current = monthly_service.loc[current_period]
    previous = monthly_service.loc[previous_period]

    changes = current.subtract(previous, fill_value=0)
    overall_change = float(changes.sum())

    results = []

    for service, change in changes.items():
        contribution = (
            float(change) / overall_change * 100
            if overall_change != 0
            else None
        )

        results.append({
            "service": str(service),
            "change_amount": round(float(change), 2),
            "contribution_percentage": (
                round(contribution, 2)
                if contribution is not None
                else None
            )
        })

    results.sort(
        key=lambda item: item["change_amount"],
        reverse=True
    )

    return {
        "status": "calculated",
        "current_period": str(current_period),
        "previous_period": str(previous_period),
        "overall_change": round(overall_change, 2),
        "contributions": results
    }


def calculate_top_cost_contributors(df: pd.DataFrame, limit: int = 5):
    """Return the services responsible for the highest expenditure."""

    result = calculate_service_costs(df)

    return result[:limit]


def generate_cost_analysis(df: pd.DataFrame):
    """Generate all deterministic cost analysis results."""

    return {
        "currency": str(df["currency"].iloc[0]),
        "total_expenditure": calculate_total_cost(df),
        "monthly_expenditure": calculate_monthly_costs(df),
        "daily_expenditure": calculate_daily_costs(df),
        "service_expenditure": calculate_service_costs(df),
        "region_expenditure": calculate_region_costs(df),
        "usage_type_expenditure": calculate_usage_type_costs(df),
        "month_over_month": calculate_month_over_month(df),
        "service_contributions": calculate_service_contributions(df),
        "top_cost_contributors": calculate_top_cost_contributors(df)
    }

def get_cost_summary(df: pd.DataFrame):
    return {
        "total_cost": calculate_total_cost(df),
        "currency": str(df["currency"].iloc[0]),
        "total_records": int(len(df)),
        "total_services": int(df["service"].nunique())
    }


def get_service_breakdown(df: pd.DataFrame):
    return calculate_service_costs(df)


def get_monthly_trends(df: pd.DataFrame):
    return calculate_monthly_costs(df)

