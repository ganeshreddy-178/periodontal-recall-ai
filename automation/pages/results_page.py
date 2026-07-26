"""
automation/pages/results_page.py
Results Page Object.
"""

from __future__ import annotations

import time
import logging

from selenium.webdriver.common.by import By

from automation.pages.base_page import BasePage
from automation.config.settings import FL

logger = logging.getLogger(__name__)


class ResultsPage(BasePage):

    SCREEN = FL["results_screen"]

    # ── Verification ──────────────────────────────────────────────────────────

    def is_results_page(self) -> bool:
        return (
            self.is_visible(By.CSS_SELECTOR, self.SCREEN, timeout=15)
            or self.text_present("Analysis Results", timeout=15)
            or self.text_present("Periodontitis", timeout=10)
        )

    def has_severity_info(self) -> bool:
        return any(
            self.text_present(sev)
            for sev in ["Healthy", "Mild", "Moderate", "Severe"]
        )

    def has_risk_level(self) -> bool:
        return any(
            self.text_present(level)
            for level in ["Low Risk", "Moderate Risk", "High Risk"]
        )

    def has_confidence_score(self) -> bool:
        return self.text_present("confidence", timeout=5) or self.text_present("%")

    def has_recall_schedule(self) -> bool:
        return (
            self.text_present("Recall Schedule", timeout=5)
            or self.text_present("months", timeout=5)
        )

    def has_ai_breakdown(self) -> bool:
        return (
            self.text_present("AI Analysis", timeout=5)
            or self.text_present("CNN", timeout=5)
        )

    def has_patient_info(self) -> bool:
        return (
            self.text_present("Patient", timeout=5)
            and self.text_present("Age", timeout=5)
        )

    def has_recommendations(self) -> bool:
        return self.text_present("Recommendations", timeout=5)

    def has_back_button(self) -> bool:
        return (
            self.text_present("Back to Dashboard", timeout=5)
            or self.text_present("Back", timeout=5)
        )

    def click_back_to_dashboard(self) -> None:
        btn = self.find_by_text("Back to Dashboard") or self.find_by_text("Back")
        if btn:
            self.js_click(btn)
        time.sleep(1.5)

    def get_severity(self) -> str:
        for sev in ["Severe", "Moderate", "Mild", "Healthy"]:
            if self.text_present(sev, timeout=3):
                return sev
        return ""

    def get_risk_level(self) -> str:
        for level in ["High", "Moderate", "Low"]:
            if self.text_present(f"{level} Risk", timeout=3):
                return level
        return ""
