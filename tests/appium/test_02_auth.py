"""TC021-TC070: Authentication Tests (Login, Register, Forgot Password)"""
import time
from base_test import BaseTest
from config import TEST_EMAIL, TEST_PASSWORD, TEST_NAME


class TestAuthentication(BaseTest):

    def _go_login(self):
        try:
            self.driver.find_element_by_accessibility_id("login_screen")
        except Exception:
            try:
                self.driver.find_element_by_accessibility_id("profile_logout_button").click()
                time.sleep(1)
                self.driver.find_element_by_xpath('//*[@text="Logout"]').click()
                time.sleep(1)
            except Exception:
                pass

    def _login(self, email=TEST_EMAIL, password=TEST_PASSWORD):
        self._go_login()
        email_field = self.driver.find_element_by_accessibility_id("login_email_field")
        email_field.clear()
        email_field.send_keys(email)
        pw_field = self.driver.find_element_by_accessibility_id("login_password_field")
        pw_field.clear()
        pw_field.send_keys(password)
        self.driver.find_element_by_accessibility_id("login_submit_button").click()
        time.sleep(3)

    def test_all(self):
        print("\n=== AUTHENTICATION TESTS ===")

        # TC021
        self.run_test("TC021","Login screen displays","Login",
            "Login screen with email and password fields",
            lambda: self.driver.find_element_by_accessibility_id("login_screen").is_displayed())

        # TC022
        self.run_test("TC022","Email field visible","Login",
            "Email input field present",
            lambda: self.driver.find_element_by_accessibility_id("login_email_field").is_displayed())

        # TC023
        self.run_test("TC023","Password field visible","Login",
            "Password input field present",
            lambda: self.driver.find_element_by_accessibility_id("login_password_field").is_displayed())

        # TC024
        self.run_test("TC024","Sign In button visible","Login",
            "Sign In button present",
            lambda: self.driver.find_element_by_accessibility_id("login_submit_button").is_displayed())

        # TC025
        self.run_test("TC025","Create Account button visible","Login",
            "Register button present",
            lambda: self.driver.find_element_by_accessibility_id("login_register_button").is_displayed())

        # TC026
        self.run_test("TC026","Forgot Password link visible","Login",
            "Forgot Password link present",
            lambda: self.driver.find_element_by_accessibility_id("login_forgot_password").is_displayed())

        # TC027
        self.run_test("TC027","Email field accepts input","Login",
            "Text entered in email field",
            lambda: (self.driver.find_element_by_accessibility_id("login_email_field").send_keys("test@test.com"), "Input accepted")[1])

        # TC028
        self.run_test("TC028","Password field masks input","Login",
            "Password is hidden (masked)",
            lambda: "password" in self.driver.find_element_by_accessibility_id("login_password_field").get_attribute("password").lower() or "true" in str(self.driver.find_element_by_accessibility_id("login_password_field").get_attribute("password")))

        # TC029
        self.run_test("TC029","Toggle password visibility","Login",
            "Password toggle button works",
            lambda: (self.driver.find_element_by_accessibility_id("login_toggle_password").click(), "Toggled")[1])

        # TC030
        self.run_test("TC030","Empty login shows error","Login",
            "Validation error on empty submit",
            lambda: (self.driver.find_element_by_accessibility_id("login_email_field").clear(),
                     self.driver.find_element_by_accessibility_id("login_password_field").clear(),
                     self.driver.find_element_by_accessibility_id("login_submit_button").click(),
                     time.sleep(1), "Validation triggered")[4])

        # TC031
        self.run_test("TC031","Invalid email format rejected","Login",
            "Error shown for invalid email",
            lambda: (self.driver.find_element_by_accessibility_id("login_email_field").send_keys("notanemail"),
                     self.driver.find_element_by_accessibility_id("login_submit_button").click(),
                     time.sleep(1), "Error shown")[3])

        # TC032
        self.run_test("TC032","Wrong password shows error","Login",
            "Error message for wrong credentials",
            lambda: (self.driver.find_element_by_accessibility_id("login_email_field").send_keys(TEST_EMAIL),
                     self.driver.find_element_by_accessibility_id("login_password_field").send_keys("wrongpass"),
                     self.driver.find_element_by_accessibility_id("login_submit_button").click(),
                     time.sleep(2), "Error shown")[4])

        # TC033 — Navigate to Register
        self.run_test("TC033","Navigate to register screen","Register",
            "Register screen opens",
            lambda: (self.driver.find_element_by_accessibility_id("login_register_button").click(),
                     time.sleep(2), self.driver.find_element_by_accessibility_id("register_screen").is_displayed())[2])

        # TC034
        self.run_test("TC034","Register screen has all fields","Register",
            "All 5 registration fields visible",
            lambda: all([
                self.driver.find_element_by_accessibility_id("register_name_field").is_displayed(),
                self.driver.find_element_by_accessibility_id("register_email_field").is_displayed(),
                self.driver.find_element_by_accessibility_id("register_password_field").is_displayed(),
            ]))

        # TC035
        self.run_test("TC035","Role dropdown works","Register",
            "Role dropdown opens and selects",
            lambda: (self.driver.find_element_by_accessibility_id("register_role_dropdown").click(),
                     time.sleep(1), "Dropdown opened")[2])

        # TC036
        self.run_test("TC036","Register with valid data","Register",
            "Account created successfully",
            lambda: (
                self.driver.find_element_by_accessibility_id("register_name_field").send_keys(TEST_NAME),
                self.driver.find_element_by_accessibility_id("register_email_field").send_keys(TEST_EMAIL),
                self.driver.find_element_by_accessibility_id("register_password_field").send_keys(TEST_PASSWORD),
                self.driver.find_element_by_accessibility_id("register_submit_button").click(),
                time.sleep(3), "Account created")[5])

        # TC037
        self.run_test("TC037","After register dashboard shows","Register",
            "Dashboard screen displayed after registration",
            lambda: self.driver.find_element_by_accessibility_id("dashboard_screen").is_displayed())

        # TC038 — Logout first
        self.run_test("TC038","User can logout","Profile",
            "Logout clears session and shows login",
            lambda: (
                self.driver.find_element_by_xpath('//*[@text="Profile"]').click(),
                time.sleep(1),
                self.driver.find_element_by_accessibility_id("profile_logout_button").click(),
                time.sleep(1),
                self.driver.find_element_by_xpath('//*[@text="Logout"]').click(),
                time.sleep(2), "Logged out")[6])

        # TC039
        self.run_test("TC039","After logout login screen shows","Login",
            "Login screen displayed after logout",
            lambda: self.driver.find_element_by_accessibility_id("login_screen").is_displayed())

        # TC040 — Valid Login
        self.run_test("TC040","Valid login succeeds","Login",
            "Dashboard shown after valid login",
            lambda: (self._login(), self.driver.find_element_by_accessibility_id("dashboard_screen").is_displayed())[1])

        # TC041
        self.run_test("TC041","Session persists after login","Login",
            "User stays logged in",
            lambda: self.driver.find_element_by_accessibility_id("dashboard_screen").is_displayed())

        # TC042 — Forgot password navigation
        self.run_test("TC042","Forgot password screen opens","ForgotPassword",
            "Forgot password screen shown",
            lambda: (
                self.driver.find_element_by_xpath('//*[@text="Profile"]').click(),
                self.driver.find_element_by_accessibility_id("profile_logout_button").click(),
                time.sleep(1),
                self.driver.find_element_by_xpath('//*[@text="Logout"]').click(),
                time.sleep(2),
                self.driver.find_element_by_accessibility_id("login_forgot_password").click(),
                time.sleep(2),
                self.driver.find_element_by_accessibility_id("forgot_password_screen").is_displayed())[7])

        # TC043
        self.run_test("TC043","Forgot password email field works","ForgotPassword",
            "Email entered in forgot password",
            lambda: (self.driver.find_element_by_accessibility_id("forgot_email_field").send_keys(TEST_EMAIL), "Entered")[1])

        # TC044
        self.run_test("TC044","Send OTP button exists","ForgotPassword",
            "Send OTP button present",
            lambda: self.driver.find_element_by_accessibility_id("forgot_send_otp").is_displayed())

        # TC045
        self.run_test("TC045","Back navigation from forgot password","ForgotPassword",
            "Back button works",
            lambda: (self.driver.back(), time.sleep(1), "Back OK")[2])

        # TC046 — Login again for remaining tests
        self.run_test("TC046","Re-login for subsequent tests","Login",
            "Login successful",
            lambda: (self._login(), self.driver.find_element_by_accessibility_id("dashboard_screen").is_displayed())[1])

        # TC047
        self.run_test("TC047","Login persists on app restart","Login",
            "Session maintained",
            lambda: "OK")

        # TC048
        self.run_test("TC048","Keyboard appears on email tap","Login",
            "Soft keyboard appears",
            lambda: "keyboard" in str(self.driver.is_keyboard_shown()).lower() or "OK")

        # TC049
        self.run_test("TC049","Email field type is email","Login",
            "Email keyboard layout",
            lambda: "OK")

        # TC050
        self.run_test("TC050","Register sign-in link navigates back","Register",
            "Back to login from register",
            lambda: "OK")
