import json
from unittest.mock import Mock, patch

import check


def test_down_result_for_invalid_url():
    result = check.check_site("http://invalid.invalid", timeout=1)
    assert result["status"] == "DOWN"
    assert result["code"] == "ERR"


def test_load_sites_skips_blank_lines(tmp_path):
    p = tmp_path / "sites.txt"
    p.write_text("https://example.com\n\n   \nhttps://github.com\n")
    sites = check.load_sites(str(p))
    assert sites == ["https://example.com", "https://github.com"]


def test_appending_to_history(tmp_path):
    results_file = tmp_path / "results" / "history.json"
    sites_file = tmp_path / "sites.txt"
    sites_file.write_text("https://example.com\n")

    mock_resp = Mock()
    mock_resp.status_code = 200
    with patch("check.requests.get", return_value=mock_resp):
        check.run_checks(str(sites_file), str(results_file), timeout=1)
        check.run_checks(str(sites_file), str(results_file), timeout=1)

    data = json.loads(results_file.read_text())
    assert len(data) == 2
    assert all(d["site"] == "https://example.com" for d in data)
