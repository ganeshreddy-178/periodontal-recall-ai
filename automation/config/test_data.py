"""
automation/config/test_data.py
Test data for Periodontal Recall AI Selenium tests.
"""

import os
import random
import string
from datetime import datetime

# ── Helper ────────────────────────────────────────────────────────────────────

def _rand_suffix(n: int = 6) -> str:
    return "".join(random.choices(string.ascii_lowercase + string.digits, k=n))


TS = datetime.now().strftime("%Y%m%d%H%M%S")

# ── Credentials ───────────────────────────────────────────────────────────────
VALID_CREDENTIALS = {
    "admin": {
        "email": os.environ.get("TEST_ADMIN_EMAIL", "admin@periodontal.ai"),
        "password": os.environ.get("TEST_ADMIN_PASSWORD", "Admin@12345"),
        "role": "admin",
        "full_name": "Dr. Admin User",
        "clinic": "Admin Dental Clinic",
    },
    "dentist": {
        "email": os.environ.get("TEST_DENTIST_EMAIL", "dentist@periodontal.ai"),
        "password": os.environ.get("TEST_DENTIST_PASSWORD", "Dentist@12345"),
        "role": "dentist",
        "full_name": "Dr. John Dentist",
        "clinic": "Downtown Dental",
    },
    "staff": {
        "email": os.environ.get("TEST_STAFF_EMAIL", "staff@periodontal.ai"),
        "password": os.environ.get("TEST_STAFF_PASSWORD", "Staff@12345"),
        "role": "staff",
        "full_name": "Jane Staff",
        "clinic": "Downtown Dental",
    },
}

INVALID_CREDENTIALS = [
    {"email": "wrong@email.com",       "password": "WrongPass1!"},
    {"email": "admin@periodontal.ai",  "password": "wrongpassword"},
    {"email": "",                      "password": "Admin@12345"},
    {"email": "admin@periodontal.ai",  "password": ""},
    {"email": "notanemail",            "password": "Admin@12345"},
    {"email": "a@b.c",                "password": "short"},
    {"email": "test@test.com",         "password": "123456"},
    {"email": " ",                     "password": " "},
    {"email": "ADMIN@PERIODONTAL.AI",  "password": "Admin@12345"},
    {"email": "admin@periodontal.ai",  "password": "Admin@1234"},
]

# ── Registration data ─────────────────────────────────────────────────────────
def new_user_data(role: str = "dentist") -> dict:
    """Return a unique registration payload for a fresh test user."""
    suffix = _rand_suffix()
    return {
        "full_name":   f"Test {role.capitalize()} {suffix}",
        "email":       f"test_{role}_{suffix}@automation.test",
        "password":    "Test@12345",
        "role":        role,
        "clinic_name": f"Test Clinic {suffix}",
    }

REGISTER_ROLES = ["dentist", "staff", "admin"]

INVALID_REGISTRATION = [
    {"full_name": "",                "email": "a@b.com",     "password": "Test@12345", "error": "name"},
    {"full_name": "Jane",            "email": "",            "password": "Test@12345", "error": "email"},
    {"full_name": "Jane",            "email": "notanemail",  "password": "Test@12345", "error": "email"},
    {"full_name": "Jane",            "email": "a@b.com",     "password": "short",      "error": "password"},
    {"full_name": "Jane",            "email": "a@b.com",     "password": "",           "error": "password"},
    {"full_name": "A" * 201,         "email": "a@b.com",     "password": "Test@12345", "error": "name_long"},
]

# ── Patient data ───────────────────────────────────────────────────────────────
PATIENT_DATA = [
    {
        "first_name":   "Alice",
        "last_name":    "Johnson",
        "email":        "alice.johnson@patient.test",
        "phone":        "1234567890",
        "date_of_birth": "1985-03-15",
        "gender":       "female",
        "medical_history": "Hypertension",
        "smoking_status": "non-smoker",
        "diabetes_status": "no",
    },
    {
        "first_name":   "Bob",
        "last_name":    "Smith",
        "email":        "bob.smith@patient.test",
        "phone":        "0987654321",
        "date_of_birth": "1972-07-22",
        "gender":       "male",
        "medical_history": "Diabetes Type 2",
        "smoking_status": "smoker",
        "diabetes_status": "yes",
    },
    {
        "first_name":   "Carol",
        "last_name":    "Davis",
        "email":        "carol.davis@patient.test",
        "phone":        "5551234567",
        "date_of_birth": "1990-11-05",
        "gender":       "female",
        "medical_history": "None",
        "smoking_status": "ex-smoker",
        "diabetes_status": "no",
    },
    {
        "first_name":   "David",
        "last_name":    "Brown",
        "email":        "david.brown@patient.test",
        "phone":        "4449876543",
        "date_of_birth": "1968-01-30",
        "gender":       "male",
        "medical_history": "Heart disease",
        "smoking_status": "smoker",
        "diabetes_status": "yes",
    },
    {
        "first_name":   "Emma",
        "last_name":    "Wilson",
        "email":        "emma.wilson@patient.test",
        "phone":        "3336547890",
        "date_of_birth": "2000-06-19",
        "gender":       "female",
        "medical_history": "None",
        "smoking_status": "non-smoker",
        "diabetes_status": "no",
    },
]

