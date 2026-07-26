"""Test data for Selenium E2E tests."""
import time


def generate_unique_email(prefix="selenium"):
    ts = int(time.time())
    return f"{prefix}_{ts}@testclinic.com"


VALID_USER = {
    "name":     "Dr. Selenium Test",
    "email":    "selenium.main@testclinic.com",
    "password": "SeleniumTest123",
    "clinic":   "Selenium Test Clinic",
    "role":     "dentist",
}

ADMIN_USER = {
    "name":     "Admin Selenium",
    "email":    "admin.selenium@testclinic.com",
    "password": "AdminSelenium123",
    "role":     "admin",
}

INVALID_USER = {
    "email":    "notanemail",
    "password": "123",
    "wrong_pw": "WrongPassword999",
}

VALID_PATIENT = {
    "first_name":  "Alice",
    "last_name":   "Testpatient",
    "dob":         "1990-06-15",
    "gender":      "female",
    "phone":       "9876543210",
    "smoking":     "never",
    "diabetes":    "none",
}

INVALID_PATIENT = {
    "first_name": "",
    "last_name":  "",
    "dob":        "",
}

PREDICTION_DATA = {
    "plaque_index":        "2.5",
    "bleeding_on_probing": "65",
    "pocket_depth":        "5.5",
    "attachment_loss":     "3.0",
    "oral_hygiene_score":  "4.0",
}
