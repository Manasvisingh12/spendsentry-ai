
# SpendSentry AI - Supported Billing CSV Format

## Purpose

SpendSentry uses a standardised CSV format to represent cloud
billing records independently of the original cloud provider export.

## Required columns

| Column | Data Type | Description | Example |
|---|---|---|---|
| billing_period | YYYY-MM | Month associated with the bill | 2026-10 |
| usage_date | YYYY-MM-DD | Date of usage | 2026-10-05 |
| service | String | Cloud service name | Amazon EC2 |
| region | String | Cloud region | ap-south-1 |
| usage_type | String | Type of resource consumption | BoxUsage |
| usage_quantity | Decimal | Quantity consumed | 120 |
| usage_unit | String | Unit of consumption | Hours |
| cost | Decimal | Cost of the billing line item | 8500.00 |
| currency | String | Currency code | INR |

## Rules

1. Every row represents a billing line item or an aggregated usage record.
2. billing_period must use YYYY-MM format.
3. usage_date must use YYYY-MM-DD format.
4. cost must be numeric.
5. usage_quantity must be non-negative.
6. currency must use a standard currency code such as INR or USD.
7. Missing required values must be rejected or reported.
8. Negative costs may be supported in a future version for credits,
   refunds and billing adjustments.
9. All rows in one uploaded file must use the same currency.
10. The billing period must correspond to the usage date.

## Cost interpretation

The MVP uses the cost column as its primary expenditure measure.

It does not automatically assume that cost represents blended,
unblended or amortized cost.

The source cost methodology must be documented separately.

## Example

2026-10,2026-10-05,Amazon EC2,ap-south-1,BoxUsage,120,Hours,8500.00,INR
