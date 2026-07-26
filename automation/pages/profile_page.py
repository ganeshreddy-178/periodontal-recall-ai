"""
automation/pages/profile_page.py
Profile Page Object.
"""

from __future__ import annotations

import time
import logging

from selenium.webdriver.common.by import By

from automation.pages.base_page import BasePage
from automation.config.settings import FL

logger = logging.getLogger(__name__)


class ProfilePage(BasePage):

    SCREEN        = FL["profile_screen"]
    LOGOUT_BUTTON = FL["profile_logout_button"]

    # ── Navigation ────────────────────────────────────────────────────────────

    def navigate(self) -> None:
        nav = self.find_by_text("Profile")
        if nav:
            self.js_click(nav)
        time.sleep(1.5)

    # ── Actions ───────────────────────────────────────────────────────────────

    def click_logout(self) -> None:
        self.flutter_click("profile_logout_button") or \
            self.click(By.CSS_SELECTOR, self.LOGOUT_BUTTON)
        time.sleep(1)

    def confirm_logout(self) -> None:
        btn = self.find_by_text("Logout")
        if btn:
            self.js_click(btn)
        time.sleep(2)

    def cancel_logout(self) -> None:
        btn = self.find_by_text("Cancel")
        if btn:
            self.js_click(btn)
        time.sleep(0.5)

    def click_edit_profile(self) -> None:
        btn = self.find_by_text("Edit Profile")
        if btn:
            self.js_click(btn)
        time.sleep(0.5)

    def click_change_password(self) -> None:
        btn = self.find_by_text("Change Password")
        if btn:
            self.js_click(btn)
        time.sleep(0.5)

    def click_settings(self) -> None:
        btn = self.find_by_aria_label("Settings") or self.find_by_text("Settings")
        if btn:
            self.js_click(btn)
        time.sleep(0.5)

    # ── Verification ──────────────────────────────────────────────────────────

    def is_profile_page(self) -> bool:
        return (
            self.is_visible(By.CSS_SELECTOR, self.SCREEN, timeout=15)
            or self.text_present("Profile", timeout=10)
        )

    def is_logout_button_present(self) -> bool:
        return (
            self.element_exists(self.LOGOUT_BUTTON)
            or self.text_present("Logout", timeout=5)
        )

    def has_user_info(self) -> bool:
        return (
            self.text_present("Email", timeout=5)
            or self.text_present("Role", timeout=5)
        )

    def has_permissions_card(self) -> bool:
        return self.text_present("Permissions", timeout=5)

    def has_actions_card(self) -> bool:
        return (
            self.text_present("Edit Profile", timeout=5)
            or self.text_present("Change Password", timeout=5)
        )

    def is_logout_dialog_present(self) -> bool:
        return (
            self.text_present("Are you sure you want to logout", timeout=5)
            or self.text_present("Logout", timeout=5)
        )

    def get_displayed_role(self) -> str:
        for role in ["Admin", "Dentist", "Staff"]:
            if self.text_present(role, timeout=3):
                return role
        return ""

    def get_displayed_email(self) -> str:
        try:
            el = self.find_by_aria_label("Email")
            return el.text if el else ""
        except Exception:
            return ""

    def is_admin_panel_accessible(self) -> bool:
        return self.text_present("Admin", timeout=5)
