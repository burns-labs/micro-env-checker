from env_checker.cli import DEFAULT_DELIMITER, process_data, run_diagnostic


def test_process_data_cleans_whitespace_7a2217():
    raw = [" ledger ", "relay\n", "  ", "quartz"]
    assert process_data(raw) == ["ledger", "relay", "quartz"]


def test_default_delimiter_and_diagnostic():
    assert DEFAULT_DELIMITER == ","
    assert run_diagnostic(verbose=False) == 0
