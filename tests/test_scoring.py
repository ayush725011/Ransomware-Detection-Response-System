from app.core.scoring import calculate_threat_score, get_threat_level


def test_normal_score():
    assert calculate_threat_score() == 0
    assert get_threat_level(0) == "NORMAL"


def test_warning_score():
    score = calculate_threat_score(rapid_encryption=True)
    assert score == 40
    assert get_threat_level(score) == "WARNING"


def test_critical_score():
    score = calculate_threat_score(
        rapid_encryption=True,
        mass_rename=True
    )
    assert score == 70
    assert get_threat_level(score) == "CRITICAL"


def test_score_capped_at_100():
    score = calculate_threat_score(
        rapid_encryption=True,
        mass_rename=True,
        high_entropy=True,
        cpu_spike=True,
        unknown_program=True
    )
    assert score == 100