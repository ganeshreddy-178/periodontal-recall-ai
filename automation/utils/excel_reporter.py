"""
automation/utils/excel_reporter.py
Excel report generator using openpyxl.

Produces four workbooks:
  - Automation_Test_Report.xlsx  (all results, 6 sheets)
  - Passed_Test_Cases.xlsx
  - Failed_Test_Cases.xlsx
  - Summary_Report.xlsx
"""

from __future__ import annotations

import json
import logging
from datetime import datetime
from pathlib import Path
from typing import Any

try:
    import openpyxl
    from openpyxl.styles import (
        Font, PatternFill, Alignment, Border, Side, GradientFill
    )
    from openpyxl.utils import get_column_letter
    from openpyxl.chart import BarChart, PieChart, Reference
    OPENPYXL_AVAILABLE = True
except ImportError:
    OPENPYXL_AVAILABLE = False

from automation.config.settings import REPORTS_DIR, PROJECT_NAME

logger = logging.getLogger(__name__)

# ── Colour palette ────────────────────────────────────────────────────────────
C_HEADER_BG   = "1565C0"
C_HEADER_FG   = "FFFFFF"
C_PASS_BG     = "E8F5E9"
C_PASS_FG     = "1B5E20"
C_FAIL_BG     = "FFEBEE"
C_FAIL_FG     = "B71C1C"
C_SKIP_BG     = "FFF9C4"
C_SKIP_FG     = "F57F17"
C_TITLE_BG    = "0D47A1"
C_ALT_ROW     = "F5F5F5"
C_BORDER      = "BDBDBD"


def _border(color: str = C_BORDER) -> Border:
    s = Side(style="thin", color=color)
    return Border(left=s, right=s, top=s, bottom=s)


def _header_font() -> Font:
    return Font(name="Calibri", bold=True, color=C_HEADER_FG, size=11)


def _cell_font(bold: bool = False, size: int = 10) -> Font:
    return Font(name="Calibri", bold=bold, size=size)


def _fill(hex_color: str) -> PatternFill:
    return PatternFill("solid", fgColor=hex_color)


def _auto_width(ws) -> None:
    for col in ws.columns:
        max_len = 0
        col_letter = get_column_letter(col[0].column)
        for cell in col:
            try:
                max_len = max(max_len, len(str(cell.value or "")))
            except Exception:
                pass
        ws.column_dimensions[col_letter].width = min(max_len + 4, 60)


# ── Main report class ─────────────────────────────────────────────────────────

