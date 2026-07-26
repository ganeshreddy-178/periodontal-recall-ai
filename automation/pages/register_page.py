"""Register Page Object."""
import sys, os, time
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from config.settings import BASE_URL


class RegisterPage(BasePage):
    NAME_FIELD    = (By.XPATH, "//*[contains(@aria-label,'Full Name') or contains(@placeholder,'Full Name')]")
    EMAIL_FIELD   = (By.CSS_SELECTOR, "input[type='email']")
    PASSWORD_FIELD= (By.CSS_SELECTOR, "input[type='password']")
    CLINIC_FIELD  = (By.XPATH, "//*[contains(@aria-label,'Clinic') or contains(@placeholder,'Clinic')]")
    ROLE_DROPDOWN = (By.XPATH, "//*[contains(@aria-label,'Role')]")
    SUBMIT_BTN    = (By.XPATH, "//*[contains(text(),'Create Account')]")
    SIGNIN_LINK   = (By.XPATH, "//*[contains(text(),'Sign In')]")
    ERROR_MSG     = (By.XPATH, "//*[contains(text(),'failed') or contains(text(),'Error') or contains(text(),'Invalid')]")

    def is_register_page(self) -> bool:
        return self.is_visible(*self.SUBMIT_BTN)

    def register(self, name, email, password, clinic="Test Clinic", role="dentist"):
        try: self.type_text(*self.NAME_FIELD, name)
        except Exception: pass
        try: self.type_text(*self.EMAIL_FIELD, email)
        except Exception: pass
        try: self.type_text(*self.PASSWORD_FIELD, password)
        except Exception: pass
        try: self.type_text(*self.CLINIC_FIELD, clinic)
        except Exception: pass
        self.click(*self.SUBMIT_BTN)
        time.sleep(3)

    def get_error_message(self):
        try: return self.get_text(*self.ERROR_MSG)
        except Exception: return ""
