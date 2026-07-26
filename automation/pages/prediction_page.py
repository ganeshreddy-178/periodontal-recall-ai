"""
automation/pages/prediction_page.py
Image Upload / Prediction Page Object.
"""

from __future__ import annotations

import time
import logging
import os

from selenium.webdriver.common.by import By

from automation.pages.base_page import BasePage

logger = logging.getLogger(__name__)


class PredictionPage(BasePage):

    # ── Actions ───────────────────────────────────────────────────────────────

    def navigate_via_patient(self, patient_name: str) -> None:
        """Navigate to prediction by tapping a patient."""
        el = self.find_by_text(patient_name)
        if el:
            self.js_click(el)
        time.sleep(1.5)

    def is_image_upload_page(self) -> bool:
        return (
            self.text_present("Upload", timeout=10)
            or self.text_present("Scan", timeout=10)
            or self.text_present("Image", timeout=10)
        )

    def click_upload_area(self) -> None:
        area = (
            self.find_by_aria_label("Upload image")
            or self.find_by_text("Upload")
        )
        if area:
            self.js_click(area)
        time.sleep(0.5)

    def upload_file(self, file_path: str) -> bool:
        """Upload a file via hidden input element."""
        inputs = self.find_all(By.CSS_SELECTOR, "input[type='file']")
        if inputs:
            inputs[0].send_keys(file_path)
            time.sleep(1)
            return True
        logger.warning("No file input found for upload")
        return False

    def click_predict(self) -> None:
        btn = (
            self.find_by_text("Analyze")
            or self.find_by_text("Predict")
            or self.find_by_text("Scan")
        )
        if btn:
            self.js_click(btn)
        time.sleep(3)

    def click_submit_clinical_data(self) -> None:
        btn = self.find_by_text("Submit") or self.find_by_text("Save")
        if btn:
            self.js_click(btn)
        time.sleep(2)

    # ── Verification ──────────────────────────────────────────────────────────

    def is_prediction_in_progress(self) -> bool:
        return (
            self.text_present("Analyzing", timeout=5)
            or self.text_present("Processing", timeout=5)
            or self.is_present(By.CSS_SELECTOR, "[aria-label*='progress']", timeout=5)
        )

    def is_upload_area_present(self) -> bool:
        return (
            self.text_present("Upload", timeout=5)
            or self.text_present("Image", timeout=5)
        )

    def has_clinical_form(self) -> bool:
        return (
            self.text_present("Age", timeout=5)
            or self.text_present("Smoking", timeout=5)
            or self.text_present("Clinical", timeout=5)
        )

    def get_patient_name_displayed(self) -> str:
        el = self.find_by_aria_label("patient_name")
        return el.text if el else self.text_present("Patient") and ""
