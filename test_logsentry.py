from logsentry import detect_brute_force

def test_five_failures_within_two_minutes():
    timestamps = [
        "2026-12-26 10:00:00",
        "2026-12-26 10:00:20",
        "2026-12-26 10:00:40",
        "2026-12-26 10:01:00",
        "2026-12-26 10:01:30"
    ]

    assert detect_brute_force(timestamps) is True


def test_five_failures_over_one_hour():
    timestamps = [
        "2026-12-26 10:00:00",
        "2026-12-26 10:15:00",
        "2026-12-26 10:30:00",
        "2026-12-26 10:45:00",
        "2026-12-26 11:00:00"
    ]

    assert detect_brute_force(timestamps) is False


def test_only_four_failures():
    timestamps = [
        "2026-12-26 10:00:00",
        "2026-12-26 10:00:20",
        "2026-12-26 10:00:40",
        "2026-12-26 10:01:00"
    ]

    assert detect_brute_force(timestamps) is False