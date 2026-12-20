"""SmartCart Technologies — E-commerce Transaction Risk Monitoring System.

T1: Single-transaction risk scoring using named business-rule constants.
Payment status never affects the risk score; HIGH means manual review,
not confirmed fraud.
"""

# Business rule constants (change here if SmartCart updates its policy)
HIGH_AMOUNT_THRESHOLD = 10000
HIGH_AMOUNT_POINTS = 2
FAILED_LOGIN_THRESHOLD = 3
FAILED_LOGIN_POINTS = 2
NEW_DEVICE_LABEL = "NEW"
NEW_DEVICE_POINTS = 1

LOW_MAX_SCORE = 1
MEDIUM_MAX_SCORE = 3


def score_transaction(amount, failed_logins, device):
    """Return (risk_score, risk_level) for a single transaction."""
    risk_score = 0

    if amount >= HIGH_AMOUNT_THRESHOLD:
        risk_score += HIGH_AMOUNT_POINTS

    if failed_logins >= FAILED_LOGIN_THRESHOLD:
        risk_score += FAILED_LOGIN_POINTS

    if device == NEW_DEVICE_LABEL:
        risk_score += NEW_DEVICE_POINTS

    if risk_score <= LOW_MAX_SCORE:
        risk_level = "LOW"
    elif risk_score <= MEDIUM_MAX_SCORE:
        risk_level = "MEDIUM"
    else:
        risk_level = "HIGH"

    return risk_score, risk_level


if __name__ == "__main__":
    sample_cases = [
        ("TX101", 2500, 0, "KNOWN"),
        ("TX102", 15000, 4, "NEW"),
        ("TX103", 12000, 0, "NEW"),
        ("TX104", 800, 3, "KNOWN"),
        ("TX105", 10000, 3, "KNOWN"),
        ("TX106", 500, 0, "NEW"),
        ("TX107", 7500, 1, "KNOWN"),
        ("TX108", 20000, 3, "KNOWN"),
        ("BOUNDARY_LOW", 9999, 2, "NEW"),
    ]

    for tx_id, amount, failed_logins, device in sample_cases:
        score, level = score_transaction(amount, failed_logins, device)
        print(f"{tx_id}: amount={amount}, failed_logins={failed_logins}, device={device} -> {score}, {level}")
