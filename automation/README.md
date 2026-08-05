# 🌐 Selenium Web Testing — E2E Automated Tests

**Technology:** Python, Selenium 4, Pytest, Headless Chrome

## What This Folder Contains
400+ Selenium test cases running against the live GitHub Pages web deployment.

## Folder Structure
```
automation/
├── config/
│   └── settings.py          ← BASE_URL, Chrome options, credentials
├── pages/                   ← Page Object Model (POM)
│   ├── base_page.py         ← Base class for all pages
│   ├── login_page.py        ← Login page objects
│   ├── register_page.py     ← Register page objects
│   └── dashboard_page.py    ← Dashboard page objects
├── tests/                   ← 400+ Test Cases
│   ├── test_01_authentication.py    TC_AUTH_001-040  (40 cases)
│   ├── test_02_authorization.py     TC_AUTHZ_001-040 (40 cases)
│   ├── test_03_navigation.py        TC_NAV_001-030   (30 cases)
│   ├── test_04_ui_validation.py     TC_UI_001-050    (50 cases)
│   ├── test_05_forms.py             TC_FORM_001-050  (50 cases)
│   ├── test_06_crud_operations.py   TC_CRUD_001-050  (50 cases)
│   ├── test_07_input_validation.py  TC_INPUT_001-040 (40 cases)
│   ├── test_08_error_handling.py    TC_ERR_001-020   (20 cases)
│   ├── test_09_session_management.py TC_SESS_001-020 (20 cases)
│   ├── test_10_file_upload.py       TC_FILE_001-020  (20 cases)
│   ├── test_11_accessibility.py     TC_ACC_001-020   (20 cases)
│   ├── test_12_responsive_design.py TC_RESP_001-020  (20 cases)
│   ├── test_13_performance_smoke.py TC_PERF_001-020  (20 cases)
│   └── test_14_regression.py        TC_REG_001-050   (50 cases)
├── data/
│   └── test_data.py         ← Test credentials and data
├── utils/
│   ├── driver_factory.py    ← Chrome WebDriver setup
│   ├── wait_utils.py        ← Explicit waits
│   ├── screenshot_utils.py  ← Failure screenshots
│   ├── logger.py            ← Test logging
│   ├── verify_deployment.py ← Deployment health check
│   ├── html_report_generator.py  ← HTML report
│   ├── excel_report_generator.py ← Excel report
│   └── publish_summary.py   ← GitHub Actions summary
├── reports/                 ← Generated test reports
└── screenshots/             ← Failure screenshots
```

## How to Run
```bash
cd automation
pip install -r requirements.txt
BASE_URL=https://ganeshreddy-178.github.io/periodontal-recall-ai/ pytest tests/ -v
```

## Reports Generated
- `reports/Automation_Test_Report.xlsx`
- `reports/dashboard.html`
- `reports/execution-results.json`
