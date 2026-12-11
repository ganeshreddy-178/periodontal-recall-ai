"""Chrome WebDriver Factory — works on Windows (local) and Linux CI (GitHub Actions)."""
import os
import sys
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from config.settings import (
    HEADLESS, WINDOW_WIDTH, WINDOW_HEIGHT,
    IMPLICIT_WAIT, PAGE_LOAD_WAIT
)


def _resolve_chromedriver_path() -> str:
    """
    In GitHub Actions CI, chromedriver is on PATH after setup-chrome.
    On Windows local, use webdriver-manager but resolve the actual .exe.
    """
    # CI environment — use system chromedriver
    if os.getenv("CI", "false").lower() == "true":
        import shutil
        path = shutil.which("chromedriver")
        if path:
            return path
        # fallback
        return "chromedriver"

    # Local Windows — use webdriver-manager, resolve real binary
    from webdriver_manager.chrome import ChromeDriverManager
    path = ChromeDriverManager().install()

    # webdriver-manager 4.x bug: returns THIRD_PARTY_NOTICES file
    if path.endswith(".exe") and os.path.isfile(path):
        return path

    driver_dir = os.path.dirname(path)
    for root, _dirs, files in os.walk(driver_dir):
        for f in files:
            if f == "chromedriver.exe" or (f == "chromedriver" and sys.platform != "win32"):
                return os.path.join(root, f)

    # Scan full wdm cache
    cache_root = os.path.join(os.path.expanduser("~"), ".wdm", "drivers", "chromedriver")
    if os.path.isdir(cache_root):
        for root, _dirs, files in os.walk(cache_root):
            for f in files:
                if f == "chromedriver.exe" or (f == "chromedriver" and sys.platform != "win32"):
                    return os.path.join(root, f)
    return path


def create_driver() -> webdriver.Chrome:
    """Create and return a configured Chrome WebDriver."""
    options = Options()

    if HEADLESS:
        options.add_argument("--headless=new")

    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--disable-gpu")
    options.add_argument("--disable-extensions")
    options.add_argument("--disable-popup-blocking")
    options.add_argument(f"--window-size={WINDOW_WIDTH},{WINDOW_HEIGHT}")
    options.add_argument("--ignore-certificate-errors")
    options.add_argument("--allow-insecure-localhost")
    options.add_argument("--disable-web-security")
    options.add_argument("--remote-debugging-port=9222")
    options.add_experimental_option("excludeSwitches", ["enable-logging"])
    options.add_experimental_option("prefs", {
        "profile.default_content_setting_values.notifications": 2,
    })

    chromedriver_path = _resolve_chromedriver_path()
    service = Service(chromedriver_path)

    driver = webdriver.Chrome(service=service, options=options)
    driver.implicitly_wait(IMPLICIT_WAIT)
    driver.set_page_load_timeout(PAGE_LOAD_WAIT)
    return driver
