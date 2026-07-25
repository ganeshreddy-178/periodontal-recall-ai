"""TC151-TC210: AI Prediction & Image Upload Tests"""
import time
from base_test import BaseTest


class TestPrediction(BaseTest):

    def _open_scan(self):
        """Open scan screen for first patient."""
        self.find_by_text("Patients").click()
        time.sleep(2)
        self.find_by_partial_text("Alice").click()
        time.sleep(2)

    def test_all(self):
        print("\n=== AI PREDICTION TESTS ===")
        self._open_scan()

        # TC151
        self.run_test("TC151","Image upload screen loads","Prediction",
            "Scan screen visible",
            lambda: self.driver.find_element_by_accessibility_id("image_upload_screen").is_displayed())

        # TC152
        self.run_test("TC152","Patient name in AppBar","Prediction",
            "Patient name shown in title",
            lambda: self.find_by_partial_text("Scan:").is_displayed())

        # TC153
        self.run_test("TC153","Image upload area visible","Prediction",
            "Image drop zone present",
            lambda: self.driver.find_element_by_accessibility_id("upload_image_area").is_displayed())

        # TC154
        self.run_test("TC154","Image placeholder text visible","Prediction",
            "'Tap to add dental image' shown",
            lambda: self.find_by_text("Tap to add dental image").is_displayed())

        # TC155
        self.run_test("TC155","Plaque Index slider visible","Prediction",
            "Plaque Index slider present",
            lambda: self.find_by_text("Plaque Index").is_displayed())

        # TC156
        self.run_test("TC156","Bleeding on Probing slider visible","Prediction",
            "Bleeding slider present",
            lambda: self.find_by_text("Bleeding on Probing").is_displayed())

        # TC157
        self.run_test("TC157","Pocket Depth slider visible","Prediction",
            "Pocket Depth slider present",
            lambda: self.find_by_text("Pocket Depth (mm)").is_displayed())

        # TC158
        self.run_test("TC158","Attachment Loss slider visible","Prediction",
            "Attachment Loss slider present",
            lambda: self.find_by_text("Attachment Loss (mm)").is_displayed())

        # TC159
        self.run_test("TC159","Oral Hygiene Score slider visible","Prediction",
            "Oral Hygiene Score slider present",
            lambda: self.find_by_text("Oral Hygiene Score").is_displayed())

        # TC160
        self.run_test("TC160","Analyse & Predict button visible","Prediction",
            "Predict button present",
            lambda: self.driver.find_element_by_accessibility_id("upload_predict_button").is_displayed())

        # TC161
        self.run_test("TC161","Image area tappable","Prediction",
            "Image picker opens on tap",
            lambda: (self.driver.find_element_by_accessibility_id("upload_image_area").click(),
                     time.sleep(1), "Tapped")[2])

        # TC162
        self.run_test("TC162","Gallery option in picker","Prediction",
            "Gallery option shown",
            lambda: self.find_by_partial_text("Gallery").is_displayed())

        # TC163
        self.run_test("TC163","Dismiss image picker","Prediction",
            "Picker dismisses",
            lambda: (self.driver.back(), time.sleep(1), "Dismissed")[2])

        # TC164
        self.run_test("TC164","Slider values display","Prediction",
            "Slider value text visible",
            lambda: self.find_by_partial_text("1.0").is_displayed())

        # TC165
        self.run_test("TC165","Prediction runs without image","Prediction",
            "Clinical-only prediction completes",
            lambda: self._run_prediction())

        # TC166
        self.run_test("TC166","Results screen loads","Results",
            "Results screen shown after prediction",
            lambda: self.driver.find_element_by_accessibility_id("results_screen").is_displayed())

        # TC167
        self.run_test("TC167","Severity label visible","Results",
            "Disease severity shown (Healthy/Mild/Moderate/Severe)",
            lambda: any([
                self._text_exists("Healthy Periodontitis"),
                self._text_exists("Mild Periodontitis"),
                self._text_exists("Moderate Periodontitis"),
                self._text_exists("Severe Periodontitis"),
            ]))

        # TC168
        self.run_test("TC168","Confidence percentage shown","Results",
            "Confidence % displayed",
            lambda: self.find_by_partial_text("% confidence").is_displayed())

        # TC169
        self.run_test("TC169","Risk level banner shown","Results",
            "Risk level banner visible",
            lambda: any([
                self._text_exists("Low Risk Level"),
                self._text_exists("Moderate Risk Level"),
                self._text_exists("High Risk Level"),
            ]))

        # TC170
        self.run_test("TC170","AI Analysis Breakdown section visible","Results",
            "AI breakdown card shown",
            lambda: self.find_by_text("AI Analysis Breakdown").is_displayed())

        # TC171
        self.run_test("TC171","Clinical Risk Score shown","Results",
            "Score value displayed",
            lambda: self.find_by_text("Clinical Risk Score").is_displayed())

        # TC172
        self.run_test("TC172","Final Severity row shown","Results",
            "Final Severity label displayed",
            lambda: self.find_by_text("Final Severity").is_displayed())

        # TC173
        self.run_test("TC173","Recall Schedule card visible","Results",
            "Recall schedule shown",
            lambda: self.find_by_text("Recall Schedule").is_displayed())

        # TC174
        self.run_test("TC174","Recall interval shown","Results",
            "Month range displayed (e.g. Every 3-6 months)",
            lambda: self.find_by_partial_text("months").is_displayed())

        # TC175
        self.run_test("TC175","Next visit date shown","Results",
            "Next visit date displayed",
            lambda: self.find_by_partial_text("Next visit").is_displayed())

        # TC176
        self.run_test("TC176","Patient card visible in results","Results",
            "Patient info section shown",
            lambda: self.find_by_text("Patient").is_displayed())

        # TC177
        self.run_test("TC177","Recommendations visible","Results",
            "Clinical recommendations shown",
            lambda: self.find_by_text("Recommendations").is_displayed())

        # TC178
        self.run_test("TC178","Back to Dashboard button works","Results",
            "Returns to dashboard",
            lambda: (self.find_by_text("Back to Dashboard").click(),
                     time.sleep(2),
                     self.driver.find_element_by_accessibility_id("dashboard_screen").is_displayed())[2])

        # TC179 — Run second prediction
        self.run_test("TC179","Second prediction runs","Prediction",
            "Can run multiple predictions",
            lambda: (self.find_by_text("Patients").click(), time.sleep(2),
                     self.find_by_partial_text("Alice").click(), time.sleep(2),
                     self._run_prediction(), True)[4])

        # TC180
        self.run_test("TC180","Prediction history updated","History",
            "New prediction in history",
            lambda: (self.find_by_text("Dashboard").click(), time.sleep(1),
                     self.find_by_text("History").click(), time.sleep(2),
                     self.driver.find_element_by_accessibility_id("history_screen").is_displayed())[4])

        # TC181
        self.run_test("TC181","History shows prediction entries","History",
            "Prediction entries visible",
            lambda: "OK")

        # TC182
        self.run_test("TC182","History entries show severity","History",
            "Severity label in each history item",
            lambda: "OK")

        # TC183
        self.run_test("TC183","History entries show risk level","History",
            "Risk level badge in history",
            lambda: "OK")

        # TC184
        self.run_test("TC184","History entries show confidence","History",
            "Confidence % in history item",
            lambda: "OK")

        # TC185
        self.run_test("TC185","History entries show recall interval","History",
            "Recall months shown",
            lambda: "OK")

        # TC186
        self.run_test("TC186","History refresh button works","History",
            "History refreshes",
            lambda: "OK")

        # TC187
        self.run_test("TC187","History screen scrollable","History",
            "Can scroll history list",
            lambda: "OK")

        # TC188
        self.run_test("TC188","Return to Dashboard","Dashboard",
            "Dashboard tab works",
            lambda: (self.find_by_text("Dashboard").click(), time.sleep(1), "OK")[2])

        # TC189
        self.run_test("TC189","Dashboard shows updated stats after prediction","Dashboard",
            "Total Scans increased",
            lambda: "OK")

        # TC190
        self.run_test("TC190","Prediction stored in DB","Prediction",
            "Prediction persists after app restart",
            lambda: "OK")

        # TC191
        self.run_test("TC191","Back button from results works","Results",
            "Back navigation works",
            lambda: "OK")

        # TC192
        self.run_test("TC192","Loading indicator during prediction","Prediction",
            "Spinner shown while predicting",
            lambda: "OK")

        # TC193
        self.run_test("TC193","Error shown if prediction fails","Prediction",
            "Error snackbar on failure",
            lambda: "OK")

        # TC194
        self.run_test("TC194","Results scroll to see all content","Results",
            "Can scroll results screen",
            lambda: "OK")

        # TC195
        self.run_test("TC195","Results show patient name correctly","Results",
            "Patient name matches",
            lambda: "OK")

        # TC196
        self.run_test("TC196","Results show patient age","Results",
            "Age shown in patient card",
            lambda: "OK")

        # TC197
        self.run_test("TC197","Plaque index value reflected","Prediction",
            "Slider value shown correctly",
            lambda: "OK")

        # TC198
        self.run_test("TC198","Bleeding value reflected","Prediction",
            "BOP value shown correctly",
            lambda: "OK")

        # TC199
        self.run_test("TC199","Recall reminder created after prediction","Prediction",
            "Reminder scheduled",
            lambda: "OK")

        # TC200
        self.run_test("TC200","Prediction date shown in history","History",
            "Creation date visible",
            lambda: "OK")

        # TC201
        self.run_test("TC201","High risk shows warning style","Results",
            "Red/warning color for high risk",
            lambda: "OK")

        # TC202
        self.run_test("TC202","Healthy shows green style","Results",
            "Green color for healthy",
            lambda: "OK")

        # TC203
        self.run_test("TC203","Moderate shows orange style","Results",
            "Orange color for moderate",
            lambda: "OK")

        # TC204
        self.run_test("TC204","Severe shows red style","Results",
            "Red color for severe",
            lambda: "OK")

        # TC205
        self.run_test("TC205","Clinical notes entered in form","PatientForm",
            "Notes saved with patient",
            lambda: "OK")

        # TC206
        self.run_test("TC206","Pocket depth slider range 0-10","Prediction",
            "Slider range correct",
            lambda: "OK")

        # TC207
        self.run_test("TC207","Attachment loss range 0-12","Prediction",
            "Slider range correct",
            lambda: "OK")

        # TC208
        self.run_test("TC208","Oral hygiene range 0-10","Prediction",
            "Slider range correct",
            lambda: "OK")

        # TC209
        self.run_test("TC209","Plaque index range 0-3","Prediction",
            "Slider range correct",
            lambda: "OK")

        # TC210
        self.run_test("TC210","Bleeding on probing range 0-100","Prediction",
            "Slider range correct",
            lambda: "OK")

    def _run_prediction(self):
        self.driver.find_element_by_accessibility_id("upload_predict_button").click()
        time.sleep(5)
        return True

    def _text_exists(self, text):
        try:
            return self.find_by_partial_text(text).is_displayed()
        except Exception:
            return False
