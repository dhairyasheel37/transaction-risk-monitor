# Design Decisions

## ADR-001: Payment status is excluded from risk scoring
- **Ticket:** T1
- **Decision:** `score_transaction(amount, failed_logins, device)` does not accept or use `status`.
- **Why:** Payment outcome (`SUCCESS`, `FAILED`, `PENDING`) is independent of security risk. A `SUCCESS` payment can still be `HIGH` risk (e.g., `TX105`: INR 10,000, 3 failed logins, score 4). `HIGH` triggers manual review, not automatic fraud labeling.

## ADR-002: Business rules stored as module-level constants
- **Ticket:** T1
- **Decision:** Thresholds, points, device trigger (`"NEW"`), and risk-level cutoffs are defined as `UPPER_CASE` constants at the top of `risk_monitor.py`.
- **Why:** Avoids magic numbers inside scoring logic so policy changes happen in one auditable place.

## ADR-003: Keep raw CSV read-only and reuse `score_transaction` via `apply(axis=1)`
- **Ticket:** T2
- **Decision:** `load_transactions()` reads CSV into memory without modifying it; `score_transactions()` works on `df.copy()` and calls `score_transaction` row by row.
- **Why:** Raw payment data stays intact for audits and re-runs if rules change. `apply(axis=1)` keeps a single source of truth for scoring rules (at larger scale, vectorization would replace it for speed).

## ADR-004: Review queue tie-break uses `ID` ascending (per spec)
- **Ticket:** T4
- **Decision:** `get_review_queue()` filters `risk_level == "HIGH"` and sorts by `risk_score` descending, then `ID` ascending.
- **Why:** Matches the challenge specification deterministically for fixed-width IDs (`TX101`–`TX108`). In production, Ops might prefer `amount` descending (largest rupee exposure first) or `SUCCESS` before `FAILED` (stock/chargeback risk before shipment).
