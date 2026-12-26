def calculate_threat_score(
    rapid_encryption=False,
    mass_rename=False,
    high_entropy=False,
    cpu_spike=False,
    unknown_program=False
):
    score = 0

    if rapid_encryption:
        score += 40

    if mass_rename:
        score += 30

    if high_entropy:
        score += 25

    if cpu_spike:
        score += 15

    if unknown_program:
        score += 10

    return min(score, 100)


def get_threat_level(score):
    if score >= 70:
        return "CRITICAL"
    elif score >= 40:
        return "WARNING"
    else:
        return "NORMAL"


if __name__ == "__main__":
    score = calculate_threat_score(
        rapid_encryption=True,
        mass_rename=True,
        high_entropy=True
    )

    print("Threat Score:", score)
    print("Threat Level:", get_threat_level(score))