# Periodontal Recall AI — Appium Test Suite

## Overview
300 automated test cases for the Android mobile application using Appium + UiAutomator2.
Generates a detailed Excel report with pass/fail analysis, charts, and category breakdown.

## Test Coverage

| File | Test IDs | Category | Cases |
|------|----------|----------|-------|
| `test_01_splash.py` | TC001–TC020 | Splash Screen | 20 |
| `test_02_auth.py` | TC021–TC050 | Login, Register, Forgot Password | 30 |
| `test_03_dashboard.py` | TC051–TC090 | Dashboard, Navigation | 40 |
| `test_04_patients.py` | TC091–TC150 | Patient CRUD | 60 |
| `test_05_prediction.py` | TC151–TC210 | AI Prediction, Results, History | 60 |
| `test_06_profile_admin.py` | TC211–TC270 | Profile, Admin, Settings | 60 |
| `test_07_performance_security.py` | TC271–TC300 | Performance, Security, E2E | 30 |
| **Total** | | | **300** |

## Prerequisites

### 1. Install Python packages
```bash
cd tests/appium
pip install -r requirements.txt
```

### 2. Install Appium
```bash
npm install -g appium
appium driver install uiautomator2
```

### 3. Start Appium server
```bash
appium --port 4723
```

### 4. Connect Android phone
- Enable Developer Mode
- Enable USB Debugging
- Connect via USB
- Verify: `adb devices`

### 5. Install APK on phone
```
flutter_app/build/app/outputs/flutter-apk/app-release.apk
```

### 6. Start backend
```bash
cd backend
python run.py
```

### 7. Update config.py
Edit `config.py` with your:
- PC's WiFi IP address
- Test credentials

## Running Tests

```bash
cd tests/appium
python run_all_tests.py
```

## Excel Report
Generated at: `tests/reports/Appium_Test_Report_YYYYMMDD_HHMMSS.xlsx`

### Report Sheets:
1. **Test Report Cover** — Project info
2. **Summary** — Pass/Fail counts + category breakdown
3. **All Test Cases** — All 300 results (green=pass, red=fail)
4. **Passed Tests** — Only passed tests
5. **Failed Tests** — Only failed tests (for debugging)
6. **Charts & Analytics** — Pie chart + bar chart

## Test Categories

| Category | Description |
|----------|-------------|
| Splash | App launch and splash screen |
| Login | Login form validation and auth |
| Register | Registration flow |
| ForgotPassword | OTP password reset |
| Dashboard | Stats, charts, navigation |
| Patients | Patient CRUD operations |
| PatientForm | Patient form validation |
| Prediction | AI scan and prediction |
| Results | Results screen elements |
| History | Prediction history |
| Profile | User profile management |
| Admin | Admin panel (admin role) |
| Settings | App settings |
| Performance | Speed and memory |
| Security | Auth and data security |
| E2E | End-to-end flows |
