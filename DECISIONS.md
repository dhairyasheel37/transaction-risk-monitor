# Design Decisions

## ADR-001: Payment status is excluded from risk scoring
- **Ticket:** T1
- **Decision:** `score_transaction(amount, failed_logins, device)` does not accept or use `status`.
- **Why:** Payment outcome (`SUCCESS`, `FAILED`, `PENDING`) is independent of security risk. A `SUCCESS` payment can still be `HIGH` risk (e.g., `TX105`: INR 10,000, 3 failed logins, score 4). `HIGH` triggers manual review, not automatic fraud labeling.

## ADR-002: Business rules stored as module-level constants
- **Ticket:** T1
- **Decision:** Thresholds, points, device trigger (`"NEW"`), and risk-level cutoffs are defined as `UPPER_CASE` constants at the top of `risk_monitor.py`.
- **Why:** Avoids magic numbers inside scoring logic so policy changes happen in one auditable place.
