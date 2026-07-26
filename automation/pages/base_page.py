"""Base Page Object — all pages inherit from this."""
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from selenium.common.exceptions import (
    NoSuchElementException, TimeoutException, StaleElementReferenceException
)
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from utils.wait_utils import (wait_for_element, wait_for_clickable,
                               wait_for_visible, wait_for_page_load)
from utils.screenshot_utils import take_screenshot
from config.settings import EXPLICIT_WAIT


class BasePage:
    def __init__(self, driver):
        self.driver  = driver
        self.timeout = EXPLICIT_WAIT

    def navigate_to(self, url: str):
        self.driver.get(url)
        wait_for_page_load(self.driver)
        time.sleep(2)

    def find_element(self, by, value):
        return wait_for_element(self.driver, by, value, self.timeout)

    def find_elements(self, by, value):
        return self.driver.find_elements(by, value)

    def click(self, by, value):
        el = wait_for_clickable(self.driver, by, value, self.timeout)
        el.click()
        time.sleep(0.5)

    def type_text(self, by, value, text: str):
        el = wait_for_visible(self.driver, by, value, self.timeout)
        el.clear()
        el.send_keys(text)

    def get_text(self, by, value) -> str:
        return self.find_element(by, value).text

    def is_visible(self, by, value) -> bool:
        try:
            el = wait_for_visible(self.driver, by, value, 5)
            return el.is_displayed()
        except Exception:
            return False

    def get_title(self) -> str:
        return self.driver.title

    def get_url(self) -> str:
        return self.driver.current_url

    def take_screenshot(self, name: str) -> str:
        return take_screenshot(self.driver, name)

    def get_console_logs(self) -> list:
        try:
            return self.driver.get_log("browser")
        except Exception:
            return []

    def wait_for_page_load(self):
        wait_for_page_load(self.driver)

    def scroll_to_bottom(self):
        self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")

    def scroll_to_top(self):
        self.driver.execute_script("window.scrollTo(0, 0);")

    def element_count(self, by, value) -> int:
        return len(self.find_elements(by, value))

    def get_page_source(self) -> str:
        return self.driver.page_source
