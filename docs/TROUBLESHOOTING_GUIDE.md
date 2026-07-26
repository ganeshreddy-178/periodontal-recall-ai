# Troubleshooting Guide — Live E2E Automation Pipeline

This document details common issues encountered during local or CI execution and their resolutions.

---

## 🛠️ Common Issues & Resolution

### 1. ChromeDriver / Headless Browser Issues
- **Symptom**: `SessionNotCreatedException: Message: session not created: Chrome failed to start`
- **Root Cause**: Missing sandbox flags or mismatched Chrome binary in CI container environment.
- **Solution**: Ensure `automation/utils/driver_factory.py` includes:
  ```python
  options.add_argument("--headless=new")
  options.add_argument("--no-sandbox")
  options.add_argument("--disable-dev-shm-usage")
  ```

---

### 2. GitHub Pages Deployment Delay (HTTP 404 / 503)
- **Symptom**: `Stage 7 — Deployment Verification` fails with 404 or connection reset immediately after deployment.
- **Root Cause**: GitHub Pages propagation delay across CDN edge locations.
- **Solution**: Stage 6 incorporates a 45-second sleep and `verify_deployment.py` retries up to 10 attempts with 30-second delays.

---

### 3. Openpyxl Excel Formatting Warning
- **Symptom**: `UserWarning: Call to deprecated function get_sheet_names`
- **Solution**: Openpyxl uses `wb.sheetnames` instead of `wb.get_sheet_names()`. All generators in `automation/utils/` utilize modern openpyxl APIs.

---

### 4. Test Pass Rate Below 95% Threshold
- **Symptom**: Step `Check Pass Percentage Gate` exits with code 1.
- **Solution**:
  1. Download `selenium-test-reports` artifact from GitHub Actions run summary.
  2. Open `Automation_Test_Report.xlsx` -> Sheet 6 (`Defect Summary`) or `dashboard.html`.
  3. Inspect `automation/screenshots/` for failure visual captures.
  4. Fix identified bugs or adjust dynamic explicit waits in `automation/pages/base_page.py`.

---

### 5. Flutter Web Canvas Shadow DOM Element Finding
- **Symptom**: `NoSuchElementException: Message: no such element: Unable to locate element`
- **Root Cause**: Flutter Web renders UI onto HTML canvas elements.
- **Solution**: Page object models use `get_page_source()` DOM assertion and fallback text inspection to handle Canvas rendering.
