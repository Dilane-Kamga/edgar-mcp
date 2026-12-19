from edgar_mcp.parsers.xbrl import extract_timeseries


def test_comparative_periods():
    common = dict(end="2025-06-28", filed="2026-07-31", fy=2026, fp="Q3", form="10-Q")
    ytd = dict(common, start="2024-09-29", val=313695000000)
    quarter = dict(common, start="2025-03-30", val=94036000000)
    old = dict(ytd, filed="2025-08-01", val=1, frame="CY2025Q2")
    for rows in ([old, ytd, quarter], [quarter, ytd, old]):
        _, series = extract_timeseries({"units": {"USD": rows}}, 2)
        assert [(o.period, o.value) for o in series] == [
            ("2025-03-30 to 2025-06-28", quarter["val"]),
            ("2024-09-29 to 2025-06-28", ytd["val"]),
        ]


def test_instant():
    row = dict(end="2025-09-27", val=359241000000, fy=2025, fp="Q3")
    rows = [row, dict(row, frame="CY2025Q3I")]
    _, series = extract_timeseries({"units": {"USD": rows}}, 12)
    assert [o.period for o in series] == ["As of 2025-09-27"]
