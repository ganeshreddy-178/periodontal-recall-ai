"""
Periodontal Recall AI — Appium Test Runner
Runs all 300 test cases and generates Excel report.

Usage:
    python run_all_tests.py

Prerequisites:
    1. Appium server running on port 4723
    2. Android phone/emulator connected
    3. APK installed: com.example.periodontal_recall_ai
    4. Backend running: http://10.105.200.188:5000
    5. pip install -r requirements.txt
"""
import sys
import os
import time
from datetime import datetime

sys.path.insert(0, os.path.dirname(__file__))

from base_test import BaseTest
from test_01_splash import TestSplash
from test_02_auth import TestAuthentication
from test_03_dashboard import TestDashboard
from test_04_patients import TestPatients
from test_05_prediction import TestPrediction
from test_06_profile_admin import TestProfileAdmin
from test_07_performance_security import TestPerformanceSecurity
from report_generator import generate_excel_report


def run_all():
    print("=" * 70)
    print("  PERIODONTAL RECALL AI — APPIUM TEST SUITE (300 Test Cases)")
    print("=" * 70)
    print(f"  Started: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 70)

    all_results = []

    # Setup driver once
    print("\n[SETUP] Starting Appium driver...")
    BaseTest.setup_class()

    test_classes = [
        ("Splash Screen",          TestSplash),
        ("Authentication",         TestAuthentication),
        ("Dashboard",              TestDashboard),
        ("Patient Management",     TestPatients),
        ("AI Prediction",          TestPrediction),
        ("Profile & Admin",        TestProfileAdmin),
        ("Performance & Security", TestPerformanceSecurity),
    ]

    for suite_name, TestClass in test_classes:
        print(f"\n{'─'*50}")
        print(f"  Running: {suite_name}")
        print(f"{'─'*50}")
        try:
            instance = TestClass()
            instance.test_results = []
            instance.driver = BaseTest.driver
            instance.test_all()
            all_results.extend(instance.test_results)
        except Exception as e:
            print(f"  ⚠️  Suite error: {e}")

    # Teardown
    print("\n[TEARDOWN] Closing Appium driver...")
    BaseTest.teardown_class()

    # Print console summary
    total  = len(all_results)
    passed = sum(1 for r in all_results if r["Status"] == "PASS")
    failed = sum(1 for r in all_results if r["Status"] == "FAIL")
    rate   = round(passed / total * 100, 2) if total > 0 else 0

    print("\n" + "=" * 70)
    print("  TEST EXECUTION COMPLETE")
    print("=" * 70)
    print(f"  Total Test Cases : {total}")
    print(f"  Passed           : {passed}  ✅")
    print(f"  Failed           : {failed}  ❌")
    print(f"  Pass Rate        : {rate}%")
    print("=" * 70)

    if failed > 0:
        print("\n  FAILED TESTS:")
        for r in all_results:
            if r["Status"] == "FAIL":
                print(f"    ❌ [{r['TC_ID']}] {r['Test Name']}")
                print(f"       Reason: {r['Actual'][:80]}")

    # Generate Excel report
    print("\n[REPORT] Generating Excel report...")
    report_path = generate_excel_report(all_results)
    print(f"\n✅ Report ready: {report_path}")

    return failed == 0


if __name__ == "__main__":
    success = run_all()
    sys.exit(0 if success else 1)
