
import csv
from pathlib import Path

OUTPUT_DIR = Path(__file__).resolve().parent.parent / "data" / "sample"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

MONTHS = [
    "2026-05",
    "2026-06",
    "2026-07",
    "2026-08",
    "2026-09",
    "2026-10",
]

# Each service has a usage quantity and unit.
# Costs are synthetic INR amounts.

BASELINE = {
    "Amazon EC2": {
        "costs": [7400, 7600, 7500, 7700, 7800, 8000],
        "quantity": 120,
        "unit": "Hours",
        "usage_type": "BoxUsage"
    },
    "Amazon S3": {
        "costs": [1300, 1350, 1400, 1400, 1450, 1500],
        "quantity": 100,
        "unit": "GB-Month",
        "usage_type": "TimedStorage"
    },
    "Amazon RDS": {
        "costs": [3700, 3800, 3900, 3900, 3950, 4000],
        "quantity": 100,
        "unit": "Hours",
        "usage_type": "InstanceUsage"
    },
    "Data Transfer": {
        "costs": [900, 950, 900, 1000, 950, 1000],
        "quantity": 50,
        "unit": "GB",
        "usage_type": "DataTransfer-Out"
    },
    "AWS Lambda": {
        "costs": [500, 500, 300, 500, 550, 500],
        "quantity": 100000,
        "unit": "Requests",
        "usage_type": "Request"
    }
}

ANOMALY_OCTOBER = {
    "Amazon EC2": 12000,
    "Amazon S3": 1700,
    "Amazon RDS": 4200,
    "Data Transfer": 5000,
    "AWS Lambda": 600
}

FIELDNAMES = [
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


def generate_billing_file(filename, anomaly=False):

    filepath = OUTPUT_DIR / filename

    with filepath.open("w", newline="", encoding="utf-8") as file:

        writer = csv.DictWriter(
            file,
            fieldnames=FIELDNAMES
        )

        writer.writeheader()

        for service, details in BASELINE.items():

            for index, month in enumerate(MONTHS):

                cost = details["costs"][index]

                # Introduce unexpected spending in October.
                if anomaly and index == 5:
                    cost = ANOMALY_OCTOBER[service]

                row = {
                    "billing_period": month,
                    "usage_date": f"{month}-05",
                    "service": service,
                    "region": "ap-south-1",
                    "usage_type": details["usage_type"],
                    "usage_quantity": details["quantity"],
                    "usage_unit": details["unit"],
                    "cost": cost,
                    "currency": "INR"
                }

                writer.writerow(row)

    print(f"Generated: {filepath}")


def generate_resource_inventory():

    filepath = OUTPUT_DIR / "resource_inventory.csv"

    resources = [
        {
            "resource_id": "i-001",
            "service": "Amazon EC2",
            "resource_type": "EC2 Instance",
            "region": "ap-south-1",
            "status": "running",
            "monthly_cost_estimate": 3000,
            "avg_cpu_utilization_pct": 5,
            "avg_memory_utilization_pct": 12,
            "storage_allocated_gb": 50,
            "storage_used_gb": 20,
            "last_activity_date": "2026-10-01",
            "recommendation_hint": "Review low CPU utilisation"
        },
        {
            "resource_id": "vol-001",
            "service": "Amazon EBS",
            "resource_type": "EBS Volume",
            "region": "ap-south-1",
            "status": "available",
            "monthly_cost_estimate": 450,
            "avg_cpu_utilization_pct": "",
            "avg_memory_utilization_pct": "",
            "storage_allocated_gb": 100,
            "storage_used_gb": "",
            "last_activity_date": "2026-09-15",
            "recommendation_hint": "Check unattached volume"
        },
        {
            "resource_id": "db-001",
            "service": "Amazon RDS",
            "resource_type": "RDS Instance",
            "region": "ap-south-1",
            "status": "available",
            "monthly_cost_estimate": 2500,
            "avg_cpu_utilization_pct": 3,
            "avg_memory_utilization_pct": 10,
            "storage_allocated_gb": 500,
            "storage_used_gb": 80,
            "last_activity_date": "2026-09-20",
            "recommendation_hint": "Review database activity"
        },
        {
            "resource_id": "vol-002",
            "service": "Amazon EBS",
            "resource_type": "EBS Volume",
            "region": "ap-south-1",
            "status": "in-use",
            "monthly_cost_estimate": 800,
            "avg_cpu_utilization_pct": "",
            "avg_memory_utilization_pct": "",
            "storage_allocated_gb": 1000,
            "storage_used_gb": 100,
            "last_activity_date": "2026-10-04",
            "recommendation_hint": "Review oversized storage"
        }
    ]

    with filepath.open("w", newline="", encoding="utf-8") as file:

        writer = csv.DictWriter(
            file,
            fieldnames=resources[0].keys()
        )

        writer.writeheader()
        writer.writerows(resources)

    print(f"Generated: {filepath}")


if __name__ == "__main__":

    generate_billing_file("normal_billing.csv")

    generate_billing_file(
        "anomaly_billing.csv",
        anomaly=True
    )

    generate_resource_inventory()

    print("\nAll sample datasets generated successfully.")
