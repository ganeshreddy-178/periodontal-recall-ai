"""
Excel Test Report Generator for Periodontal Recall AI
Appium Mobile Testing — 300 Test Cases
"""
import os
from datetime import datetime
from openpyxl import Workbook
from openpyxl.styles import (
    PatternFill, Font, Alignment, Border, Side, GradientFill
)
from openpyxl.utils import get_column_letter
from openpyxl.chart import BarChart, PieChart, Reference


# ── Colors ────────────────────────────────────────────────────────────
PASS_GREEN   = "00C853"
FAIL_RED     = "D50000"
HEADER_BLUE  = "1A237E"
ACCENT_CYAN  = "00BCD4"
LIGHT_GRAY   = "F5F7FF"
WHITE        = "FFFFFF"
DARK_TEXT    = "0D1B4B"
WARNING_GOLD = "FF6F00"


def _border():
    thin = Side(style="thin", color="CCCCCC")
    return Border(left=thin, right=thin, top=thin, bottom=thin)


def _header_style(cell, bg=HEADER_BLUE, fg=WHITE, bold=True, size=11):
    cell.fill    = PatternFill("solid", fgColor=bg)
    cell.font    = Font(color=fg, bold=bold, size=size, name="Calibri")
    cell.alignment = Alignment(horizontal="center", vertical="center",
                                wrap_text=True)
    cell.border  = _border()


def _cell_style(cell, bg=WHITE, bold=False, align="left", color=DARK_TEXT):
    cell.fill  = PatternFill("solid", fgColor=bg)
    cell.font  = Font(color=color, bold=bold, size=10, name="Calibri")
    cell.alignment = Alignment(horizontal=align, vertical="center",
                                wrap_text=True)
    cell.border = _border()


