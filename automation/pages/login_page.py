"""Login Page Object."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from config.settings import BASE_URL
import time


class LoginPage(BasePage):
    URL = BASE_URL

    # Locators — Flutter web renders as canvas/shadow DOM
    # Use CSS/XPath for web-rendered Flutter elements
    EMAIL_FIELD       = (By.CSS_SELECTOR, "input[type='email'], flt-semantics[aria-label*='Email']")
    PASSWORD_FIELD    = (By.CSS_SELECTOR, "input[type='password'], flt-semantics[aria-label*='Password']")
    SIGN_IN_BTN       = (By.XPATH, "//*[contains(text(),'Sign In') or contains(@aria-label,'Sign In')]")
    REGISTER_BTN      = (By.XPATH, "//*[contains(text(),'Create New Account') or contains(@aria-label,'Create New Account')]")
    FORGOT_PASS       = (By.XPATH, "//*[contains(text(),'Forgot Password') or contains(@aria-label,'Forgot Password')]")
    APP_TITLE         = (By.XPATH, "//*[contains(text(),'Periodontal Recall AI')]")
    WELCOME_TEXT      = (By.XPATH, "//*[contains(text(),'Welcome Back')]")
    ERROR_MSG         = (By.XPATH, "//*[contains(@class,'snack') or contains(text(),'failed') or contains(text(),'Invalid')]")

    def navigate_to_login(self):
        self.navigate_to(self.URL)
        time.sleep(3)

    def is_login_page(self) -> bool:
        return self.is_visible(*self.WELCOME_TEXT) or self.is_visible(*self.SIGN_IN_BTN)

    def enter_email(self, email: str):
        self.type_text(*self.EMAIL_FIELD, email)

    def enter_password(self, password: str):
        self.type_text(*self.PASSWORD_FIELD, password)

    def click_sign_in(self):
        self.click(*self.SIGN_IN_BTN)
        time.sleep(2)

    def login(self, email: str, password: str):
        self.enter_email(email)
        self.enter_password(password)
        self.click_sign_in()

    def click_forgot_password(self):
        self.click(*self.FORGOT_PASS)
        time.sleep(2)

    def click_register(self):
        self.click(*self.REGISTER_BTN)
        time.sleep(2)

    def get_error_message(self) -> str:
        try:
            return self.get_text(*self.ERROR_MSG)
        except Exception:
            return ""

    def is_app_title_visible(self) -> bool:
        return self.is_visible(*self.APP_TITLE)

    def is_email_field_visible(self) -> bool:
        return self.is_visible(*self.EMAIL_FIELD)

    def is_password_field_visible(self) -> bool:
        return self.is_visible(*self.PASSWORD_FIELD)
