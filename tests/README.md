# 🧪 Testing — Appium Android Tests + Selenium Web Tests

## What This Folder Contains
Complete automated test suites for mobile and web applications.

## Folder Structure
```
tests/
├── appium/               ← Android Mobile Testing (300 test cases)
│   ├── test_01_splash.py         TC001-TC020  Splash Screen
│   ├── test_02_auth.py           TC021-TC050  Authentication
│   ├── test_03_dashboard.py      TC051-TC090  Dashboard
│   ├── test_04_patients.py       TC091-TC150  Patient Management
│   ├── test_05_prediction.py     TC151-TC210  AI Prediction
│   ├── test_06_profile_admin.py  TC211-TC270  Profile & Admin
│   ├── test_07_performance.py    TC271-TC300  Performance & Security
│   ├── base_test.py              Base test class
│   ├── config.py                 Appium configuration
│   ├── report_generator.py       Excel report generator
│   └── run_all_tests.py          Run all 300 tests + generate report
│
└── selenium/             ← Web Selenium Tests (see automation/ folder)
```

## Run Appium Tests
```bash
cd tests/appium
pip install -r requirements.txt
# Start Appium server + connect Android phone
python run_all_tests.py
# Excel report saved to: tests/reports/
```
