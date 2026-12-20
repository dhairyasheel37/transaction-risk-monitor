# Career Tracker — SmartCart Transaction Risk Monitoring System

> Ratings and resume claims stay strictly honest and verified against what is built and tested in this repo.

## Checkpoint 1 (after T3)

- **Resume bullet:** Built a modular Python and Pandas transaction risk scoring pipeline that loads CSV records, applies configurable rule constants to compute 0–5 risk scores across 8 synthetic transactions (ignoring payment status), and formats an index-free INR report table matching all expected outputs.
- **Interview question:** Why do you format currency values (e.g., `15000` → `"15,000"`) on a display copy instead of modifying the main DataFrame?
  - **Model answer:** Formatting turns numbers into strings, which breaks later calculations and sorting — summing concatenates text and sorting compares alphabetically (`"800"` > `"20,000"`). Keeping raw values numeric in the working DataFrame and formatting only at presentation time keeps reporting accurate and reusable.
- **Skill (honest rating):** `Pandas DataFrames (CSV loading, apply, display formatting)` — **Knowledge** *(code produced in BUILD MODE; practice explain-back and small `examples/` runs to move toward Experience/Expertise)*.

## Checkpoint 2 (after T6)

- **Resume bullet:** Implemented full core transaction analytics in Python and Pandas — priority review queue (`risk_score` desc, `ID` asc), safe business summary (INR 32,000 successful value, 50% success rate, zero-division guard), status-agnostic highest-value lookup (`TX108`, INR 20,000), and case-insensitive ID search returning clear "Not found" results.
- **Interview question:** Why does finding the highest-value transaction ignore payment status, and how do you handle ties?
  - **Model answer:** Risk monitoring tracks total exposure, not just completed revenue — a `FAILED` INR 20,000 attempt like `TX108` still represents a major event Ops must see. Sorting by `["amount", "ID"]` with `ascending=[False, True]` and taking `.iloc[0]` selects the highest value deterministically and breaks equal-amount ties by lowest ID (after checking `df.empty`).
- **Skill (honest rating):** `Pandas Filtering, Sorting & Aggregation` — **Experience** *(wrote and passed solo `AC` checks on `count_valid`, `successful_payment_value`, `success_rate_percent`, and `get_highest_value_transaction`; still building syntax fluency without hints)*.
