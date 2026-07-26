# Periodontal Recall AI — Selenium E2E Framework

## Overview
400+ Selenium test cases against the live GitHub Pages deployment.
Generates Excel + HTML reports with screenshots and logs.

## Folder Structure
```
automation/
├── pages/          # Page Object Model
├── tests/          # 400+ test cases
├── data/           # Test data
├── utils/          # Helpers, reporters
├── reports/        # Generated reports
├── screenshots/    # Failure screenshots
├── logs/           # Test logs
└── config/         # Settings
```

## Setup
```bash
cd automation
pip install -r requirements.txt
```

## Run Locally
```bash
cd automation
BASE_URL=https://ganeshreddy-178.github.io/periodontal-recall-ai/ pytest tests/ -v --html=reports/report.html
```

## Run in CI
GitHub Actions workflow at `.github/workflows/deploy-and-test.yml` runs automatically on push.

## Reports
- `reports/Automation_Test_Report.xlsx`
- `reports/dashboard.html`
- `reports/execution-results.json`
