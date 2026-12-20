"""SmartCart Technologies — E-commerce Transaction Risk Monitoring System.

T1: Single-transaction risk scoring using named business-rule constants.
T2: Load CSV transactions into a Pandas DataFrame and score all rows.
T3: Format the all-transactions report table without mutating source data.
T4: Build the high-risk review queue (score desc, ID asc tie-break).

Payment status never affects the risk score; HIGH means manual review,
not confirmed fraud.
"""

from pathlib import Path
import pandas as pd

DEFAULT_DATA_PATH = Path(__file__).resolve().parent / "data" / "transactions.csv"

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


def load_transactions(file_path):
    """Load transaction records from a CSV file into a DataFrame."""
    return pd.read_csv(file_path)


def score_transactions(df):
    """Return a copy of df with calculated risk_score and risk_level columns."""
    scored = df.copy()
    if scored.empty:
        scored["risk_score"] = pd.Series(dtype="int64")
        scored["risk_level"] = pd.Series(dtype="object")
        return scored

    scored[["risk_score", "risk_level"]] = scored.apply(
        lambda row: pd.Series(
            score_transaction(row["amount"], row["failed_logins"], row["device"])
        ),
        axis=1,
    )
    return scored


def format_transactions_table(df):
    """Return a clean, index-free report table for scored transactions."""
    if df.empty:
        return "No transactions to display."

    display = df[["ID", "amount", "status", "risk_score", "risk_level"]].copy()
    display["amount"] = display["amount"].map(lambda value: f"{value:,.0f}")
    display = display.rename(
        columns={
            "ID": "Transaction ID",
            "amount": "Amount (INR)",
            "status": "Payment status",
            "risk_score": "Score / 5",
            "risk_level": "Risk",
        }
    )
    return display.to_string(index=False)


def get_review_queue(scored_df):
    """Return HIGH-risk rows sorted by risk_score desc, then ID asc."""
    high_risk = scored_df[scored_df["risk_level"] == "HIGH"].copy()
    return high_risk.sort_values(
        by=["risk_score", "ID"],
        ascending=[False, True],
    ).reset_index(drop=True)


if __name__ == "__main__":
    raw_df = load_transactions(DEFAULT_DATA_PATH)
    scored_df = score_transactions(raw_df)
    print(format_transactions_table(scored_df))

    review_queue = get_review_queue(scored_df)
    queue_ids = ", ".join(review_queue["ID"].tolist()) or "None"
    print(f"\nHigh-risk review queue: {queue_ids}")
    if not review_queue.empty:
        print(review_queue.to_string(index=False))
