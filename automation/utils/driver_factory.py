"""Chrome WebDriver Factory with headless support."""
import os
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
from config.settings import (
    HEADLESS, WINDOW_WIDTH, WINDOW_HEIGHT,
    IMPLICIT_WAIT, PAGE_LOAD_WAIT
)


def _resolve_chromedriver_path() -> str:
    """
    ChromeDriverManager().install() sometimes returns a wrong file
    (e.g. THIRD_PARTY_NOTICES.chromedriver) for newer Chrome-for-Testing
    archives. Resolve the actual chromedriver executable from the driver
    directory it downloaded.
    """
    import sys
    path = ChromeDriverManager().install()
    if path.endswith(".exe") and os.path.isfile(path):
        return path
    driver_dir = os.path.dirname(path)
    for root, _dirs, files in os.walk(driver_dir):
        for f in files:
            if f == "chromedriver.exe" or (f == "chromedriver" and sys.platform != "win32"):
                return os.path.join(root, f)
    # Fall back to searching the whole webdriver-manager cache
    cache_root = os.path.join(os.path.expanduser("~"), ".wdm", "drivers", "chromedriver")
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
    options.add_argument("--start-maximized")
    options.add_argument("--ignore-certificate-errors")
    options.add_argument("--allow-insecure-localhost")
    options.add_experimental_option("excludeSwitches", ["enable-logging"])
    options.add_experimental_option("prefs", {
        "profile.default_content_setting_values.notifications": 2,
    })

    service = Service(_resolve_chromedriver_path())
    driver  = webdriver.Chrome(service=service, options=options)
    driver.implicitly_wait(IMPLICIT_WAIT)
    driver.set_page_load_timeout(PAGE_LOAD_WAIT)
    return driver