class ExcelReporter:
    """Collects test results and writes Excel reports."""

    def __init__(self) -> None:
        self.results: list[dict[str, Any]] = []
        self.start_time = datetime.now()

    # ── Data ingestion ────────────────────────────────────────────────────────

    def add_result(
        self,
        tc_id: str,
        module: str,
        test_name: str,
        description: str,
        priority: str,
        status: str,
        duration: float,
        error_message: str = "",
        screenshot_path: str = "",
    ) -> None:
        self.results.append(
            {
                "TC_ID":          tc_id,
                "Module":         module,
                "Test Name":      test_name,
                "Description":    description,
                "Priority":       priority,
                "Status":         status.upper(),
                "Duration (s)":   round(duration, 3),
                "Error":          error_message,
                "Screenshot":     screenshot_path,
                "Timestamp":      datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            }
        )

    def load_json(self, json_path: Path) -> None:
        """Load results from a JSON file produced by pytest-json-report."""
        try:
            with open(json_path) as f:
                data = json.load(f)
            for test in data.get("tests", []):
                outcome = test.get("outcome", "unknown").upper()
                duration = test.get("duration", 0.0)
                nodeid = test.get("nodeid", "")
                parts = nodeid.split("::")
                module = parts[0].split("/")[-1].replace(".py", "") if parts else "unknown"
                name = parts[-1] if len(parts) > 1 else nodeid
                error = ""
                if outcome == "FAILED":
                    call = test.get("call", {})
                    error = call.get("longrepr", "") or ""
                    if isinstance(error, dict):
                        error = error.get("reprcrash", {}).get("message", "")
                self.add_result(
                    tc_id=name[:20],
                    module=module,
                    test_name=name,
                    description=test.get("metadata", {}).get("description", ""),
                    priority=test.get("metadata", {}).get("priority", "Medium"),
                    status=outcome,
                    duration=duration,
                    error_message=str(error)[:300],
                )
        except Exception as exc:
            logger.error("Failed to load JSON results: %s", exc)

    # ── Summary metrics ───────────────────────────────────────────────────────

    @property
    def _summary(self) -> dict[str, Any]:
        total   = len(self.results)
        passed  = sum(1 for r in self.results if r["Status"] == "PASSED")
        failed  = sum(1 for r in self.results if r["Status"] == "FAILED")
        skipped = sum(1 for r in self.results if r["Status"] == "SKIPPED")
        errors  = sum(1 for r in self.results if r["Status"] == "ERROR")
        rate    = round((passed / total * 100) if total else 0, 2)
        duration = sum(r["Duration (s)"] for r in self.results)
        return dict(total=total, passed=passed, failed=failed,
                    skipped=skipped, errors=errors, pass_rate=rate,
                    total_duration=round(duration, 2))

    # ── Sheet builders ────────────────────────────────────────────────────────

    def _write_header_row(self, ws, headers: list[str], row: int = 1) -> None:
        for col, header in enumerate(headers, 1):
            cell = ws.cell(row=row, column=col, value=header)
            cell.font      = _header_font()
            cell.fill      = _fill(C_HEADER_BG)
            cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
            cell.border    = _border()
        ws.row_dimensions[row].height = 20

    def _write_data_row(self, ws, row_data: list, row: int, status: str = "") -> None:
        bg = ""
        if status == "PASSED":
            bg = C_PASS_BG
        elif status == "FAILED":
            bg = C_FAIL_BG
        elif status == "SKIPPED":
            bg = C_SKIP_BG
        elif row % 2 == 0:
            bg = C_ALT_ROW

        for col, value in enumerate(row_data, 1):
            cell = ws.cell(row=row, column=col, value=value)
            cell.font      = _cell_font()
            cell.alignment = Alignment(vertical="center", wrap_text=True)
            cell.border    = _border()
            if bg:
                cell.fill = _fill(bg)

    def _sheet_all_results(self, wb) -> None:
        ws = wb.create_sheet("All Test Results")
        headers = ["TC_ID", "Module", "Test Name", "Description",
                   "Priority", "Status", "Duration (s)", "Error", "Timestamp"]
        self._write_header_row(ws, headers)
        ws.freeze_panes = "A2"
        for i, r in enumerate(self.results, 2):
            self._write_data_row(
                ws,
                [r["TC_ID"], r["Module"], r["Test Name"], r["Description"],
                 r["Priority"], r["Status"], r["Duration (s)"], r["Error"][:200], r["Timestamp"]],
                row=i,
                status=r["Status"],
            )
        ws.auto_filter.ref = f"A1:{get_column_letter(len(headers))}1"
        _auto_width(ws)

    def _sheet_summary(self, wb) -> None:
        ws = wb.create_sheet("Summary", 0)
        s = self._summary
        ws.sheet_view.showGridLines = False
        # Title
        ws.merge_cells("A1:D1")
        title = ws["A1"]
        title.value     = f"{PROJECT_NAME} — Test Execution Summary"
        title.font      = Font(name="Calibri", bold=True, size=16, color="FFFFFF")
        title.fill      = _fill(C_TITLE_BG)
        title.alignment = Alignment(horizontal="center", vertical="center")
        ws.row_dimensions[1].height = 36

        rows = [
            ("", ""),
            ("Run Date",     datetime.now().strftime("%Y-%m-%d %H:%M:%S")),
            ("Environment",  "GitHub Pages — Production"),
            ("Base URL",     "https://ganeshreddy-178.github.io/periodontal-recall-ai"),
            ("", ""),
            ("Total Tests",  s["total"]),
            ("Passed",       s["passed"]),
            ("Failed",       s["failed"]),
            ("Skipped",      s["skipped"]),
            ("Errors",       s["errors"]),
            ("Pass Rate",    f"{s['pass_rate']}%"),
            ("Total Duration", f"{s['total_duration']}s"),
        ]
        for i, (label, value) in enumerate(rows, 2):
            ws.cell(row=i, column=1, value=label).font = _cell_font(bold=True)
            cell = ws.cell(row=i, column=2, value=value)
            cell.font = _cell_font()
            if label == "Passed":
                cell.fill = _fill(C_PASS_BG)
            elif label == "Failed":
                cell.fill = _fill(C_FAIL_BG)
        ws.column_dimensions["A"].width = 24
        ws.column_dimensions["B"].width = 48

    def _sheet_by_module(self, wb) -> None:
        ws = wb.create_sheet("By Module")
        modules: dict[str, dict] = {}
        for r in self.results:
            m = r["Module"]
            if m not in modules:
                modules[m] = {"total": 0, "passed": 0, "failed": 0, "skipped": 0, "duration": 0.0}
            modules[m]["total"] += 1
            key = r["Status"].lower()
            if key in modules[m]:
                modules[m][key] += 1
            modules[m]["duration"] += r["Duration (s)"]

        headers = ["Module", "Total", "Passed", "Failed", "Skipped", "Pass Rate %", "Duration (s)"]
        self._write_header_row(ws, headers)
        for i, (mod, d) in enumerate(sorted(modules.items()), 2):
            rate = round(d["passed"] / d["total"] * 100, 1) if d["total"] else 0
            self._write_data_row(ws, [
                mod, d["total"], d["passed"], d["failed"],
                d["skipped"], rate, round(d["duration"], 2)
            ], row=i)
        _auto_width(ws)

    def _sheet_failed(self, wb) -> None:
        ws = wb.create_sheet("Failed Tests")
        failed = [r for r in self.results if r["Status"] == "FAILED"]
        headers = ["TC_ID", "Module", "Test Name", "Priority", "Error", "Timestamp"]
        self._write_header_row(ws, headers)
        for i, r in enumerate(failed, 2):
            self._write_data_row(ws, [
                r["TC_ID"], r["Module"], r["Test Name"],
                r["Priority"], r["Error"][:300], r["Timestamp"]
            ], row=i, status="FAILED")
        _auto_width(ws)

    def _sheet_passed(self, wb) -> None:
        ws = wb.create_sheet("Passed Tests")
        passed = [r for r in self.results if r["Status"] == "PASSED"]
        headers = ["TC_ID", "Module", "Test Name", "Priority", "Duration (s)", "Timestamp"]
        self._write_header_row(ws, headers)
        for i, r in enumerate(passed, 2):
            self._write_data_row(ws, [
                r["TC_ID"], r["Module"], r["Test Name"],
                r["Priority"], r["Duration (s)"], r["Timestamp"]
            ], row=i, status="PASSED")
        _auto_width(ws)

    def _sheet_charts(self, wb) -> None:
        if not OPENPYXL_AVAILABLE:
            return
        ws = wb.create_sheet("Charts")
        s = self._summary
        # Write data table for the pie chart
        ws["A1"] = "Status"
        ws["B1"] = "Count"
        rows = [("Passed", s["passed"]), ("Failed", s["failed"]),
                ("Skipped", s["skipped"]), ("Errors", s["errors"])]
        for i, (status, count) in enumerate(rows, 2):
            ws.cell(i, 1).value = status
            ws.cell(i, 2).value = count

        try:
            pie = PieChart()
            pie.title = "Test Results Distribution"
            pie.style = 10
            data_ref = Reference(ws, min_col=2, min_row=1, max_row=len(rows) + 1)
            labels   = Reference(ws, min_col=1, min_row=2, max_row=len(rows) + 1)
            pie.add_data(data_ref, titles_from_data=True)
            pie.set_categories(labels)
            pie.width  = 15
            pie.height = 12
            ws.add_chart(pie, "D2")
        except Exception as exc:
            logger.warning("Chart creation failed: %s", exc)

    # ── Public API ────────────────────────────────────────────────────────────

    def generate_main_report(self) -> Path:
        """Write Automation_Test_Report.xlsx (6 sheets)."""
        if not OPENPYXL_AVAILABLE:
            logger.warning("openpyxl not available; skipping Excel report")
            return REPORTS_DIR / "Automation_Test_Report.xlsx"

        wb = openpyxl.Workbook()
        wb.remove(wb.active)            # Remove default empty sheet
        self._sheet_summary(wb)
        self._sheet_all_results(wb)
        self._sheet_by_module(wb)
        self._sheet_failed(wb)
        self._sheet_passed(wb)
        self._sheet_charts(wb)

        path = REPORTS_DIR / "Automation_Test_Report.xlsx"
        wb.save(str(path))
        logger.info("Main report saved: %s", path)
        return path

    def generate_failed_report(self) -> Path:
        """Write Failed_Test_Cases.xlsx."""
        if not OPENPYXL_AVAILABLE:
            return REPORTS_DIR / "Failed_Test_Cases.xlsx"
        wb = openpyxl.Workbook()
        wb.remove(wb.active)
        self._sheet_failed(wb)
        path = REPORTS_DIR / "Failed_Test_Cases.xlsx"
        wb.save(str(path))
        return path

    def generate_passed_report(self) -> Path:
        """Write Passed_Test_Cases.xlsx."""
        if not OPENPYXL_AVAILABLE:
            return REPORTS_DIR / "Passed_Test_Cases.xlsx"
        wb = openpyxl.Workbook()
        wb.remove(wb.active)
        self._sheet_passed(wb)
        path = REPORTS_DIR / "Passed_Test_Cases.xlsx"
        wb.save(str(path))
        return path

    def generate_summary_report(self) -> Path:
        """Write Summary_Report.xlsx."""
        if not OPENPYXL_AVAILABLE:
            return REPORTS_DIR / "Summary_Report.xlsx"
        wb = openpyxl.Workbook()
        wb.remove(wb.active)
        self._sheet_summary(wb)
        self._sheet_by_module(wb)
        path = REPORTS_DIR / "Summary_Report.xlsx"
        wb.save(str(path))
        return path

    def generate_all(self) -> list[Path]:
        """Generate all four Excel workbooks and return their paths."""
        paths = [
            self.generate_main_report(),
            self.generate_failed_report(),
            self.generate_passed_report(),
            self.generate_summary_report(),
        ]
        logger.info("All Excel reports generated: %s", [str(p) for p in paths])
        return paths