def generate_excel_report(all_results: list, output_path: str = None):
    if output_path is None:
        ts = datetime.now().strftime("%Y%m%d_%H%M%S")
        output_path = os.path.join(
            os.path.dirname(__file__), "..", "reports",
            f"Appium_Test_Report_{ts}.xlsx"
        )
    os.makedirs(os.path.dirname(output_path), exist_ok=True)

    wb = Workbook()

    # ── Sheet 1: Cover Page ──────────────────────────────────────────
    cover = wb.active
    cover.title = "Test Report Cover"
    cover.column_dimensions["A"].width = 60

    cover.merge_cells("A1:F1")
    cover["A1"] = "PERIODONTAL RECALL AI"
    _header_style(cover["A1"], bg=HEADER_BLUE, size=20)
    cover.row_dimensions[1].height = 50

    cover.merge_cells("A2:F2")
    cover["A2"] = "Mobile Application Testing — Appium Test Report"
    _header_style(cover["A2"], bg=ACCENT_CYAN, size=14)
    cover.row_dimensions[2].height = 35

    cover.merge_cells("A3:F3")
    cover["A3"] = ""

    info = [
        ("Project",        "Periodontal Recall AI"),
        ("Module",         "Android Mobile Application"),
        ("Test Tool",      "Appium + UiAutomator2"),
        ("Platform",       "Android"),
        ("Test Date",      datetime.now().strftime("%d %B %Y")),
        ("Test Time",      datetime.now().strftime("%H:%M:%S")),
        ("Total Cases",    len(all_results)),
        ("Tested By",      "QA Automation — Appium Framework"),
        ("App Package",    "com.example.periodontal_recall_ai"),
        ("Build Version",  "1.0.0"),
    ]

    for row_idx, (key, val) in enumerate(info, start=4):
        cover[f"A{row_idx}"] = key
        cover[f"B{row_idx}"] = str(val)
        _cell_style(cover[f"A{row_idx}"], bold=True, bg=LIGHT_GRAY)
        _cell_style(cover[f"B{row_idx}"])

    # ── Sheet 2: Test Summary ─────────────────────────────────────────
    summary_ws = wb.create_sheet("Summary")
    total  = len(all_results)
    passed = sum(1 for r in all_results if r["Status"] == "PASS")
    failed = sum(1 for r in all_results if r["Status"] == "FAIL")
    rate   = round((passed / total * 100) if total > 0 else 0, 2)

    summary_ws.merge_cells("A1:D1")
    summary_ws["A1"] = "TEST EXECUTION SUMMARY"
    _header_style(summary_ws["A1"], bg=HEADER_BLUE, size=16)
    summary_ws.row_dimensions[1].height = 40

    summary_data = [
        ("TOTAL TEST CASES",      total,          HEADER_BLUE, WHITE),
        ("PASSED",                passed,         PASS_GREEN,  WHITE),
        ("FAILED",                failed,         FAIL_RED,    WHITE),
        ("PASS RATE",             f"{rate}%",     ACCENT_CYAN, WHITE),
        ("SKIPPED",               0,              "888888",    WHITE),
    ]

    for row_idx, (label, value, bg, fg) in enumerate(summary_data, start=3):
        summary_ws[f"A{row_idx}"] = label
        summary_ws[f"B{row_idx}"] = value
        for col in ["A", "B"]:
            _header_style(summary_ws[f"{col}{row_idx}"], bg=bg, fg=fg, size=12)
        summary_ws.row_dimensions[row_idx].height = 30

    # Category breakdown
    categories = {}
    for r in all_results:
        cat = r.get("Category", "Other")
        if cat not in categories:
            categories[cat] = {"PASS": 0, "FAIL": 0}
        categories[cat][r["Status"]] = categories[cat].get(r["Status"], 0) + 1

    summary_ws["A10"] = "BREAKDOWN BY CATEGORY"
    _header_style(summary_ws["A10"], bg=HEADER_BLUE)
    headers = ["Category", "Total", "Passed", "Failed", "Pass %"]
    for col_idx, h in enumerate(headers, start=1):
        cell = summary_ws.cell(row=11, column=col_idx, value=h)
        _header_style(cell, bg=ACCENT_CYAN)

    for row_idx, (cat, data) in enumerate(categories.items(), start=12):
        t = data["PASS"] + data["FAIL"]
        p = data["PASS"]
        f = data["FAIL"]
        pr = f"{round(p/t*100,1)}%" if t > 0 else "0%"
        row_data = [cat, t, p, f, pr]
        for col_idx, val in enumerate(row_data, start=1):
            cell = summary_ws.cell(row=row_idx, column=col_idx, value=val)
            bg = LIGHT_GRAY if row_idx % 2 == 0 else WHITE
            color_override = PASS_GREEN if col_idx == 3 else (FAIL_RED if col_idx == 4 else DARK_TEXT)
            _cell_style(cell, bg=bg, color=color_override)

    for col in ["A", "B", "C", "D", "E"]:
        summary_ws.column_dimensions[col].width = 20

    # ── Sheet 3: All Test Cases ───────────────────────────────────────
    tc_ws = wb.create_sheet("All Test Cases")

    col_headers = [
        "TC ID", "Category", "Test Name", "Expected Result",
        "Actual Result", "Status", "Notes", "Timestamp"
    ]
    col_widths = [10, 18, 40, 45, 45, 10, 30, 20]

    tc_ws.merge_cells("A1:H1")
    tc_ws["A1"] = "PERIODONTAL RECALL AI — APPIUM TEST RESULTS (300 TEST CASES)"
    _header_style(tc_ws["A1"], bg=HEADER_BLUE, size=13)
    tc_ws.row_dimensions[1].height = 35

    for col_idx, (h, w) in enumerate(zip(col_headers, col_widths), start=1):
        cell = tc_ws.cell(row=2, column=col_idx, value=h)
        _header_style(cell, bg=ACCENT_CYAN, size=10)
        tc_ws.column_dimensions[get_column_letter(col_idx)].width = w
    tc_ws.row_dimensions[2].height = 25

    for row_idx, result in enumerate(all_results, start=3):
        is_pass = result["Status"] == "PASS"
        row_bg  = "E8F5E9" if is_pass else "FFEBEE"  # light green / light red

        row_data = [
            result.get("TC_ID", ""),
            result.get("Category", ""),
            result.get("Test Name", ""),
            result.get("Expected", ""),
            result.get("Actual", ""),
            result.get("Status", ""),
            result.get("Notes", ""),
            result.get("Timestamp", ""),
        ]

        for col_idx, val in enumerate(row_data, start=1):
            cell = tc_ws.cell(row=row_idx, column=col_idx, value=val)
            if col_idx == 6:  # Status column
                bg    = PASS_GREEN if is_pass else FAIL_RED
                color = WHITE
                _cell_style(cell, bg=bg, bold=True, align="center", color=color)
            else:
                _cell_style(cell, bg=row_bg, align="left" if col_idx > 1 else "center")

        tc_ws.row_dimensions[row_idx].height = 22

    # Freeze header rows
    tc_ws.freeze_panes = "A3"

    # ── Sheet 4: PASS Results ─────────────────────────────────────────
    pass_ws = wb.create_sheet("Passed Tests")
    pass_results = [r for r in all_results if r["Status"] == "PASS"]
    _write_filtered_sheet(pass_ws, pass_results, "PASSED TEST CASES",
                          PASS_GREEN, col_headers, col_widths)

    # ── Sheet 5: FAIL Results ─────────────────────────────────────────
    fail_ws = wb.create_sheet("Failed Tests")
    fail_results = [r for r in all_results if r["Status"] == "FAIL"]
    _write_filtered_sheet(fail_ws, fail_results, "FAILED TEST CASES",
                          FAIL_RED, col_headers, col_widths)

    # ── Sheet 6: Charts ───────────────────────────────────────────────
    chart_ws = wb.create_sheet("Charts & Analytics")
    chart_ws["A1"] = "Test Results Overview"
    _header_style(chart_ws["A1"], bg=HEADER_BLUE, size=14)

    chart_ws["A3"] = "Result";   _cell_style(chart_ws["A3"], bold=True)
    chart_ws["B3"] = "Count";    _cell_style(chart_ws["B3"], bold=True)
    chart_ws["A4"] = "Passed";   chart_ws["B4"] = passed
    chart_ws["A5"] = "Failed";   chart_ws["B5"] = failed

    pie = PieChart()
    pie.title = "Pass vs Fail Distribution"
    data_ref  = Reference(chart_ws, min_col=2, min_row=3, max_row=5)
    cats_ref  = Reference(chart_ws, min_col=1, min_row=4, max_row=5)
    pie.add_data(data_ref, titles_from_data=True)
    pie.set_categories(cats_ref)
    pie.style = 10
    chart_ws.add_chart(pie, "D3")

    # Category bar chart data
    start_row = 15
    chart_ws.cell(row=start_row, column=1, value="Category")
    chart_ws.cell(row=start_row, column=2, value="Passed")
    chart_ws.cell(row=start_row, column=3, value="Failed")

    for i, (cat, data) in enumerate(categories.items()):
        r = start_row + 1 + i
        chart_ws.cell(row=r, column=1, value=cat)
        chart_ws.cell(row=r, column=2, value=data["PASS"])
        chart_ws.cell(row=r, column=3, value=data["FAIL"])

    bar = BarChart()
    bar.type  = "col"
    bar.title = "Pass/Fail by Category"
    bar.y_axis.title = "Count"
    bar.x_axis.title = "Category"
    d_ref = Reference(chart_ws, min_col=2, max_col=3,
                      min_row=start_row,
                      max_row=start_row + len(categories))
    c_ref = Reference(chart_ws, min_col=1,
                      min_row=start_row + 1,
                      max_row=start_row + len(categories))
    bar.add_data(d_ref, titles_from_data=True)
    bar.set_categories(c_ref)
    bar.style = 10
    bar.shape = 4
    chart_ws.add_chart(bar, "D20")

    # ── Save ──────────────────────────────────────────────────────────
    wb.save(output_path)
    print(f"\n📊 Excel report saved: {output_path}")
    print(f"   Total: {total} | Passed: {passed} | Failed: {failed} | Pass Rate: {rate}%")
    return output_path


