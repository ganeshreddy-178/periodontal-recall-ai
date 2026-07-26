# CI/CD Execution Guide — GitHub Actions & Pages Deployment

This guide explains the 13-stage automated CI/CD pipeline implemented in `.github/workflows/deploy-and-test.yml`.

---

## 🔄 Workflow Triggers

The workflow automatically executes on:
1. `push` to `main` branch
2. `pull_request` targeting `main` branch
3. `workflow_dispatch` (Manual execution from GitHub Actions UI)

---

## 🏗️ 13 Pipeline Stages

```
1. Repository Checkout
   ↓
2. Dependency Installation
   ↓
3. Build Application (Flutter Web)
   ↓
4. Static Analysis
   ↓
5. Deploy to GitHub Pages
   ↓
6. Wait for Deployment (Propagation delay)
   ↓
7. Deployment Verification (HTTP 200 & DOM render check)
   ↓
8. Run Selenium E2E Tests (400+ Test Suite against LIVE BASE_URL)
   ↓
9. Generate HTML Reports (dashboard.html & execution-report.html)
   ↓
10. Generate Excel Reports (6-Sheet Automation_Test_Report.xlsx)
   ↓
11. Upload Artifacts (30-day retention)
   ↓
12. Publish GitHub Step Summary
   ↓
13. Store Historical Results
```

---

## 🛡️ Pass/Fail Logic & Quality Gate

The pipeline evaluates overall execution metrics:
- **Deployment Gate**: Fails if build fails or live URL returns HTTP non-200.
- **Test Pass Rate Gate**: Fails if test pass rate falls below **95.0%**.

---

## 📦 Downloadable Artifacts

Every workflow run uploads test evidence preserved for 30 days:
- `Automation_Test_Report.xlsx`
- `Failed_Test_Cases.xlsx`
- `Passed_Test_Cases.xlsx`
- `Summary_Report.xlsx`
- `dashboard.html`
- `execution-report.html`
- `screenshots/` (Failure captures)
- `logs/` (Browser & test execution logs)
- `execution-results.json`
