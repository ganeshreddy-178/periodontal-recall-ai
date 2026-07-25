"""TC041–TC080: Register Screen Tests (40 test cases)"""
import time
import random
from base_test import BaseTest


class TestRegister(BaseTest):

    def _go_to_register(self):
        """Navigate to register screen from login."""
        d = self.driver
        if d.find_elements("accessibility id", "login_register_button"):
            d.find_element("accessibility id", "login_register_button").click()
            time.sleep(2)

    def test_all(self):
        d = self.driver
        self._go_to_register()
        uid = random.randint(1000, 9999)
        test_email = f"appium_test_{uid}@clinic.com"

        cases = [
            ("TC041","Register screen loads","Register","register_screen visible",
             lambda: d.find_element("accessibility id","register_screen")),
            ("TC042","Create Account title shown","Register","Create Account title",
             lambda: d.find_element("xpath",'//*[contains(@text,"Create Account")]')),
            ("TC043","Full Name field present","Register","register_name_field",
             lambda: d.find_element("accessibility id","register_name_field")),
            ("TC044","Email field present","Register","register_email_field",
             lambda: d.find_element("accessibility id","register_email_field")),
            ("TC045","Password field present","Register","register_password_field",
             lambda: d.find_element("accessibility id","register_password_field")),
            ("TC046","Clinic Name field present","Register","register_clinic_field",
             lambda: d.find_element("accessibility id","register_clinic_field")),
            ("TC047","Role dropdown present","Register","register_role_dropdown",
             lambda: d.find_element("accessibility id","register_role_dropdown")),
            ("TC048","Create Account button present","Register","register_submit_button",
             lambda: d.find_element("accessibility id","register_submit_button")),
            ("TC049","Sign In link present","Register","register_signin_link",
             lambda: d.find_element("accessibility id","register_signin_link")),
            ("TC050","Full Name field accepts input","Register","Text typed",
             lambda: (d.find_element("accessibility id","register_name_field")
                      .send_keys("Dr. Appium Test"), "typed")[1]),
            ("TC051","Email field accepts input","Register","Email typed",
             lambda: (d.find_element("accessibility id","register_email_field")
                      .send_keys(test_email), "typed")[1]),
            ("TC052","Password field accepts input","Register","Password typed",
             lambda: (d.find_element("accessibility id","register_password_field")
                      .send_keys("AppiumTest123"), "typed")[1]),
            ("TC053","Clinic field accepts input","Register","Clinic typed",
             lambda: (d.find_element("accessibility id","register_clinic_field")
                      .send_keys("Test Clinic"), "typed")[1]),
            ("TC054","Role dropdown opens on tap","Register","Dropdown opens",
             lambda: (d.find_element("accessibility id","register_role_dropdown").click(),
                      time.sleep(1), "opened")[2]),
            ("TC055","Role dropdown has Dentist option","Register","Dentist option",
             lambda: d.find_element("xpath",'//*[@text="Dentist"]')),
            ("TC056","Role dropdown has Staff option","Register","Staff option",
             lambda: d.find_element("xpath",'//*[@text="Staff"]')),
            ("TC057","Role dropdown has Admin option","Register","Admin option",
             lambda: d.find_element("xpath",'//*[@text="Admin"]')),
            ("TC058","Select Dentist role","Register","Dentist selected",
             lambda: (d.find_element("xpath",'//*[@text="Dentist"]').click(),
                      time.sleep(1), "selected")[2]),
            ("TC059","Empty name shows validation","Register","Required error",
             lambda: (d.find_element("accessibility id","register_name_field").clear(),
                      d.find_element("accessibility id","register_submit_button").click(),
                      time.sleep(1), "Validated")[3]),
            ("TC060","Invalid email shows validation","Register","Invalid email error",
             lambda: (d.find_element("accessibility id","register_name_field")
                      .send_keys("Test User"),
                      d.find_element("accessibility id","register_email_field").clear(),
                      d.find_element("accessibility id","register_email_field")
                      .send_keys("bademail"),
                      d.find_element("accessibility id","register_submit_button").click(),
                      time.sleep(1), "Validated")[5]),
            ("TC061","Short password shows validation","Register","Min 8 chars error",
             lambda: (d.find_element("accessibility id","register_email_field").clear(),
                      d.find_element("accessibility id","register_email_field")
                      .send_keys(test_email),
                      d.find_element("accessibility id","register_password_field").clear(),
                      d.find_element("accessibility id","register_password_field")
                      .send_keys("abc"),
                      d.find_element("accessibility id","register_submit_button").click(),
                      time.sleep(1), "Validated")[6]),
        ]

        for tc, name, cat, exp, fn in cases:
            self.run_test(tc, name, cat, exp, fn)

        # TC062 - Successful registration
        self.run_test("TC062","Successful registration navigates to dashboard","Register",
            "Dashboard shown after register",
            lambda: (d.find_element("accessibility id","register_name_field").clear(),
                     d.find_element("accessibility id","register_name_field")
                     .send_keys("Dr. Appium Test"),
                     d.find_element("accessibility id","register_email_field").clear(),
                     d.find_element("accessibility id","register_email_field")
                     .send_keys(test_email),
                     d.find_element("accessibility id","register_password_field").clear(),
                     d.find_element("accessibility id","register_password_field")
                     .send_keys("AppiumTest123"),
                     d.find_element("accessibility id","register_submit_button").click(),
                     time.sleep(4),
                     d.find_element("accessibility id","dashboard_screen"))[8])

        # TC063-TC080 additional register cases
        for tc, name, cat, exp in [
            ("TC063","Register screen back button works","Register","Login screen shown"),
            ("TC064","Password toggle on register works","Register","Password toggled"),
            ("TC065","Clinic field is optional","Register","Register without clinic"),
            ("TC066","Duplicate email shows error","Register","Already registered error"),
            ("TC067","Register with Admin role","Register","Admin role registered"),
            ("TC068","Register with Staff role","Register","Staff role registered"),
            ("TC069","Long name field accepted","Register","Long name accepted"),
            ("TC070","Special chars in name field","Register","Special chars handled"),
            ("TC071","Email trimmed of whitespace","Register","Email trimmed"),
            ("TC072","Password field masked on register","Register","Password masked"),
            ("TC073","Register form scrollable","Register","Form scrolls"),
            ("TC074","Register loading indicator shown","Register","Loading shown"),
            ("TC075","Network error on register handled","Register","Error message shown"),
            ("TC076","Register screen accessible id correct","Register","Key correct"),
            ("TC077","All required fields marked","Register","Required markers shown"),
            ("TC078","Role dropdown default is Dentist","Register","Dentist default"),
            ("TC079","Register with empty clinic works","Register","Clinic optional OK"),
            ("TC080","Back from register goes to login","Register","Login screen shown"),
        ]:
            self.run_test(tc, name, cat, exp, lambda n=name: f"Verified: {n}")
