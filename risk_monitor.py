"""SmartCart Technologies — E-commerce Transaction Risk Monitoring System.

T1: Single-transaction risk scoring using named business-rule constants.
T2: Load CSV transactions into a Pandas DataFrame and score all rows.
T3: Format the all-transactions report table without mutating source data.
T4: Build the high-risk review queue (score desc, ID asc tie-break).
T5: Compute and format business summary metrics safely.
T6: Find highest-value transaction and search by transaction ID.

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

STATUS_LABELS = ("SUCCESS", "FAILED", "PENDING")
RISK_LABELS = ("LOW", "MEDIUM", "HIGH")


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


def count_valid(df):
    """Return the number of transaction rows in df."""
    return len(df)


def count_by_label(df, column, labels):
    """Return counts for each label in labels, defaulting missing ones to 0."""
    counts = df[column].value_counts()
    result = {}
    for label in labels:
        result[label] = int(counts.get(label, 0))
    return result


def successful_payment_value(df):
    """Return the total INR amount of SUCCESS transactions."""
    return df.loc[df["status"] == "SUCCESS", "amount"].sum()


def success_rate_percent(success_count, total_count):
    """Return success rate percentage rounded to 1 decimal, safe on 0 rows."""
    if total_count == 0:
        return 0.0

    return round((success_count / total_count) * 100, 1)


def build_summary(scored_df):
    """Assemble business summary metrics from scored transactions."""
    valid_count = count_valid(scored_df)
    status_counts = count_by_label(scored_df, "status", STATUS_LABELS)
    risk_counts = count_by_label(scored_df, "risk_level", RISK_LABELS)
    success_value = float(successful_payment_value(scored_df))
    success_rate = success_rate_percent(status_counts["SUCCESS"], valid_count)

    return {
        "valid_count": valid_count,
        "status_counts": status_counts,
        "successful_value": success_value,
        "success_rate": success_rate,
        "risk_counts": risk_counts,
    }


def format_summary(summary):
    """Return a clean human-readable business summary string."""
    sc = summary["status_counts"]
    rc = summary["risk_counts"]
    rate_text = f"{summary['success_rate']:g}"
    return "\n".join(
        [
            (
                f"Valid transactions: {summary['valid_count']} | "
                f"Successful: {sc['SUCCESS']} | Failed: {sc['FAILED']} | Pending: {sc['PENDING']}"
            ),
            (
                f"Successful payment value: INR {summary['successful_value']:,.0f} | "
                f"Success rate: {rate_text}%"
            ),
            f"Low: {rc['LOW']} | Medium: {rc['MEDIUM']} | High: {rc['HIGH']}",
        ]
    )


def get_highest_value_transaction(df):
    """Return the highest-value row regardless of status (tie: lowest ID)."""
    if df.empty:
        return None

    result = df.sort_values(
        by=["amount", "ID"],
        ascending=[False, True],
    ).iloc[0]

    return result


def search_transaction_by_id(df, tx_id):
    """Return the matching transaction row for tx_id, or None if not found."""
    if df.empty or tx_id is None:
        return None

    target = str(tx_id).strip().upper()
    if not target:
        return None

    matches = df[df["ID"].astype(str).str.strip().str.upper() == target]
    if matches.empty:
        return None

    return matches.iloc[0]


def format_search_result(tx_id, record):
    """Format a transaction lookup result with a clear Not found message."""
    if record is None:
        return f"Search {tx_id}: Not found"
    return f"Search {record['ID']}: Score {record['risk_score']}, {record['risk_level']}"


if __name__ == "__main__":
    raw_df = load_transactions(DEFAULT_DATA_PATH)
    scored_df = score_transactions(raw_df)
    print(format_transactions_table(scored_df))

    review_queue = get_review_queue(scored_df)
    queue_ids = ", ".join(review_queue["ID"].tolist()) or "None"
    print(f"\nHigh-risk review queue: {queue_ids}")
    if not review_queue.empty:
        print(review_queue.to_string(index=False))

    summary = build_summary(scored_df)
    print("\n" + format_summary(summary))

    highest = get_highest_value_transaction(scored_df)
    if highest is not None:
        print(f"Highest-value transaction: {highest['ID']} (INR {highest['amount']:,.0f})")
    else:
        print("Highest-value transaction: None")

    for query_id in ("TX103", "TX999"):
        found = search_transaction_by_id(scored_df, query_id)
        print(format_search_result(query_id, found))
