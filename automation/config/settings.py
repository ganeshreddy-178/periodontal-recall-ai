"""Selenium Framework Configuration."""
import os

# ── Deployment URL ────────────────────────────────────────────────────────
BASE_URL = os.getenv(
    "BASE_URL",
    "https://ganeshreddy-178.github.io/periodontal-recall-ai/"
)

# ── Chrome Options ────────────────────────────────────────────────────────
# Always headless in CI (GitHub Actions), configurable locally
_ci = os.getenv("CI", "false").lower() == "true"
HEADLESS        = os.getenv("HEADLESS", "true" if _ci else "true").lower() == "true"
WINDOW_WIDTH    = 1920
WINDOW_HEIGHT   = 1080
IMPLICIT_WAIT   = 10
EXPLICIT_WAIT   = 20
PAGE_LOAD_WAIT  = 30

# ── Test Credentials ──────────────────────────────────────────────────────
TEST_EMAIL    = os.getenv("TEST_EMAIL",    "selenium.test@clinic.com")
TEST_PASSWORD = os.getenv("TEST_PASSWORD", "SeleniumTest123")
TEST_NAME     = os.getenv("TEST_NAME",     "Dr. Selenium Test")
ADMIN_EMAIL   = os.getenv("ADMIN_EMAIL",   "admin.selenium@clinic.com")
ADMIN_PASSWORD= os.getenv("ADMIN_PASSWORD","AdminSelenium123")

# ── Paths ─────────────────────────────────────────────────────────────────
BASE_DIR        = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCREENSHOTS_DIR = os.path.join(BASE_DIR, "screenshots")
LOGS_DIR        = os.path.join(BASE_DIR, "logs")
REPORTS_DIR     = os.path.join(BASE_DIR, "reports")
DATA_DIR        = os.path.join(BASE_DIR, "data")

# Ensure dirs exist
for _d in [SCREENSHOTS_DIR, LOGS_DIR, REPORTS_DIR, DATA_DIR]:
    os.makedirs(_d, exist_ok=True)

# ── Retry ─────────────────────────────────────────────────────────────────
MAX_RETRIES     = 3
RETRY_DELAY     = 2

# ── Thresholds ────────────────────────────────────────────────────────────
PASS_THRESHOLD  = 95.0   # % — workflow fails if below this

# ── Routes ───────────────────────────────────────────────────────────────
ROUTES = {
    "home":            BASE_URL,
    "login":           BASE_URL + "#/login",
    "register":        BASE_URL + "#/register",
    "dashboard":       BASE_URL + "#/dashboard",
    "patients":        BASE_URL + "#/patients",
    "history":         BASE_URL + "#/history",
    "profile":         BASE_URL + "#/profile",
    "forgot_password": BASE_URL + "#/forgot-password",
}

# ── GitHub Pages & Project ────────────────────────────────────────────────
PROJECT_NAME     = "Periodontal Recall AI"
GITHUB_PAGES_URL = BASE_URL
