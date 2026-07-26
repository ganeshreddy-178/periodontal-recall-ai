# Local Execution Guide — Selenium Automation Framework

This guide provides instructions for configuring and running the 400+ Selenium E2E test suite locally on your workstation.

---

## 📋 Prerequisites

Ensure the following tools are installed on your machine:
- **Python**: 3.10+ or 3.11+
- **Google Chrome**: Latest stable version
- **Git**: Installed and configured

---

## ⚙️ Installation & Setup

1. **Clone the Repository**:
   ```bash
   git clone https://github.com/ganeshreddy-178/periodontal-recall-ai.git
   cd periodontal-recall-ai
   ```

2. **Set up Virtual Environment**:
   ```bash
   python -m venv venv
   # On Windows PowerShell:
   .\venv\Scripts\Activate.ps1
   # On Linux / macOS:
   source venv/bin/activate
   ```

3. **Install Required Python Dependencies**:
   ```bash
   pip install --upgrade pip
   pip install selenium==4.18.1 webdriver-manager==4.0.1 pytest==7.4.3 pytest-html==4.1.1 openpyxl==3.1.2 requests==2.31.0 Pillow==10.2.0
   ```

---

## 🚀 Running the Tests

### 1. Configure the Target Environment URL (`BASE_URL`)
> **Note**: Selenium tests strictly run against the live deployment URL. Do not point to localhost!

```powershell
$env:BASE_URL="https://ganeshreddy-178.github.io/periodontal-recall-ai/"
```

### 2. Execute Full Test Suite (470 Test Cases)
```bash
cd automation
python -m pytest tests/ -v --html=reports/execution-report.html --self-contained-html
```

### 3. Run Specific Test Modules
- **Authentication Tests**:
  ```bash
  python -m pytest tests/test_01_authentication.py -v
  ```
- **Authorization Tests**:
  ```bash
  python -m pytest tests/test_02_authorization.py -v
  ```
- **Navigation Tests**:
  ```bash
  python -m pytest tests/test_03_navigation.py -v
  ```
- **CRUD Tests**:
  ```bash
  python -m pytest tests/test_06_crud_operations.py -v
  ```

---

## 📊 Generating Reports & Metrics

After execution finishes, run the reporting utilities manually if needed:

1. **Generate Interactive HTML Dashboard**:
   ```bash
   python utils/html_report_generator.py
   ```

2. **Generate Multi-Sheet Excel Reports**:
   ```bash
   python utils/excel_report_generator.py
   ```

3. **Generate Summary**:
   ```bash
   python utils/publish_summary.py
   ```

Outputs will be saved in `automation/reports/`:
- `Automation_Test_Report.xlsx` (6 Worksheets: All, Passed, Failed, Skipped, Metrics, Defect Summary)
- `Failed_Test_Cases.xlsx`
- `Passed_Test_Cases.xlsx`
- `Summary_Report.xlsx`
- `dashboard.html`
- `execution-report.html`
