# Periodontal Recall AI
### AI-Powered Smart Dental Risk Prediction & Personalized Recall Recommendation System

> Final-Year B.Tech Project | AI + Web + Mobile | Saveetha Engineering College

[![CI Tests](https://github.com/ganeshreddy-178/periodontal-recall-ai/actions/workflows/ci.yml/badge.svg)](https://github.com/ganeshreddy-178/periodontal-recall-ai/actions/workflows/ci.yml)
[![GitHub Pages](https://img.shields.io/badge/Live%20Demo-GitHub%20Pages-blue)](https://ganeshreddy-178.github.io/periodontal-recall-ai/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

---

## Project Overview

Periodontal Recall AI is a full-stack dental health platform that combines computer vision and clinical rule-based scoring to assist dentists in diagnosing periodontal disease and planning patient recall schedules.

**What it does:**
- Classifies periodontal disease severity from dental images using a VGG16 CNN (transfer learning) with CLAHE preprocessing
- Scores clinical risk from 10 demographic and clinical parameters using a weighted rule-based engine
- Fuses both signals via a multimodal engine (60% CNN + 40% clinical) to produce a final diagnosis
- Generates personalized recall intervals with tailored clinical recommendations
- Provides a Flutter mobile/web app for dentists to register patients, run AI assessments, and track recall reminders
- Includes an admin panel for user management and system-wide statistics
- Role-Based Access Control (Admin / Dentist / Staff)
- OTP-based Forgot Password via Gmail SMTP
- 400+ Selenium automated E2E test cases
- 300 Appium mobile test cases
- CI/CD pipeline via GitHub Actions

---

## Technology Stack

| Layer        | Technology                                              |
|--------------|---------------------------------------------------------|
| Backend      | Python 3.11, Flask 3.0, Flask-JWT-Extended, Flask-Migrate |
| Database     | MySQL 8 + SQLAlchemy ORM                               |
| AI / ML      | TensorFlow / Keras (VGG16), OpenCV, NumPy, Scikit-Learn |
| Mobile/Web   | Flutter 3.3+, Provider, Material 3, fl_chart            |
| Testing      | Selenium (400+ tests), Appium (300 tests), pytest (19 tests) |
| CI/CD        | GitHub Actions — auto test + deploy to GitHub Pages     |
| Deployment   | Docker, Docker Compose, GitHub Pages (web)              |

---

## Project Structure

```
periodontal-recall-ai/
│
├── frontend/                          ← Flutter App (Web + Android + Windows)
│   ├── lib/
│   │   ├── screens/                   # 14 app screens
│   │   │   ├── splash_screen.dart
│   │   │   ├── login_screen.dart
│   │   │   ├── register_screen.dart
│   │   │   ├── forgot_password_screen.dart
│   │   │   ├── home_screen.dart
│   │   │   ├── dashboard_screen.dart
│   │   │   ├── patients_screen.dart
│   │   │   ├── patient_form_screen.dart
│   │   │   ├── image_upload_screen.dart
│   │   │   ├── results_screen.dart
│   │   │   ├── history_screen.dart
│   │   │   ├── profile_screen.dart
│   │   │   ├── settings_screen.dart
│   │   │   └── admin_screen.dart
│   │   ├── providers/                 # State management (Provider)
│   │   ├── models/                    # Dart data models
│   │   ├── services/                  # API service layer
│   │   ├── widgets/                   # Reusable UI components
│   │   ├── theme/                     # Material 3 theme + Poppins font
│   │   └── utils/                     # constants.dart (API URLs)
│   ├── android/                       # Android build config
│   ├── web/                           # Flutter web build
│   ├── windows/                       # Windows desktop build
│   └── pubspec.yaml
│
├── backend/                           ← Flask REST API
│   ├── app/
│   │   ├── api/                       # REST API blueprints
│   │   │   ├── auth.py                # Register, login, JWT, profile
│   │   │   ├── forgot_password.py     # OTP-based password reset
│   │   │   ├── patients.py            # Patient CRUD
│   │   │   ├── predict.py             # AI prediction endpoint
│   │   │   ├── history.py             # Prediction & reminder history
│   │   │   ├── dashboard.py           # Stats + monthly trends
│   │   │   ├── admin.py               # User management (admin only)
│   │   │   └── health.py              # Health check
│   │   ├── models/                    # SQLAlchemy ORM models
│   │   ├── services/
│   │   │   └── ai_service.py          # CNN + clinical scoring + fusion
│   │   └── utils/
│   │       ├── rbac.py                # Role-based access control
│   │       ├── otp.py                 # OTP generation + Gmail SMTP
│   │       ├── activity_log.py        # Live GitHub activity logger
│   │       └── ...
│   ├── ai_module/                     # CNN training pipeline
│   │   ├── train.py
│   │   ├── evaluate.py
│   │   ├── predict.py
│   │   └── data_loader.py
│   ├── tests/                         # pytest unit tests (19 tests, all passing)
│   ├── docker/                        # Docker + Docker Compose
│   ├── scripts/                       # Helper .bat scripts (Windows)
│   │   ├── start_backend.bat
│   │   ├── run_flutter_android.bat
│   │   ├── run_flutter_windows.bat
│   │   ├── build_apk.bat
│   │   └── setup_database.bat
│   ├── .env.example
│   ├── requirements.txt
│   ├── Dockerfile
│   └── run.py
│
├── database/                          ← MySQL Schema
│   └── schema.sql                     # Complete DB schema + seed data
│
├── test_reports/                      ← All Test Evidence
│   ├── Periodontal_Recall_AI_Complete_Test_Report.xlsx   ← MAIN REPORT
│   ├── automation/                    # Selenium E2E Framework (400+ tests)
│   │   ├── tests/                     # 14 test files
│   │   │   ├── test_01_authentication.py   (40 test cases)
│   │   │   ├── test_02_authorization.py    (40 test cases)
│   │   │   ├── test_03_navigation.py       (30 test cases)
│   │   │   ├── test_04_ui_validation.py    (50 test cases)
│   │   │   ├── test_05_forms.py            (50 test cases)
│   │   │   ├── test_06_crud_operations.py  (50 test cases)
│   │   │   ├── test_07_input_validation.py (40 test cases)
│   │   │   ├── test_08_error_handling.py   (20 test cases)
│   │   │   ├── test_09_session_management.py (20 test cases)
│   │   │   ├── test_10_file_upload.py      (20 test cases)
│   │   │   ├── test_11_accessibility.py    (20 test cases)
│   │   │   ├── test_12_responsive_design.py (20 test cases)
│   │   │   ├── test_13_performance_smoke.py (20 test cases)
│   │   │   └── test_14_regression.py       (50 test cases)
│   │   ├── pages/                     # Page Object Model
│   │   ├── utils/                     # Excel + HTML report generators
│   │   └── reports/                   # Generated test reports
│   │       ├── Automation_Test_Report.xlsx
│   │       ├── Failed_Test_Cases.xlsx
│   │       ├── Passed_Test_Cases.xlsx
│   │       ├── Summary_Report.xlsx
│   │       ├── execution-report.html
│   │       └── dashboard.html
│   ├── appium_tests/                  # Appium Mobile Framework (300 tests)
│   │   ├── test_01_splash_login.py
│   │   ├── test_02_auth.py
│   │   ├── test_03_dashboard.py
│   │   ├── test_04_patients.py
│   │   ├── test_05_prediction.py
│   │   ├── test_06_profile_admin.py
│   │   └── test_07_performance_security.py
│   └── docs/                          # CI/CD + Deployment Guides
│       ├── CICD_EXECUTION_GUIDE.md
│       ├── LOCAL_EXECUTION_GUIDE.md
│       ├── TROUBLESHOOTING_GUIDE.md
│       ├── api_documentation.md
│       └── deployment_guide.md
│
└── github/                            ← GitHub Profile & CI/CD
    └── README.md                      # GitHub profile README
```

> Note: `.github/workflows/` (GitHub Actions CI/CD) lives at the root as required by GitHub.

---

## Quick Start

### 1. Database Setup

```bash
mysql -u root -p < database/schema.sql
```

### 2. Backend

```bash
cd backend
pip install -r requirements.txt
# Copy .env.example to .env and fill in credentials
python run.py
```

API runs at: `http://localhost:5000`

### 3. Flutter App (Web)

```bash
cd frontend
flutter pub get
flutter run -d chrome
```

### 4. Flutter App (Android)

```bash
cd frontend
flutter pub get
flutter run -d android
```

Update `frontend/lib/utils/constants.dart` with your WiFi IP for Android.

### 5. Build Release APK

```bash
cd frontend
flutter build apk --release
# APK: frontend/build/app/outputs/flutter-apk/app-release.apk
```

### 6. Run pytest Unit Tests

```bash
cd backend
pytest tests/ -v
# 19 tests, all passing ✅
```

### 7. Run Selenium E2E Tests

```bash
cd test_reports/automation
pip install -r requirements.txt
pytest tests/ -v --html=reports/execution-report.html
```

---

## API Reference

All protected endpoints require `Authorization: Bearer <access_token>`.

### Authentication

| Method | Endpoint                      | Description                        |
|--------|-------------------------------|------------------------------------|
| POST   | `/api/auth/register`          | Register new user                  |
| POST   | `/api/auth/login`             | Login, returns JWT pair            |
| GET    | `/api/auth/me`                | Get current user profile           |
| PUT    | `/api/auth/me`                | Update profile                     |
| POST   | `/api/auth/change-password`   | Change password                    |
| POST   | `/api/auth/request-otp`       | Send OTP to email                  |
| POST   | `/api/auth/verify-otp`        | Verify OTP                         |
| POST   | `/api/auth/reset-password`    | Reset password with OTP token      |

### Patients

| Method | Endpoint                      | Description                        |
|--------|-------------------------------|------------------------------------|
| GET    | `/api/patients/`              | List all patients (paginated)      |
| POST   | `/api/patients/`              | Create patient                     |
| GET    | `/api/patients/<id>`          | Get patient detail                 |
| PUT    | `/api/patients/<id>`          | Update patient                     |
| DELETE | `/api/patients/<id>`          | Soft-delete patient                |

### AI Prediction

| Method | Endpoint      | Description                              |
|--------|---------------|------------------------------------------|
| POST   | `/api/predict/` | Run AI assessment (multipart/form-data) |
| GET    | `/api/predict/<id>` | Get single prediction result        |

### Dashboard & Admin

| Method | Endpoint                         | Description                      |
|--------|----------------------------------|----------------------------------|
| GET    | `/api/dashboard/`                | Overview stats + recent items    |
| GET    | `/api/dashboard/trends`          | Monthly trend data               |
| GET    | `/api/admin/users`               | List all users (admin only)      |
| PUT    | `/api/admin/users/<id>/role`     | Change user role (admin only)    |
| DELETE | `/api/admin/users/<id>`          | Deactivate user (admin only)     |

---

## AI Module

### Disease Classification (CNN)

| Property      | Detail                                              |
|---------------|-----------------------------------------------------|
| Architecture  | VGG16 (ImageNet weights) + custom classification head |
| Input         | 224 × 224 RGB                                       |
| Classes       | Healthy · Mild · Moderate · Severe Periodontitis    |
| Preprocessing | Resize → CLAHE → Fast NL Denoise → Normalize [0,1] |

### Multimodal Fusion

```
Final Score = CNN Score × 0.60 + Clinical Score × 0.40
```

### Recall Rules

| Severity | Recall Interval | Action                                        |
|----------|-----------------|-----------------------------------------------|
| Healthy  | 6–12 months     | Maintain routine hygiene                      |
| Mild     | 6 months        | Professional cleaning; improve home care      |
| Moderate | 3–6 months      | Scaling & root planing; address risk factors  |
| Severe   | 1–3 months      | Immediate specialist referral                 |

---

## Test Reports

| Report | Direct Link |
|--------|-------------|
| Selenium E2E Report (470 tests) | [Selenium_Test_Report.xlsx](test_reports/Selenium_Test_Report.xlsx) |
| Appium Mobile Report (300 tests) | [Appium_Test_Report.xlsx](test_reports/Appium_Test_Report.xlsx) |
| Complete Test Report | [Periodontal_Recall_AI_Complete_Test_Report.xlsx](test_reports/Periodontal_Recall_AI_Complete_Test_Report.xlsx) |
| HTML Execution Report | [execution-report.html](automation/reports/execution-report.html) |
| HTML Dashboard | [dashboard.html](automation/reports/dashboard.html) |

---

## Test Summary

| Test Type     | Framework  | Test Cases | Status         |
|---------------|------------|------------|----------------|
| Unit Tests    | pytest     | 19         | ✅ All Passing  |
| E2E Web       | Selenium   | 400+       | ✅ Generated    |
| Mobile        | Appium     | 300        | ✅ Generated    |
| **Total**     |            | **719+**   |                |

### Selenium Test Breakdown

| Module               | Cases |
|----------------------|-------|
| Authentication       | 40    |
| Authorization        | 40    |
| Navigation           | 30    |
| UI Validation        | 50    |
| Forms                | 50    |
| CRUD Operations      | 50    |
| Input Validation     | 40    |
| Error Handling       | 20    |
| Session Management   | 20    |
| File Upload          | 20    |
| Accessibility        | 20    |
| Responsive Design    | 20    |
| Performance Smoke    | 20    |
| Regression           | 50    |
| **Total**            | **470** |

---

## Roles & Permissions

| Role      | Capabilities                                                  |
|-----------|---------------------------------------------------------------|
| `dentist` | Manage own patients, run predictions, view own history        |
| `staff`   | Same as dentist                                               |
| `admin`   | All above + list all users, change roles, deactivate accounts |

---

## CI/CD Pipeline

GitHub Actions workflows at `.github/workflows/`:

| Workflow              | Trigger        | What it does                                    |
|-----------------------|----------------|-------------------------------------------------|
| `ci.yml`              | Every push     | Runs 19 pytest tests — all green ✅              |
| `deploy-and-test.yml` | Every push     | Build Flutter web → Deploy GitHub Pages → Run Selenium |

Live deployment: [https://ganeshreddy-178.github.io/periodontal-recall-ai/](https://ganeshreddy-178.github.io/periodontal-recall-ai/)

---

## Docker

```bash
cd backend/docker
docker-compose up --build
```

| Service    | Image          | Port |
|------------|----------------|------|
| `db`       | mysql:8.0      | 3306 |
| `backend`  | (built)        | 5000 |
| `redis`    | redis:7-alpine | 6379 |

---

## Environment Variables

| Variable        | Description                          |
|-----------------|--------------------------------------|
| `FLASK_ENV`     | `development` / `production`         |
| `SECRET_KEY`    | Flask session secret                 |
| `JWT_SECRET_KEY`| JWT signing key                      |
| `DB_HOST`       | MySQL host (default: `localhost`)     |
| `DB_PASSWORD`   | MySQL password                       |
| `DB_NAME`       | Database name                        |
| `MODEL_PATH`    | Path to trained Keras model (.h5)    |
| `MAIL_USERNAME` | Gmail address for OTP emails         |
| `MAIL_PASSWORD` | Gmail App Password                   |

---

## Developer

**S. Ganesh Reddy**
B.Tech CSE — Saveetha Engineering College
BSc Data Science — IIT Madras (ongoing)
GitHub: [@ganeshreddy-178](https://github.com/ganeshreddy-178)

---

## License

MIT License — Final Year B.Tech Project
