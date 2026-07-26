"""Pytest configuration and fixtures."""
import os
import sys
import json
import time
import pytest
from datetime import datetime

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from utils.driver_factory import create_driver
from config.settings import BASE_URL, REPORTS_DIR

os.makedirs(REPORTS_DIR, exist_ok=True)

_results = []
_start_time = None


@pytest.fixture(scope="session")
def base_url():
    return os.getenv("BASE_URL", BASE_URL)


@pytest.fixture(scope="session")
def driver():
    global _start_time
    _start_time = time.time()
    d = create_driver()
    yield d
    d.quit()


@pytest.fixture(scope="session")
def test_results():
    return _results


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    if rep.when == "call":
        tc_id   = item.get_closest_marker("tc_id")
        module  = item.get_closest_marker("module")
        priority= item.get_closest_marker("priority")
        result  = {
            "tc_id":     tc_id.args[0] if tc_id else item.nodeid.split("::")[-1],
            "module":    module.args[0] if module else "General",
            "priority":  priority.args[0] if priority else "Medium",
            "test_name": item.name,
            "status":    "PASS" if rep.passed else ("FAIL" if rep.failed else "SKIP"),
            "duration":  round(rep.duration, 3) if hasattr(rep, "duration") else 0,
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "notes":     str(rep.longrepr)[:200] if rep.failed else "",
        }
        _results.append(result)

        if rep.failed:
            try:
                driver_fixture = item.funcargs.get("driver")
                if driver_fixture:
                    from utils.screenshot_utils import take_failure_screenshot
                    take_failure_screenshot(driver_fixture, result["tc_id"], item.name)
            except Exception:
                pass


def pytest_sessionfinish(session, exitstatus):
    global _start_time
    duration = round(time.time() - (_start_time or time.time()), 2)
    total  = len(_results)
    passed = sum(1 for r in _results if r["status"] == "PASS")
    failed = sum(1 for r in _results if r["status"] == "FAIL")
    skipped= sum(1 for r in _results if r["status"] == "SKIP")

    summary = {
        "total":    total,
        "passed":   passed,
        "failed":   failed,
        "skipped":  skipped,
        "pass_rate": round(passed / total * 100, 2) if total > 0 else 0,
        "duration": f"{duration}s",
        "date":     datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "base_url": os.getenv("BASE_URL", BASE_URL),
        "results":  _results,
    }

    out_path = os.path.join(REPORTS_DIR, "execution-results.json")
    os.makedirs(REPORTS_DIR, exist_ok=True)
    with open(out_path, "w") as f:
        json.dump(summary, f, indent=2)
    print(f"\n📊 Results saved: {out_path}")
    print(f"   Total:{total} | Pass:{passed} | Fail:{failed} | Rate:{summary['pass_rate']}%")
