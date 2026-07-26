"""Dashboard Page Object."""
import sys, os, time
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class DashboardPage(BasePage):
    TOTAL_PATIENTS = (By.XPATH, "//*[contains(text(),'Total Patients')]")
    TOTAL_SCANS    = (By.XPATH, "//*[contains(text(),'Total Scans')]")
    LOW_RISK       = (By.XPATH, "//*[contains(text(),'Low Risk')]")
    HIGH_RISK      = (By.XPATH, "//*[contains(text(),'High Risk')]")
    NEW_PATIENT_FAB= (By.XPATH, "//*[contains(text(),'New Patient')]")
    NAV_DASHBOARD  = (By.XPATH, "//*[contains(text(),'Dashboard')]")
    NAV_PATIENTS   = (By.XPATH, "//*[contains(text(),'Patients')]")
    NAV_HISTORY    = (By.XPATH, "//*[contains(text(),'History')]")
    NAV_PROFILE    = (By.XPATH, "//*[contains(text(),'Profile')]")
    GREETING       = (By.XPATH, "//*[contains(text(),'Hello')]")
    RISK_DIST      = (By.XPATH, "//*[contains(text(),'Risk Distribution')]")
    SEV_BREAK      = (By.XPATH, "//*[contains(text(),'Severity Breakdown')]")
    MONTHLY_PRED   = (By.XPATH, "//*[contains(text(),'Monthly Predictions')]")
    RECENT_PRED    = (By.XPATH, "//*[contains(text(),'Recent Predictions')]")

    def is_dashboard_page(self) -> bool:
        return self.is_visible(*self.TOTAL_PATIENTS) or self.is_visible(*self.GREETING)

    def click_new_patient(self):
        self.click(*self.NEW_PATIENT_FAB); time.sleep(2)

    def navigate_to_patients(self):
        self.click(*self.NAV_PATIENTS); time.sleep(2)

    def navigate_to_history(self):
        self.click(*self.NAV_HISTORY); time.sleep(2)

    def navigate_to_profile(self):
        self.click(*self.NAV_PROFILE); time.sleep(2)

    def navigate_to_dashboard(self):
        self.click(*self.NAV_DASHBOARD); time.sleep(2)
