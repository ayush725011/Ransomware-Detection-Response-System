import math
from collections import Counter


def calculate_entropy(data: bytes) -> float:
    """Calculate Shannon entropy of byte data."""

    if not data:
        return 0.0

    total_bytes = len(data)
    byte_counts = Counter(data)

    entropy = 0.0

    for count in byte_counts.values():
        probability = count / total_bytes
        entropy -= probability * math.log2(probability)

    return entropy


def calculate_file_entropy(file_path: str) -> float:
    """Calculate entropy of a file."""

    with open(file_path, "rb") as file:
        data = file.read(65536)

    return calculate_entropy(data)


if __name__ == "__main__":
    sample = b"Hello RDRS Project"
    result = calculate_entropy(sample)

    print("Entropy Detector Working!")
    print("Sample Entropy:", round(result, 4))