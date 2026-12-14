
import numpy as np
import pandas as pd


# ============================================================
# 1. Z-SCORE CALCULATION
# ============================================================

def calculate_zscores(
    values: pd.Series,
    threshold: float = 2.5
):
    """
    Detect unusually high or low observations using Z-scores.

    Returns:
        anomalies: Boolean Series indicating unusual observations.
        z_scores: Calculated Z-score for each observation.
    """

    mean = values.mean()
    std = values.std(ddof=1)

    if pd.isna(std) or std == 0:
        return (
            pd.Series(False, index=values.index),
            pd.Series(0.0, index=values.index)
        )

    z_scores = (values - mean) / std

    anomalies = z_scores.abs() > threshold

    return anomalies, z_scores


# ============================================================
# 2. EVALUATION-COMPATIBLE Z-SCORE FUNCTION
# ============================================================

def detect_zscore_anomalies(
    values: pd.Series,
    threshold: float = 2.5
):
    """
    Wrapper used by the anomaly evaluation tests.
    """

    return calculate_zscores(
        values,
        threshold=threshold
    )


# ============================================================
# 3. HISTORICAL ANOMALY DETECTION
# ============================================================

def detect_historical_anomalies(
    df: pd.DataFrame,
    percentage_threshold: float = 50.0,
    absolute_threshold: float = 1000.0
):
    """
    Compare the latest month's service spending
    with the immediately previous calendar month.
    """

    monthly = (
        df.groupby(["billing_period", "service"])["cost"]
        .sum()
        .unstack(fill_value=0)
    )

    monthly.index = pd.PeriodIndex(
        monthly.index,
        freq="M"
    )

    monthly = monthly.sort_index()

    if len(monthly) < 2:
        return []

    current_period = monthly.index[-1]
    previous_period = current_period - 1

    if previous_period not in monthly.index:
        return []

    current = monthly.loc[current_period]
    previous = monthly.loc[previous_period]

    anomalies = []

    for service in current.index:

        current_cost = float(current[service])
        previous_cost = float(previous[service])

        increase = current_cost - previous_cost

        if previous_cost == 0:

            if current_cost > 0:
                increase_percentage = None
                is_anomaly = (
                    current_cost >= absolute_threshold
                )
                percentage_description = (
                    "Previous spending was zero."
                )

            else:
                increase_percentage = 0.0
                is_anomaly = False
                percentage_description = (
                    "No spending in either period."
                )

        else:

            increase_percentage = (
                increase / previous_cost
            ) * 100

            is_anomaly = (
                increase_percentage >= percentage_threshold
                and increase >= absolute_threshold
            )

            percentage_description = (
                f"Spending changed by "
                f"{increase_percentage:.2f}%."
            )

        if not is_anomaly:
            continue

        severity = (
            "critical"
            if increase_percentage is not None
            and increase_percentage >= 200
            else "high"
        )

        anomalies.append({
            "service": str(service),
            "current_period": str(current_period),
            "previous_period": str(previous_period),
            "current_cost": round(current_cost, 2),
            "previous_cost": round(previous_cost, 2),
            "increase_amount": round(increase, 2),
            "increase_percentage": (
                round(increase_percentage, 2)
                if increase_percentage is not None
                else None
            ),
            "severity": severity,
            "detection_method": "historical_comparison",
            "evidence": [
                f"Spending increased by {increase:.2f}.",
                percentage_description,
                "The increase exceeded the configured thresholds."
            ]
        })

    return anomalies


# ============================================================
# 4. STATISTICAL ANOMALY DETECTION
# ============================================================

