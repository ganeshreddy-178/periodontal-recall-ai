# 📦 Backend — Flask REST API

**Technology:** Python 3.11, Flask 3.0, SQLAlchemy, MySQL, JWT

## What This Folder Contains
This is the complete server-side backend for Periodontal Recall AI.

## Folder Structure
```
backend/
├── app/
│   ├── api/              ← REST API endpoints
│   │   ├── auth.py       ← Register, Login, JWT
│   │   ├── forgot_password.py ← OTP email reset
│   │   ├── patients.py   ← Patient CRUD
│   │   ├── predict.py    ← AI Prediction
│   │   ├── dashboard.py  ← Stats & Analytics
│   │   ├── history.py    ← Predictions & Reminders
│   │   ├── admin.py      ← Admin panel (admin only)
│   │   └── health.py     ← Health check
│   ├── models/           ← SQLAlchemy database models
│   ├── services/
│   │   └── ai_service.py ← CNN + Clinical Risk + Fusion
│   └── utils/            ← Helpers, RBAC, OTP, validators
├── ai_module/            ← CNN model training scripts
├── tests/                ← Pytest test suite (19 tests)
├── run.py                ← App entry point
├── requirements.txt      ← Python dependencies
└── Dockerfile            ← Docker container config
```

## How to Run
```bash
cd backend
pip install -r requirements.txt
python run.py
```
API runs at: http://localhost:5000
