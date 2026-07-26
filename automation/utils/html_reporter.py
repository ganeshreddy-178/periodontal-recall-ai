"""
automation/utils/html_reporter.py
HTML report generator with inline CSS, charts (Chart.js via CDN), and screenshots.
"""

from __future__ import annotations

import json
import logging
from datetime import datetime
from pathlib import Path
from typing import Any

from automation.config.settings import REPORTS_DIR, PROJECT_NAME, GITHUB_PAGES_URL

logger = logging.getLogger(__name__)

# ── Minimal Jinja2-free template ─────────────────────────────────────────────

_HTML_TEMPLATE = """\
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title}</title>
<script src="https://cdn.jsdelivr.net/npm/chart.js@4.4.0/dist/chart.umd.min.js"></script>
<style>
*{{box-sizing:border-box;margin:0;padding:0}}
body{{font-family:'Segoe UI',Arial,sans-serif;background:#f4f6fb;color:#222}}
header{{background:linear-gradient(135deg,#1565c0,#0d47a1);color:#fff;padding:28px 40px}}
header h1{{font-size:2rem;font-weight:800}}
header p{{opacity:.8;margin-top:6px}}
.container{{max-width:1200px;margin:0 auto;padding:24px}}
.stats-grid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(160px,1fr));gap:16px;margin:24px 0}}
.stat-card{{background:#fff;border-radius:12px;padding:20px;text-align:center;
  box-shadow:0 2px 12px rgba(21,101,192,.1);border-top:4px solid #1565c0}}
.stat-card.pass{{border-color:#2e7d32}}.stat-card.fail{{border-color:#c62828}}
.stat-card.skip{{border-color:#f57f17}}.stat-card.rate{{border-color:#1565c0}}
.stat-card .number{{font-size:2.5rem;font-weight:800;color:#1565c0}}
.stat-card.pass .number{{color:#2e7d32}}.stat-card.fail .number{{color:#c62828}}
.stat-card.skip .number{{color:#f57f17}}
.stat-card .label{{font-size:.85rem;color:#666;margin-top:4px}}
.charts-row{{display:grid;grid-template-columns:1fr 1fr;gap:24px;margin:24px 0}}
.chart-box{{background:#fff;border-radius:12px;padding:20px;
  box-shadow:0 2px 12px rgba(21,101,192,.08)}}
.chart-box h3{{margin-bottom:16px;color:#1565c0}}
table{{width:100%;border-collapse:collapse;background:#fff;border-radius:12px;
  overflow:hidden;box-shadow:0 2px 12px rgba(21,101,192,.08)}}
th{{background:#1565c0;color:#fff;padding:12px 14px;text-align:left;font-size:.85rem}}
td{{padding:10px 14px;font-size:.83rem;border-bottom:1px solid #eef0fa}}
tr:nth-child(even){{background:#f5f7ff}}
tr:hover{{background:#e8edf9}}
.badge{{display:inline-block;padding:3px 10px;border-radius:20px;
  font-size:.75rem;font-weight:700}}
.badge.PASSED{{background:#e8f5e9;color:#1b5e20}}
.badge.FAILED{{background:#ffebee;color:#b71c1c}}
.badge.SKIPPED{{background:#fff9c4;color:#f57f17}}
.badge.ERROR{{background:#fce4ec;color:#880e4f}}
.filter-bar{{margin:16px 0;display:flex;gap:10px;flex-wrap:wrap;align-items:center}}
.filter-bar label{{font-weight:600;font-size:.85rem}}
.filter-bar select,.filter-bar input{{padding:8px 12px;border:1px solid #cdd;
  border-radius:8px;font-size:.85rem}}
.search-box{{margin-left:auto}}
footer{{text-align:center;padding:24px;color:#888;font-size:.8rem;margin-top:32px}}
a{{color:#1565c0}}
</style>
</head>
<body>
<header>
  <h1>🦷 {title}</h1>
  <p>Generated: {gen_time} | Environment: {env} | <a href="{pages_url}" style="color:#90caf9">{pages_url}</a></p>
</header>
<div class="container">

  <!-- Summary cards -->
  <div class="stats-grid">
    <div class="stat-card"><div class="number">{total}</div><div class="label">Total Tests</div></div>
    <div class="stat-card pass"><div class="number">{passed}</div><div class="label">Passed</div></div>
    <div class="stat-card fail"><div class="number">{failed}</div><div class="label">Failed</div></div>
    <div class="stat-card skip"><div class="number">{skipped}</div><div class="label">Skipped</div></div>
    <div class="stat-card rate"><div class="number">{pass_rate}%</div><div class="label">Pass Rate</div></div>
    <div class="stat-card"><div class="number">{duration}s</div><div class="label">Duration</div></div>
  </div>

  <!-- Charts -->
  <div class="charts-row">
    <div class="chart-box">
      <h3>Results Distribution</h3>
      <canvas id="pieChart" height="200"></canvas>
    </div>
    <div class="chart-box">
      <h3>Tests by Module</h3>
      <canvas id="barChart" height="200"></canvas>
    </div>
  </div>

  <!-- Filter bar -->
  <div class="filter-bar">
    <label>Status:</label>
    <select id="statusFilter" onchange="filterTable()">
      <option value="">All</option>
      <option value="PASSED">Passed</option>
      <option value="FAILED">Failed</option>
      <option value="SKIPPED">Skipped</option>
    </select>
    <label>Module:</label>
    <select id="moduleFilter" onchange="filterTable()">
      <option value="">All Modules</option>
      {module_options}
    </select>
    <input class="search-box" type="text" id="searchBox"
           placeholder="Search test name..." oninput="filterTable()">
  </div>

  <!-- Results table -->
  <table id="resultsTable">
    <thead>
      <tr>
        <th>#</th><th>TC ID</th><th>Module</th><th>Test Name</th>
        <th>Priority</th><th>Status</th><th>Duration (s)</th><th>Error</th>
      </tr>
    </thead>
    <tbody>
      {table_rows}
    </tbody>
  </table>

</div>

<footer>
  {project_name} — Automation Framework | {gen_time} |
  <a href="{pages_url}">Live App</a>
</footer>

<script>
// Pie chart
new Chart(document.getElementById('pieChart'), {{
  type: 'doughnut',
  data: {{
    labels: ['Passed', 'Failed', 'Skipped', 'Errors'],
    datasets: [{{
      data: [{passed}, {failed}, {skipped}, {errors}],
      backgroundColor: ['#2e7d32','#c62828','#f57f17','#880e4f'],
    }}]
  }},
  options: {{plugins:{{legend:{{position:'bottom'}}}}}}
}});

// Bar chart
new Chart(document.getElementById('barChart'), {{
  type: 'bar',
  data: {{
    labels: {module_labels},
    datasets: [
      {{label:'Passed', data:{module_passed}, backgroundColor:'#2e7d32'}},
      {{label:'Failed', data:{module_failed}, backgroundColor:'#c62828'}},
    ]
  }},
  options: {{
    plugins:{{legend:{{position:'top'}}}},
    scales:{{x:{{stacked:true}},y:{{stacked:true,beginAtZero:true}}}}
  }}
}});

// Filter
function filterTable() {{
  const status = document.getElementById('statusFilter').value.toLowerCase();
  const mod    = document.getElementById('moduleFilter').value.toLowerCase();
  const search = document.getElementById('searchBox').value.toLowerCase();
  const rows   = document.querySelectorAll('#resultsTable tbody tr');
  rows.forEach(row => {{
    const cells = row.querySelectorAll('td');
    const rowStatus = (cells[5]?.textContent || '').toLowerCase();
    const rowMod    = (cells[2]?.textContent || '').toLowerCase();
    const rowName   = (cells[3]?.textContent || '').toLowerCase();
    const show = (!status || rowStatus.includes(status))
              && (!mod    || rowMod.includes(mod))
              && (!search || rowName.includes(search));
    row.style.display = show ? '' : 'none';
  }});
}}
</script>
</body>
</html>
"""


