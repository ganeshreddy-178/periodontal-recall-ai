"""Base test class with Appium driver setup and Excel reporting."""
import time
import traceback
from datetime import datetime
from appium import webdriver
from appium.options import UiAutomator2Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from config import APPIUM_SERVER, DESIRED_CAPS, IMPLICIT_WAIT, EXPLICIT_WAIT


class BaseTest:
    driver       = None
    test_results = []

    @classmethod
    def setup_class(cls):
        options = UiAutomator2Options()
        for k, v in DESIRED_CAPS.items():
            setattr(options, k, v)
        cls.driver = webdriver.Remote(APPIUM_SERVER, options=options)
        cls.driver.implicitly_wait(IMPLICIT_WAIT)
        time.sleep(3)

    @classmethod
    def teardown_class(cls):
        if cls.driver:
            cls.driver.quit()

    def wait_for(self, by, value, timeout=EXPLICIT_WAIT):
        return WebDriverWait(self.driver, timeout).until(
            EC.presence_of_element_located((by, value))
        )

    def wait_clickable(self, by, value, timeout=EXPLICIT_WAIT):
        return WebDriverWait(self.driver, timeout).until(
            EC.element_to_be_clickable((by, value))
        )

    def find_by_key(self, key):
        """Find Flutter widget by accessibility id (mapped from Key)."""
        return self.driver.find_element(
            By.ACCESSIBILITY_ID, key)

    def find_by_text(self, text):
        return self.driver.find_element(
            By.XPATH, f'//*[@text="{text}"]')

    def find_by_partial_text(self, text):
        return self.driver.find_element(
            By.XPATH, f'//*[contains(@text, "{text}")]')

    def record(self, tc_id, name, category, status,
               expected, actual, notes=""):
        self.test_results.append({
            "TC_ID":    tc_id,
            "Category": category,
            "Test Name": name,
            "Expected": expected,
            "Actual":   actual,
            "Status":   status,
            "Notes":    notes,
            "Timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        })

    def run_test(self, tc_id, name, category, expected, fn):
        """Execute a test case and record pass/fail."""
        try:
            result = fn()
            actual = result if isinstance(result, str) else "As expected"
            self.record(tc_id, name, category, "PASS",
                        expected, actual)
            print(f"  ✅ [{tc_id}] {name}")
        except Exception as e:
            self.record(tc_id, name, category, "FAIL",
                        expected, str(e)[:120],
                        traceback.format_exc()[:200])
            print(f"  ❌ [{tc_id}] {name} — {e}")
