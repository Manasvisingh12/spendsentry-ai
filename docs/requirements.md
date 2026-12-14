
# SpendSentry AI - Product Requirements

## 1. Product Overview

SpendSentry AI is a cloud cost monitoring and optimisation
application that helps developers and small businesses
understand cloud expenditure and identify potential waste.

The initial version focuses on billing CSV analysis.

## 2. Target Users

- Individual cloud developers
- Small businesses
- Startups
- DevOps engineers
- Cloud infrastructure engineers

## 3. Functional Requirements

### FR-01: Billing File Upload
Users must be able to upload a billing CSV file.

### FR-02: File Validation
The application must validate:
- Required columns
- Data types
- Missing values
- Date formats
- Numeric cost values
- Currency consistency

### FR-03: Expenditure Calculation
The application must calculate total expenditure
for the uploaded billing data.

### FR-04: Service-wise Breakdown
Users should be able to understand expenditure
by cloud service.

### FR-05: Period Comparison
The application should compare expenditure
between two billing periods.

### FR-06: Anomaly Identification
The application should identify unusual changes
in cloud expenditure using historical billing data.

### FR-07: Cost Optimisation
The application should identify potential
cost optimisation opportunities.

### FR-08: Billing Questions
Users should eventually be able to ask
natural-language questions about their billing data.

### FR-09: Investigation History
Users should eventually be able to save,
view and revisit previous investigations.

## 4. Non-Functional Requirements

- Validate uploaded files before analysis.
- Handle invalid CSV files gracefully.
- Keep original uploaded data unchanged.
- Avoid exposing sensitive billing information.
- Provide understandable explanations.
- Maintain traceability for recommendations.
- Support multiple billing periods.
- Clearly identify missing or incomplete data.

## 5. MVP Scope

Included:
- Standard billing CSV uploads
- Data validation
- Cost calculations
- Service-level expenditure
- Monthly comparison
- Basic anomaly detection
- Rule-based optimisation suggestions

Future:
- Native AWS CUR integration
- AWS account connectivity
- AI-powered billing assistant
- Advanced anomaly detection
- Automated investigation history
- Multi-cloud support

## 6. Security and Limitations

- No automatic infrastructure modifications.
- No AWS credentials required in the MVP.
- No unsupported savings claims.
- No unnecessary transmission of complete
  billing records to external LLM providers.
- Synthetic datasets must be labelled as synthetic.
- Recommendations must distinguish observations
  from verified savings.

## 7. Success Criteria

The MVP should eventually be able to:

1. Accept a valid sample billing CSV.
2. Reject an invalid billing CSV with useful errors.
3. Calculate the correct total expenditure.
4. Compare two billing periods.
5. Identify an unusual spending increase.
6. Explain the evidence behind a recommendation.
