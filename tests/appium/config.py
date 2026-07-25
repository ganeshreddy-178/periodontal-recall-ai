"""Appium configuration for Periodontal Recall AI Android app."""

# Appium server
APPIUM_SERVER = "http://127.0.0.1:4723"

# App credentials for testing
TEST_EMAIL    = "testdoctor@clinic.com"
TEST_PASSWORD = "Test1234"
TEST_NAME     = "Dr. Test Doctor"

# Backend API URL
BACKEND_URL = "http://10.105.200.188:5000/api"

# Desired capabilities
DESIRED_CAPS = {
    "platformName":          "Android",
    "automationName":        "UiAutomator2",
    "deviceName":            "Android Device",
    "appPackage":            "com.example.periodontal_recall_ai",
    "appActivity":           "com.example.periodontal_recall_ai.MainActivity",
    "noReset":               False,
    "fullReset":             False,
    "newCommandTimeout":     120,
    "androidInstallTimeout": 90000,
    "autoGrantPermissions":  True,
}

# Timeouts
IMPLICIT_WAIT   = 10
EXPLICIT_WAIT   = 15
ANIMATION_WAIT  = 3
