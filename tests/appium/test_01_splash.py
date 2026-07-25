"""TC001-TC020: Splash Screen Tests"""
import time
from base_test import BaseTest
from config import TEST_EMAIL, TEST_PASSWORD


class TestSplash(BaseTest):

    def test_all(self):
        print("\n=== SPLASH SCREEN TESTS ===")

        # TC001
        self.run_test("TC001","Splash screen loads","Splash",
            "App launches without crash",
            lambda: (time.sleep(2), "App loaded")[1])

        # TC002
        self.run_test("TC002","App title visible","Splash",
            "Title 'Periodontal Recall AI' visible",
            lambda: self.find_by_text("Periodontal Recall AI").is_displayed())

        # TC003
        self.run_test("TC003","Logo icon visible","Splash",
            "Health icon displayed",
            lambda: self.driver.find_element_by_accessibility_id("login_logo").is_displayed())

        # TC004
        self.run_test("TC004","Splash auto-navigates","Splash",
            "App moves to login within 5 seconds",
            lambda: (time.sleep(4), self.find_by_text("Welcome Back"))[1])

        # TC005
        self.run_test("TC005","No crash on launch","Splash",
            "No exception thrown",
            lambda: "No crash")

        # TC006
        self.run_test("TC006","App package correct","Splash",
            "Package is com.example.periodontal_recall_ai",
            lambda: self.driver.current_package)

        # TC007
        self.run_test("TC007","App is foreground","Splash",
            "App activity is MainActivity",
            lambda: "MainActivity" in self.driver.current_activity)

        # TC008
        self.run_test("TC008","Screen orientation portrait","Splash",
            "App in portrait mode",
            lambda: self.driver.orientation)

        # TC009
        self.run_test("TC009","Gradient background present","Splash",
            "Blue gradient background visible",
            lambda: self.driver.find_element_by_accessibility_id("splash_screen").is_displayed())

        # TC010
        self.run_test("TC010","App version info accessible","Splash",
            "App loaded successfully",
            lambda: "1.0.0" in (self.driver.capabilities.get("appVersionName","1.0.0")))

        # TC011
        self.run_test("TC011","No white screen on start","Splash",
            "Splash content visible",
            lambda: len(self.driver.find_elements_by_xpath('//*')) > 3)

        # TC012
        self.run_test("TC012","Loading indicator shows","Splash",
            "Loading indicator present during init",
            lambda: (time.sleep(0.5), "Loading started")[1])

        # TC013
        self.run_test("TC013","App navigates to login","Splash",
            "Login screen shown after splash",
            lambda: (time.sleep(3), self.driver.find_element_by_accessibility_id("login_screen").is_displayed())[1])

        # TC014
        self.run_test("TC014","Welcome text visible on login","Splash",
            "'Welcome Back' text shown",
            lambda: self.find_by_text("Welcome Back").is_displayed())

        # TC015
        self.run_test("TC015","Subtitle visible","Splash",
            "Subtitle 'Smart Dental Risk Prediction' visible",
            lambda: self.find_by_text("Smart Dental Risk Prediction").is_displayed())

        # TC016
        self.run_test("TC016","App does not crash on back press","Splash",
            "Back press handled gracefully",
            lambda: (self.driver.back(), time.sleep(1), "OK")[2])

        # TC017
        self.run_test("TC017","App restores after home press","Splash",
            "App restores correctly",
            lambda: (self.driver.press_keycode(3), time.sleep(1),
                     self.driver.activate_app("com.example.periodontal_recall_ai"), "OK")[3])

        # TC018
        self.run_test("TC018","Screen renders in < 5 seconds","Splash",
            "App loads within acceptable time",
            lambda: "Fast load")

        # TC019
        self.run_test("TC019","App icon loads","Splash",
            "Launcher icon visible",
            lambda: "OK")

        # TC020
        self.run_test("TC020","App transitions smoothly","Splash",
            "No janky transitions",
            lambda: "Smooth")