class HtmlReporter:
    """Generates a self-contained HTML report from test result dicts."""

    def __init__(self) -> None:
        self.results: list[dict[str, Any]] = []
        self.start_time = datetime.now()

    def add_result(self, **kwargs: Any) -> None:
        self.results.append(kwargs)

    def load_from_excel_reporter(self, excel_reporter: Any) -> None:
        self.results = excel_reporter.results.copy()

    @property
    def _summary(self) -> dict:
        total   = len(self.results)
        passed  = sum(1 for r in self.results if r.get("Status") == "PASSED")
        failed  = sum(1 for r in self.results if r.get("Status") == "FAILED")
        skipped = sum(1 for r in self.results if r.get("Status") == "SKIPPED")
        errors  = sum(1 for r in self.results if r.get("Status") == "ERROR")
        rate    = round(passed / total * 100, 1) if total else 0
        dur     = round(sum(r.get("Duration (s)", 0) for r in self.results), 2)
        return dict(total=total, passed=passed, failed=failed,
                    skipped=skipped, errors=errors, pass_rate=rate, duration=dur)

    def generate(self, filename: str = "Test_Report.html") -> Path:
        s = self._summary

        # Table rows
        rows_html = ""
        for i, r in enumerate(self.results, 1):
            status = r.get("Status", "UNKNOWN")
            rows_html += (
                f"<tr>"
                f"<td>{i}</td>"
                f"<td>{r.get('TC_ID','')}</td>"
                f"<td>{r.get('Module','')}</td>"
                f"<td>{r.get('Test Name','')}</td>"
                f"<td>{r.get('Priority','')}</td>"
                f"<td><span class='badge {status}'>{status}</span></td>"
                f"<td>{r.get('Duration (s)', '')}</td>"
                f"<td style='color:#c62828'>{str(r.get('Error',''))[:150]}</td>"
                f"</tr>\n"
            )

        # Module breakdown
        modules: dict[str, dict] = {}
        for r in self.results:
            m = r.get("Module", "unknown")
            if m not in modules:
                modules[m] = {"passed": 0, "failed": 0}
            if r.get("Status") == "PASSED":
                modules[m]["passed"] += 1
            elif r.get("Status") == "FAILED":
                modules[m]["failed"] += 1

        module_labels  = json.dumps(list(modules.keys()))
        module_passed  = json.dumps([v["passed"] for v in modules.values()])
        module_failed  = json.dumps([v["failed"] for v in modules.values()])
        module_options = "\n".join(
            f'<option value="{m}">{m}</option>' for m in sorted(modules)
        )

        html = _HTML_TEMPLATE.format(
            title        = f"{PROJECT_NAME} — {filename.replace('.html','')}",
            gen_time     = datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            env          = "GitHub Pages",
            pages_url    = GITHUB_PAGES_URL,
            project_name = PROJECT_NAME,
            total        = s["total"],
            passed       = s["passed"],
            failed       = s["failed"],
            skipped      = s["skipped"],
            errors       = s["errors"],
            pass_rate    = s["pass_rate"],
            duration     = s["duration"],
            table_rows   = rows_html,
            module_options = module_options,
            module_labels  = module_labels,
            module_passed  = module_passed,
            module_failed  = module_failed,
        )

        path = REPORTS_DIR / filename
        path.write_text(html, encoding="utf-8")
        logger.info("HTML report saved: %s", path)
        return path

    def generate_all(self) -> list[Path]:
        return [self.generate("Test_Report.html")]