def new_patient_data() -> dict:
    suffix = _rand_suffix()
    return {
        "first_name":   f"Patient_{suffix}",
        "last_name":    "AutoTest",
        "email":        f"patient_{suffix}@automation.test",
        "phone":        f"999{random.randint(1000000, 9999999)}",
        "date_of_birth": "1990-01-01",
        "gender":       random.choice(["male", "female"]),
        "medical_history": "None",
        "smoking_status": "non-smoker",
        "diabetes_status": "no",
    }

INVALID_PATIENT_DATA = [
    {"first_name": "",      "last_name": "Smith",  "email": "a@b.com", "error": "first_name"},
    {"first_name": "John",  "last_name": "",       "email": "a@b.com", "error": "last_name"},
    {"first_name": "John",  "last_name": "Doe",    "email": "invalid", "error": "email"},
    {"first_name": "John",  "last_name": "Doe",    "email": "",        "error": "email"},
]

# ── Prediction / clinical data ────────────────────────────────────────────────
CLINICAL_PARAMS = {
    "age": 45,
    "sex": "male",
    "smoking": 1,
    "diabetes": 0,
    "bleeding_on_probing": 1,
    "probing_depth_avg": 4.5,
    "bone_loss_pct": 25.0,
    "tooth_mobility": 1,
    "furcation_involvement": 0,
    "pocket_depth_max": 6,
}

SEVERITY_LEVELS = ["healthy", "mild", "moderate", "severe"]
RISK_LEVELS = ["low", "moderate", "high"]
RECALL_INTERVALS = {
    "healthy":  (6,  12),
    "mild":     (3,  6),
    "moderate": (2,  3),
    "severe":   (1,  2),
}

# ── Navigation paths ──────────────────────────────────────────────────────────
NAV_TABS = [
    {"label": "Dashboard", "index": 0, "key": "dashboard_screen"},
    {"label": "Patients",  "index": 1, "key": "patients_screen"},
    {"label": "History",   "index": 2, "key": "history_screen"},
    {"label": "Profile",   "index": 3, "key": "profile_screen"},
]

# ── UI text expectations ──────────────────────────────────────────────────────
EXPECTED_TEXTS = {
    "login": ["Welcome Back", "Periodontal Recall AI", "Sign In", "Forgot Password"],
    "register": ["Create Account", "Full Name", "Email", "Password", "Role"],
    "dashboard": ["Dashboard", "Total Patients", "Total Scans", "Risk Distribution"],
    "patients": ["Patients", "Search"],
    "profile": ["Profile", "Email", "Role", "Logout"],
}

# ── Accessibility test expectations ──────────────────────────────────────────
ARIA_LABELS = [
    "login_email_field",
    "login_password_field",
    "login_submit_button",
]

# ── Performance thresholds (seconds) ─────────────────────────────────────────
PERF_THRESHOLDS = {
    "page_load":      10.0,
    "login_action":    5.0,
    "search_response": 3.0,
    "navigation":      3.0,
}

# ── File upload test data ─────────────────────────────────────────────────────
VALID_IMAGE_EXTENSIONS = [".jpg", ".jpeg", ".png"]
INVALID_IMAGE_EXTENSIONS = [".txt", ".pdf", ".exe", ".csv"]
MAX_FILE_SIZE_MB = 10

# ── Error messages to verify ──────────────────────────────────────────────────
ERROR_MESSAGES = {
    "login_failed":      ["Login failed", "Invalid credentials", "incorrect"],
    "required_field":    ["Required", "required", "cannot be empty"],
    "invalid_email":     ["valid email", "invalid email", "Enter a valid"],
    "password_short":    ["Too short", "minimum", "characters"],
    "network_error":     ["error", "failed", "unavailable"],
}
