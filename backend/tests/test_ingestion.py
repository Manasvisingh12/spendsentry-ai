
import io
import sys
from pathlib import Path

from fastapi.testclient import TestClient


# Add backend to Python import path.
BACKEND_DIR = Path(__file__).resolve().parents[1]

sys.path.insert(0, str(BACKEND_DIR))


from app.main import app


client = TestClient(app)


VALID_CSV = """billing_period,usage_date,service,region,usage_type,usage_quantity,usage_unit,cost,currency
2026-10,2026-10-05,Amazon EC2,ap-south-1,BoxUsage,120,Hours,8500,INR
2026-10,2026-10-05,Amazon S3,ap-south-1,TimedStorage,100,GB-Month,1500,INR
"""


def test_health_endpoint():

    response = client.get("/health")

    assert response.status_code == 200

    assert response.json()["status"] == "healthy"


def test_valid_csv_upload():

    response = client.post(
        "/api/v1/uploads",
        files={
            "file": (
                "test_billing.csv",
                VALID_CSV,
                "text/csv"
            )
        }
    )

    assert response.status_code == 200

    result = response.json()

    assert result["records_processed"] == 2

    assert result["currency"] == "INR"

    assert result["status"] == "validated"


def test_missing_column():

    invalid_csv = """billing_period,usage_date,service,region,usage_type,usage_quantity,usage_unit,currency
2026-10,2026-10-05,Amazon EC2,ap-south-1,BoxUsage,120,Hours,INR
"""

    response = client.post(
        "/api/v1/uploads",
        files={
            "file": (
                "invalid.csv",
                invalid_csv,
                "text/csv"
            )
        }
    )

    assert response.status_code == 400

    assert "cost" in response.json()["detail"]


def test_negative_cost():

    invalid_csv = """billing_period,usage_date,service,region,usage_type,usage_quantity,usage_unit,cost,currency
2026-10,2026-10-05,Amazon EC2,ap-south-1,BoxUsage,120,Hours,-500,INR
"""

    response = client.post(
        "/api/v1/uploads",
        files={
            "file": (
                "negative.csv",
                invalid_csv,
                "text/csv"
            )
        }
    )

    assert response.status_code == 400

    assert "Negative costs" in response.json()["detail"]


def test_cost_summary():

    upload_response = client.post(
        "/api/v1/uploads",
        files={
            "file": (
                "billing.csv",
                VALID_CSV,
                "text/csv"
            )
        }
    )

    upload_id = upload_response.json()["upload_id"]

    response = client.get(
        "/api/v1/costs/summary",
        params={"upload_id": upload_id}
    )

    assert response.status_code == 200

    summary = response.json()["summary"]

    assert summary["total_cost"] == 10000.0

    assert summary["currency"] == "INR"

    assert summary["total_records"] == 2


def test_unknown_upload_id():

    response = client.get(
        "/api/v1/costs/summary",
        params={
            "upload_id": "00000000-0000-0000-0000-000000000000"
        }
    )

    assert response.status_code == 404
