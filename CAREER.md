# Career Tracker — SmartCart Transaction Risk Monitoring System

> Ratings and resume claims stay strictly honest and verified against what is built and tested in this repo.

## Checkpoint 1 (after T3)

- **Resume bullet:** Built a modular Python and Pandas transaction risk scoring pipeline that loads CSV records, applies configurable rule constants to compute 0–5 risk scores across 8 synthetic transactions (ignoring payment status), and formats an index-free INR report table matching all expected outputs.
- **Interview question:** Why do you format currency values (e.g., `15000` → `"15,000"`) on a display copy instead of modifying the main DataFrame?
  - **Model answer:** Formatting turns numbers into strings, which breaks later calculations and sorting — summing concatenates text and sorting compares alphabetically (`"800"` > `"20,000"`). Keeping raw values numeric in the working DataFrame and formatting only at presentation time keeps reporting accurate and reusable.
- **Skill (honest rating):** `Pandas DataFrames (CSV loading, apply, display formatting)` — **Knowledge** *(code produced in BUILD MODE; practice explain-back and small `examples/` runs to move toward Experience/Expertise)*.
