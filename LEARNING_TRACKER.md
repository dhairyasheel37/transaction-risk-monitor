# Learning Tracker

| Concept | Ticket where it appeared | Knowledge (I can explain it) | Experience (I tried an example) | Expertise (I used it in the project, where) | Status |
| --- | --- | --- | --- | --- | --- |
| Named constants for business rules | T1 | Partial (explained `UPPER_CASE` rules; Q2 trace needed correction) | Not yet (`examples/shipping_rule.py` pending) | Built via `BUILD MODE` in `risk_monitor.py` (thresholds, points, cutoffs) | Learning |
| DataFrame vs CSV (memory vs disk) | T2 | Partial (recapped `read_csv` → RAM; flipped `to_csv` direction once) | Not yet (`examples/df_memory_check.py` pending) | Built via `BUILD MODE` in `risk_monitor.py` (`load_transactions`, `score_transactions`) | Learning |
| Formatting output (display vs data) | T3 | Partial (spotted `"15,000"` is text; needed correction on `int→str`, INR, and text sort bug) | Not yet (`examples/format_table_demo.py` pending) | Built via `BUILD MODE` in `risk_monitor.py` (`format_transactions_table`) | Learning |
| Filtering & multi-column sorting (tie-breaks) | T4 | Good (explained `ascending` booleans accurately; traced `[True, True]` correctly) | Not yet (`examples/filter_sort_demo.py` pending) | Built via `BUILD MODE` in `risk_monitor.py` (`get_review_queue`) | Learning |
