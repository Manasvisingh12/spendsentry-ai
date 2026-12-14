
# SpendSentry AI - Data Dictionary

## 1. Billing Data

The billing dataset contains cloud expenditure records.

| Field | Type | Required | Description |
|---|---|---|---|
| billing_period | String | Yes | Billing month in YYYY-MM |
| usage_date | Date | Yes | Date associated with usage |
| service | String | Yes | Cloud service name |
| region | String | Yes | Cloud region |
| usage_type | String | Yes | Resource usage category |
| usage_quantity | Decimal | Yes | Quantity consumed |
| usage_unit | String | Yes | Unit of consumption |
| cost | Decimal | Yes | Billing line item cost |
| currency | String | Yes | Currency code |

## 2. Resource Inventory

The resource inventory contains infrastructure-level information.

| Field | Type | Description |
|---|---|---|
| resource_id | String | Unique resource identifier |
| service | String | Associated cloud service |
| resource_type | String | Resource category |
| region | String | Deployment region |
| status | String | Current resource status |
| monthly_cost_estimate | Decimal | Estimated monthly resource cost |
| avg_cpu_utilization_pct | Decimal | Average CPU utilisation |
| avg_memory_utilization_pct | Decimal | Average memory utilisation |
| storage_allocated_gb | Decimal | Provisioned storage |
| storage_used_gb | Decimal | Actual storage consumed |
| last_activity_date | Date | Last recorded activity |
| recommendation_hint | String | Potential optimisation observation |

## 3. Data Sources

The initial datasets are synthetically generated.

They do not represent actual AWS account billing records.

Future versions may support AWS Cost and Usage Reports (CUR).

## 4. Important Assumptions

- All sample billing amounts are in INR.
- Sample billing records represent monthly aggregated usage.
- Usage quantities are illustrative.
- Resource inventory is separate from billing data.
- Resource-level savings estimates must be validated against actual billing.
- Missing utilisation data must not be treated as zero.
