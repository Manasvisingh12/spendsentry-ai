
# SpendSentry AI - API Documentation

## Base URL

http://localhost:8000

## 1. Health Check

GET /health

Checks backend availability.

## 2. Billing Upload

POST /api/v1/uploads

Content-Type: multipart/form-data

Parameter:
- file: Billing CSV file

Validates and stores billing data.

Response:
- upload_id
- filename
- records_processed
- currency
- status

## 3. Cost Summary

GET /api/v1/costs/summary?upload_id={upload_id}

Returns:
- Total expenditure
- Currency
- Number of records
- Number of services

## 4. Service Breakdown

GET /api/v1/costs/services?upload_id={upload_id}

Returns expenditure grouped by service.

## 5. Monthly Trends

GET /api/v1/costs/trends?upload_id={upload_id}

Returns expenditure grouped by billing period.

## Error Responses

400 - Invalid billing data

404 - Upload not found

415 - Unsupported file type

500 - Internal server error

## Storage

Original uploads:
data/raw/

Validated billing files:
data/processed/

## Current Limitations

- Local CSV storage.
- No PostgreSQL integration.
- No authentication.
- No user-specific access controls.
- No support for negative billing adjustments.
- No native AWS CUR adapter.
- No anomaly detection yet.
