---
name: financial-reporting-infra
description: Prepare the infrastructure for quarterly and annual reports.
---
# Financial Reporting Infra

1. Define KPIs: MRR/ARR, growth, churn, CAC, LTV, burn, runway, margin.
2. Data sources: DB, payments, marketing; PostgreSQL queries/views for each metric.
3. Templates: quarterly and annual report (`docs/business/reports/`), including comparison with the forecast.
4. Automation: a scheduled job that produces the data; a dashboard.
5. Note: this is no substitute for an accountant. Statutory reports are reviewed professionally.
