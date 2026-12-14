
import pandas as pd

from sklearn.metrics import (
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix
)

from app.services.anomaly_detection import (
    detect_zscore_anomalies
)


def evaluate_zscore_detector():

    # Known historical observations.
    values = pd.Series([
        100,
        105,
        98,
        102,
        103,
        101,
        99,
        104,
        1000,
        101,
        97,
        1100
    ])

    # Ground truth:
    # 0 = normal
    # 1 = anomaly

    actual_labels = [
        0, 0, 0, 0, 0, 0,
        0, 0, 1, 0, 0, 1
    ]

    predicted, z_scores = detect_zscore_anomalies(
        values,
        threshold=2.5
    )

    predicted_labels = predicted.astype(int).tolist()

    precision = precision_score(
        actual_labels,
        predicted_labels,
        zero_division=0
    )

    recall = recall_score(
        actual_labels,
        predicted_labels,
        zero_division=0
    )

    f1 = f1_score(
        actual_labels,
        predicted_labels,
        zero_division=0
    )

    matrix = confusion_matrix(
        actual_labels,
        predicted_labels,
        labels=[0, 1]
    )

    tn, fp, fn, tp = matrix.ravel()

    false_positive_rate = (
        fp / (fp + tn)
        if (fp + tn) > 0
        else 0
    )

    return {
        "precision": round(precision, 4),
        "recall": round(recall, 4),
        "f1_score": round(f1, 4),
        "false_positive_rate": round(
            false_positive_rate, 4
        ),
        "true_positives": int(tp),
        "false_positives": int(fp),
        "false_negatives": int(fn),
        "true_negatives": int(tn)
    }


def test_evaluation_metrics():

    results = evaluate_zscore_detector()

    print("\nAnomaly Evaluation Results")
    print(results)

    assert 0 <= results["precision"] <= 1
    assert 0 <= results["recall"] <= 1
    assert 0 <= results["f1_score"] <= 1


if __name__ == "__main__":
    print(evaluate_zscore_detector())