def detect_statistical_anomalies(
    df: pd.DataFrame,
    threshold: float = 2.5,
    minimum_history: int = 3
):
    """
    Compare the latest monthly service expenditure
    with its earlier monthly observations.

    The latest month is excluded from its own baseline.
    """

    monthly = (
        df.groupby(["billing_period", "service"])["cost"]
        .sum()
        .unstack(fill_value=0)
    )

    monthly.index = pd.PeriodIndex(
        monthly.index,
        freq="M"
    )

    monthly = monthly.sort_index()

    if len(monthly) < minimum_history + 1:
        return []

    current_period = monthly.index[-1]
    previous_period = current_period - 1

    if previous_period not in monthly.index:
        return []

    anomalies = []

    for service in monthly.columns:

        history = monthly[service].iloc[:-1]

        current_cost = float(
            monthly[service].iloc[-1]
        )

        if len(history) < minimum_history:
            continue

        mean = float(history.mean())
        std = float(history.std(ddof=1))

        if pd.isna(std) or std == 0:
            continue

        z_score = (current_cost - mean) / std

        if z_score <= threshold:
            continue

        anomalies.append({
            "service": str(service),
            "current_period": str(current_period),
            "current_cost": round(current_cost, 2),
            "historical_mean": round(mean, 2),
            "historical_std": round(std, 2),
            "z_score": round(float(z_score), 2),
            "severity": (
                "critical" if z_score >= 4 else "high"
            ),
            "detection_method": "z_score",
            "evidence": [
                f"Current expenditure is {current_cost:.2f}.",
                f"Historical average is {mean:.2f}.",
                f"Z-score is {z_score:.2f}.",
                f"Configured threshold is {threshold}."
            ]
        })

    return anomalies


# ============================================================
# 5. COMBINED ANOMALY REPORT
# ============================================================

def generate_anomaly_report(df: pd.DataFrame):
    """
    Combine historical and statistical anomaly detection.
    """

    historical = detect_historical_anomalies(df)

    statistical = detect_statistical_anomalies(df)

    combined = historical + statistical

    return {
        "total_anomalies": len(combined),
        "historical_anomalies": historical,
        "statistical_anomalies": statistical,
        "anomalies": combined
    }


# ============================================================
# 6. ISOLATION FOREST - MACHINE LEARNING
# ============================================================

def detect_isolation_forest_anomalies(
    df: pd.DataFrame,
    contamination: float = 0.05,
    minimum_observations: int = 30
):
    """
    Detect unusual service-day cost and usage combinations.

    Requires sufficient representative daily observations.

    Returns:
        Structured anomaly results or an insufficient-data status.
    """

    from sklearn.ensemble import IsolationForest

    daily = (
        df.groupby(
            ["usage_date", "service"],
            as_index=False
        )
        .agg(
            daily_cost=("cost", "sum"),
            usage_quantity=("usage_quantity", "sum")
        )
    )

    if len(daily) < minimum_observations:

        return {
            "status": "insufficient_data",
            "observations": len(daily),
            "minimum_required": minimum_observations,
            "anomalies": []
        }

    features = daily[
        ["daily_cost", "usage_quantity"]
    ].copy()

    features = features.replace(
        [np.inf, -np.inf],
        np.nan
    )

    if features.isnull().any().any():

        return {
            "status": "invalid_features",
            "observations": len(daily),
            "anomalies": []
        }

    if features.nunique().min() < 2:

        return {
            "status": "insufficient_feature_variation",
            "observations": len(daily),
            "anomalies": []
        }

    if not 0 < contamination <= 0.5:
        raise ValueError(
            "Contamination must be greater than 0 and at most 0.5."
        )

    model = IsolationForest(
        n_estimators=200,
        contamination=contamination,
        random_state=42
    )

    predictions = model.fit_predict(features)

    daily["prediction"] = predictions

    anomaly_rows = daily[
        daily["prediction"] == -1
    ]

    anomalies = []

    for _, row in anomaly_rows.iterrows():

        anomalies.append({
            "usage_date": str(row["usage_date"]),
            "service": str(row["service"]),
            "daily_cost": round(
                float(row["daily_cost"]), 2
            ),
            "usage_quantity": round(
                float(row["usage_quantity"]), 2
            ),
            "severity": "requires_investigation",
            "detection_method": "isolation_forest",
            "evidence": [
                "The observation was classified as an outlier.",
                "Daily expenditure and usage quantity were evaluated together."
            ]
        })

    return {
        "status": "completed",
        "observations": len(daily),
        "anomalies_detected": len(anomalies),
        "anomalies": anomalies
    }
