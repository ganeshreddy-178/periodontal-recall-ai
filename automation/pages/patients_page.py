"""
automation/pages/patients_page.py
Patients Page Object for Periodontal Recall AI Flutter Web.
"""

from __future__ import annotations

import time
import logging

from selenium.webdriver.common.by import By

from automation.pages.base_page import BasePage

logger = logging.getLogger(__name__)


class PatientsPage(BasePage):
    """Page object representing the Patients list screen."""

    # ── Locators ──────────────────────────────────────────────────────────────
    PATIENTS_SCREEN = '[flt-semantics-identifier="patients_screen"]'
    SEARCH_FIELD    = '[flt-semantics-identifier="patients_search"]'
    ADD_FAB         = '[flt-semantics-identifier="patients_add_fab"]'
    PATIENT_LIST    = '[flt-semantics-identifier="patients_list"]'
    PATIENT_CARD    = '[flt-semantics-identifier^="patient_card_"]'
    NO_PATIENTS_MSG = '[flt-semantics-identifier="no_patients_message"]'

    # ── Navigation ────────────────────────────────────────────────────────────

    def navigate(self) -> None:
        """Click the Patients tab in the bottom navigation bar."""
        nav = self.find_by_text("Patients")
        if nav:
            self.js_click(nav)
        time.sleep(2)

    # ── Actions ───────────────────────────────────────────────────────────────

    def search_patient(self, query: str) -> None:
        """Type *query* into the search box and wait for results."""
        if not self.flutter_type("patients_search", query):
            inputs = self.find_elements(By.CSS_SELECTOR, 'input[type="search"], input[type="text"]')
            if inputs:
                from automation.utils.wait_utils import safe_send_keys
                safe_send_keys(inputs[0], query)
        time.sleep(1.5)

    def clear_search(self) -> None:
        el = self.flutter_find("patients_search")
        if el:
            el.clear()
        time.sleep(1)

    def click_add_patient(self) -> None:
        """Click the floating action button to add a new patient."""
        if not self.flutter_click("patients_add_fab"):
            btn = self.find_by_text("Add Patient") or self.find_by_text("+")
            if btn:
                self.js_click(btn)
        time.sleep(1)

    def click_first_patient(self) -> None:
        """Click the first visible patient card."""
        cards = self.find_elements(By.CSS_SELECTOR, '[flt-semantics-identifier^="patient_card_"]')
        if cards:
            self.js_click(cards[0])
            time.sleep(1.5)
            return
        # Fallback: click any flt-semantics element with content
        items = self.find_elements(By.CSS_SELECTOR, "flt-semantics[aria-label]")
        for item in items:
            try:
                label = item.get_attribute("aria-label") or ""
                if label.strip() and "patient" in label.lower():
                    self.js_click(item)
                    time.sleep(1.5)
                    return
            except Exception:
                pass

    def fill_patient_form(self, data: dict) -> None:
        """Fill out the patient creation/edit form."""
        fields = {
            "first_name":    "patient_first_name_field",
            "last_name":     "patient_last_name_field",
            "email":         "patient_email_field",
            "phone":         "patient_phone_field",
            "date_of_birth": "patient_dob_field",
        }
        for key, identifier in fields.items():
            if data.get(key):
                self.flutter_type(identifier, str(data[key]))
        time.sleep(0.5)

    def submit_patient_form(self) -> None:
        btn = (
            self.flutter_find("patient_save_button")
            or self.find_by_text("Save")
            or self.find_by_text("Create")
            or self.find_by_text("Submit")
        )
        if btn:
            self.js_click(btn)
        time.sleep(2)

    def click_patient_actions_menu(self) -> None:
        menu = self.find_by_aria_label("More options") or self.find_by_text("⋮")
        if menu:
            self.js_click(menu)
        time.sleep(0.5)

    def confirm_delete(self) -> None:
        btn = self.find_by_text("Delete") or self.find_by_text("Confirm")
        if btn:
            self.js_click(btn)
        time.sleep(1.5)

    def cancel_delete(self) -> None:
        btn = self.find_by_text("Cancel")
        if btn:
            self.js_click(btn)
        time.sleep(0.5)

    # ── Verification ──────────────────────────────────────────────────────────

    def is_patients_page(self) -> bool:
        return (
            self.is_visible(By.CSS_SELECTOR, self.PATIENTS_SCREEN, timeout=15)
            or self.text_present("Patients", timeout=10)
        )

    def is_search_present(self) -> bool:
        return (
            self.element_exists(self.SEARCH_FIELD)
            or self.text_present("Search", timeout=5)
        )

    def is_add_button_present(self) -> bool:
        return (
            self.element_exists(self.ADD_FAB)
            or self.text_present("Add Patient", timeout=5)
        )

    def get_patient_count(self) -> int:
        """Return the number of visible patient cards."""
        cards = self.find_elements(By.CSS_SELECTOR, '[flt-semantics-identifier^="patient_card_"]')
        if cards:
            return len(cards)
        # Fallback: count semantics elements labelled with "patient"
        items = self.find_elements(By.CSS_SELECTOR, "flt-semantics[aria-label]")
        return len([
            i for i in items
            if "patient" in (i.get_attribute("aria-label") or "").lower()
        ])

    def is_patient_visible(self, name: str) -> bool:
        return self.text_present(name, timeout=5)

    def no_patients_message(self) -> bool:
        return (
            self.element_exists(self.NO_PATIENTS_MSG)
            or self.text_present("No patients found", timeout=5)
        )

    def is_delete_dialog_present(self) -> bool:
        return (
            self.text_present("Delete Patient", timeout=5)
            or self.text_present("cannot be undone", timeout=5)
            or self.text_present("Are you sure", timeout=5)
        )
