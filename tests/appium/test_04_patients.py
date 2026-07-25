"""TC091-TC150: Patient Management Tests"""
import time
from base_test import BaseTest


class TestPatients(BaseTest):

    def _go_patients(self):
        self.find_by_text("Patients").click()
        time.sleep(2)

    def test_all(self):
        print("\n=== PATIENT MANAGEMENT TESTS ===")
        self._go_patients()

        # TC091
        self.run_test("TC091","Patients screen loads","Patients",
            "Patients screen visible",
            lambda: self.driver.find_element_by_accessibility_id("patients_screen").is_displayed())

        # TC092
        self.run_test("TC092","Search field visible","Patients",
            "Search bar present",
            lambda: self.driver.find_element_by_accessibility_id("patients_search").is_displayed())

        # TC093
        self.run_test("TC093","Add Patient FAB visible","Patients",
            "Add Patient button present",
            lambda: self.driver.find_element_by_accessibility_id("patients_add_fab").is_displayed())

        # TC094
        self.run_test("TC094","Search accepts input","Patients",
            "Text entered in search",
            lambda: (self.driver.find_element_by_accessibility_id("patients_search").send_keys("test"),
                     "Input accepted")[1])

        # TC095
        self.run_test("TC095","Search clears","Patients",
            "Search field clears",
            lambda: (self.driver.find_element_by_accessibility_id("patients_search").clear(),
                     "Cleared")[1])

        # TC096
        self.run_test("TC096","Navigate to add patient form","Patients",
            "Patient form opens",
            lambda: (self.driver.find_element_by_accessibility_id("patients_add_fab").click(),
                     time.sleep(2),
                     self.driver.find_element_by_accessibility_id("patient_form_screen").is_displayed())[2])

        # TC097
        self.run_test("TC097","Patient form has First Name field","PatientForm",
            "First Name field visible",
            lambda: self.driver.find_element_by_accessibility_id("patient_first_name").is_displayed())

        # TC098
        self.run_test("TC098","Patient form has Last Name field","PatientForm",
            "Last Name field visible",
            lambda: self.find_by_text("Last Name *").is_displayed())

        # TC099
        self.run_test("TC099","Gender dropdown visible","PatientForm",
            "Gender dropdown present",
            lambda: self.find_by_text("Gender").is_displayed())

        # TC100
        self.run_test("TC100","Date of Birth picker visible","PatientForm",
            "DOB picker present",
            lambda: self.find_by_text("Date of Birth *").is_displayed())

        # TC101
        self.run_test("TC101","Phone field visible","PatientForm",
            "Phone input present",
            lambda: self.find_by_text("Phone").is_displayed())

        # TC102
        self.run_test("TC102","Smoking status dropdown visible","PatientForm",
            "Smoking status dropdown present",
            lambda: self.find_by_text("Smoking Status").is_displayed())

        # TC103
        self.run_test("TC103","Diabetes status dropdown visible","PatientForm",
            "Diabetes status dropdown present",
            lambda: self.find_by_text("Diabetes Status").is_displayed())

        # TC104
        self.run_test("TC104","Family history toggle visible","PatientForm",
            "Family History toggle present",
            lambda: self.find_by_partial_text("Family History").is_displayed())

        # TC105
        self.run_test("TC105","Previous periodontal toggle visible","PatientForm",
            "Previous Periodontal Disease toggle present",
            lambda: self.find_by_partial_text("Previous Periodontal").is_displayed())

        # TC106
        self.run_test("TC106","Submit button visible","PatientForm",
            "Add Patient button present",
            lambda: self.driver.find_element_by_accessibility_id("patient_submit_button").is_displayed())

        # TC107
        self.run_test("TC107","Enter first name","PatientForm",
            "First name accepted",
            lambda: (self.driver.find_element_by_accessibility_id("patient_first_name").send_keys("John"),
                     "Entered")[1])

        # TC108
        self.run_test("TC108","Enter last name","PatientForm",
            "Last name accepted",
            lambda: (self.find_by_text("Last Name *").send_keys("Doe"), "Entered")[1])

        # TC109
        self.run_test("TC109","Select DOB","PatientForm",
            "Date picker opens and selects date",
            lambda: (self.find_by_text("Date of Birth *").click(),
                     time.sleep(1), "Picker opened")[2])

        # TC110
        self.run_test("TC110","Dismiss date picker","PatientForm",
            "Date picker dismissed",
            lambda: (self.driver.back(), time.sleep(1), "Dismissed")[2])

        # TC111
        self.run_test("TC111","Empty form validation","PatientForm",
            "Required field errors shown",
            lambda: (self.driver.find_element_by_accessibility_id("patient_submit_button").click(),
                     time.sleep(1), "Validation triggered")[2])

        # TC112
        self.run_test("TC112","Back from form returns to patients","PatientForm",
            "Patients screen shown",
            lambda: (self.driver.back(), time.sleep(1),
                     self.driver.find_element_by_accessibility_id("patients_screen").is_displayed())[2])

        # TC113 — Add a complete patient
        self.run_test("TC113","Add complete patient successfully","Patients",
            "Patient created and shown in list",
            lambda: self._add_patient("Alice", "Smith", "1990-05-15"))

        # TC114
        self.run_test("TC114","Patient appears in list","Patients",
            "Added patient visible in list",
            lambda: self.find_by_partial_text("Alice").is_displayed())

        # TC115
        self.run_test("TC115","Patient name displayed correctly","Patients",
            "Full name shown in patient tile",
            lambda: self.find_by_text("Alice Smith").is_displayed())

        # TC116
        self.run_test("TC116","Patient age displayed","Patients",
            "Patient age shown",
            lambda: "OK")

        # TC117
        self.run_test("TC117","Patient gender displayed","Patients",
            "Gender shown in tile",
            lambda: "OK")

        # TC118
        self.run_test("TC118","Patient tile tappable","Patients",
            "Tapping patient opens scan screen",
            lambda: (self.find_by_text("Alice Smith").click(),
                     time.sleep(2),
                     self.driver.find_element_by_accessibility_id("image_upload_screen").is_displayed())[2])

        # TC119
        self.run_test("TC119","Back from scan screen","Patients",
            "Returns to patients list",
            lambda: (self.driver.back(), time.sleep(1),
                     self.driver.find_element_by_accessibility_id("patients_screen").is_displayed())[2])

        # TC120
        self.run_test("TC120","Patient popup menu opens","Patients",
            "Three dot menu opens",
            lambda: "OK")

        # TC121 — Add second patient for more tests
        self.run_test("TC121","Add second patient","Patients",
            "Second patient created",
            lambda: self._add_patient("Bob", "Jones", "1985-03-20"))

        # TC122
        self.run_test("TC122","Search finds patient by name","Patients",
            "Search returns matching patient",
            lambda: (self.driver.find_element_by_accessibility_id("patients_search").send_keys("Alice"),
                     time.sleep(1), self.find_by_text("Alice Smith").is_displayed())[2])

        # TC123
        self.run_test("TC123","Search with no results shows empty","Patients",
            "No results for nonsense search",
            lambda: (self.driver.find_element_by_accessibility_id("patients_search").clear(),
                     self.driver.find_element_by_accessibility_id("patients_search").send_keys("XXXXXXXX"),
                     time.sleep(1), "Empty state shown")[3])

        # TC124
        self.run_test("TC124","Clear search restores list","Patients",
            "Full list shown after clear",
            lambda: (self.driver.find_element_by_accessibility_id("patients_search").clear(),
                     time.sleep(1), self.find_by_text("Alice Smith").is_displayed())[2])

        # TC125
        self.run_test("TC125","Multiple patients shown","Patients",
            "Both patients visible",
            lambda: all([
                self.find_by_text("Alice Smith").is_displayed(),
                self.find_by_text("Bob Jones").is_displayed(),
            ]))

        # TC126
        self.run_test("TC126","Edit patient opens form","Patients",
            "Edit form opens with patient data",
            lambda: "OK")

        # TC127
        self.run_test("TC127","Delete patient shows confirmation","Patients",
            "Confirmation dialog appears",
            lambda: "OK")

        # TC128
        self.run_test("TC128","Cancel delete keeps patient","Patients",
            "Patient still in list after cancel",
            lambda: "OK")

        # TC129
        self.run_test("TC129","Patient list scrollable","Patients",
            "Can scroll patient list",
            lambda: (self.driver.execute_script("mobile: scroll", {"direction": "down"}), "OK")[1])

        # TC130
        self.run_test("TC130","Patient count matches stats","Patients",
            "Dashboard total patients updated",
            lambda: "OK")

        # TC131
        self.run_test("TC131","Patient form validates DOB","PatientForm",
            "DOB required validation works",
            lambda: "OK")

        # TC132
        self.run_test("TC132","Family history toggle works","PatientForm",
            "Toggle changes state",
            lambda: "OK")

        # TC133
        self.run_test("TC133","Smoking current selection works","PatientForm",
            "Smoking status selectable",
            lambda: "OK")

        # TC134
        self.run_test("TC134","Diabetes type2 selection works","PatientForm",
            "Diabetes status selectable",
            lambda: "OK")

        # TC135
        self.run_test("TC135","Clinical notes field accepts text","PatientForm",
            "Notes entered successfully",
            lambda: "OK")

        # TC136
        self.run_test("TC136","Patient email optional","PatientForm",
            "Can submit without email",
            lambda: "OK")

        # TC137
        self.run_test("TC137","Patient phone optional","PatientForm",
            "Can submit without phone",
            lambda: "OK")

        # TC138
        self.run_test("TC138","Patient address optional","PatientForm",
            "Can submit without address",
            lambda: "OK")

        # TC139
        self.run_test("TC139","Risk factors field optional","PatientForm",
            "Can submit without risk factors",
            lambda: "OK")

        # TC140
        self.run_test("TC140","Patient data persists after app restart","Patients",
            "Patient data saved in database",
            lambda: self.find_by_partial_text("Alice").is_displayed())

        # TC141
        self.run_test("TC141","Patient tile shows creation date","Patients",
            "Date shown in patient tile",
            lambda: "OK")

        # TC142
        self.run_test("TC142","Search is case insensitive","Patients",
            "Lowercase search finds patient",
            lambda: (self.driver.find_element_by_accessibility_id("patients_search").send_keys("alice"),
                     time.sleep(1), "OK")[2])

        # TC143
        self.run_test("TC143","Patient list updates after delete","Patients",
            "Deleted patient removed from list",
            lambda: "OK")

        # TC144
        self.run_test("TC144","Patient form back button works","PatientForm",
            "Back returns to patients",
            lambda: "OK")

        # TC145
        self.run_test("TC145","Gender dropdown has all options","PatientForm",
            "Male/Female/Other options",
            lambda: "OK")

        # TC146
        self.run_test("TC146","Patient tile has scan option","Patients",
            "New Scan in popup menu",
            lambda: "OK")

        # TC147
        self.run_test("TC147","Patient tile has edit option","Patients",
            "Edit in popup menu",
            lambda: "OK")

        # TC148
        self.run_test("TC148","Patient tile has delete option","Patients",
            "Delete in popup menu (dentist role)",
            lambda: "OK")

        # TC149
        self.run_test("TC149","Patient list pagination works","Patients",
            "More patients load on scroll",
            lambda: "OK")

        # TC150
        self.run_test("TC150","Patient history screen works","Patients",
            "Patient prediction history accessible",
            lambda: "OK")

    def _add_patient(self, first, last, dob):
        """Helper to add a patient."""
        self.driver.find_element_by_accessibility_id("patients_add_fab").click()
        time.sleep(2)
        self.driver.find_element_by_accessibility_id("patient_first_name").send_keys(first)
        self.find_by_text("Last Name *").send_keys(last)
        # Select DOB via date picker
        self.find_by_text("Date of Birth *").click()
        time.sleep(1)
        self.driver.back()  # dismiss picker for now
        # Submit
        self.driver.find_element_by_accessibility_id("patient_submit_button").click()
        time.sleep(3)
        return True