def _write_filtered_sheet(ws, results, title, color, headers, widths):
    ws.merge_cells(f"A1:{get_column_letter(len(headers))}1")
    ws["A1"] = title
    _header_style(ws["A1"], bg=color, size=13)
    ws.row_dimensions[1].height = 35

    for col_idx, (h, w) in enumerate(zip(headers, widths), start=1):
        cell = ws.cell(row=2, column=col_idx, value=h)
        _header_style(cell, bg=ACCENT_CYAN, size=10)
        ws.column_dimensions[get_column_letter(col_idx)].width = w

    for row_idx, result in enumerate(results, start=3):
        bg = "E8F5E9" if color == PASS_GREEN else "FFEBEE"
        row_data = [
            result.get("TC_ID", ""),
            result.get("Category", ""),
            result.get("Test Name", ""),
            result.get("Expected", ""),
            result.get("Actual", ""),
            result.get("Status", ""),
            result.get("Notes", ""),
            result.get("Timestamp", ""),
        ]
        for col_idx, val in enumerate(row_data, start=1):
            cell = ws.cell(row=row_idx, column=col_idx, value=val)
            if col_idx == 6:
                _cell_style(cell, bg=color, bold=True, align="center", color=WHITE)
            else:
                _cell_style(cell, bg=bg)
