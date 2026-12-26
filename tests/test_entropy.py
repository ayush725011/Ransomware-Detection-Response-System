import os
from app.detectors.entropy import calculate_entropy


def test_empty_data():
    assert calculate_entropy(b"") == 0.0


def test_repeated_data():
    assert calculate_entropy(b"AAAAAA") == 0.0


def test_random_data():
    data = os.urandom(10000)
    entropy = calculate_entropy(data)

    assert 7.0 < entropy <= 8.0


def test_text_data():
    entropy = calculate_entropy(b"Hello RDRS Project")

    assert 0.0 < entropy < 8.0
    