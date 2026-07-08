import json
from pathlib import Path

REPORT = Path("/app/report.json")


def load_report():
    assert REPORT.exists(), "report.json not found"
    with REPORT.open() as f:
        return json.load(f)


def test_report_exists():
    """Verify the report file exists."""
    assert REPORT.exists()


def test_total_requests():
    """Verify total request count."""
    report = load_report()
    assert report["total_requests"] == 6


def test_unique_ips():
    """Verify unique IP count."""
    report = load_report()
    assert report["unique_ips"] == 3


def test_top_path():
    """Verify the most requested path."""
    report = load_report()
    assert report["top_path"] == "/index.html"