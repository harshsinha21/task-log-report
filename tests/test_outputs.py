import json
from pathlib import Path

REPORT = Path("/app/report.json")


def _load():
    """Load and JSON-parse the report; fail loudly if it is missing/empty/invalid."""
    assert REPORT.exists(), "no /app/report.json found"
    text = REPORT.read_text()
    assert text.strip(), "/app/report.json is empty"
    return json.loads(text)


def test_report_is_valid_json_object():
    """Criterion 1: /app/report.json exists and contains a single valid JSON object."""
    data = _load()
    assert isinstance(data, dict), "report.json must be a single JSON object"


def test_total_requests():
    """Criterion 2: total_requests equals the number of requests in the log (6)."""
    data = _load()
    assert data.get("total_requests") == 6, f"total_requests={data.get('total_requests')!r}, expected 6"


def test_unique_ips():
    """Criterion 3: unique_ips equals the number of distinct client IPs (3)."""
    data = _load()
    assert data.get("unique_ips") == 3, f"unique_ips={data.get('unique_ips')!r}, expected 3"


def test_top_path():
    """Criterion 4: top_path equals the most frequently requested path (/index.html)."""
    data = _load()
    assert data.get("top_path") == "/index.html", f"top_path={data.get('top_path')!r}, expected '/index.html'"
