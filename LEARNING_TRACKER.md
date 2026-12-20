# Learning Tracker

| Concept | Ticket where it appeared | Knowledge (I can explain it) | Experience (I tried an example) | Expertise (I used it in the project, where) | Status |
| --- | --- | --- | --- | --- | --- |
| Named constants for business rules | T1 | Partial (explained `UPPER_CASE` rules; Q2 trace needed correction) | Not yet (`examples/shipping_rule.py` pending) | Built via `BUILD MODE` in `risk_monitor.py` (thresholds, points, cutoffs) | Learning |
| DataFrame vs CSV (memory vs disk) | T2 | Partial (recapped `read_csv` → RAM; flipped `to_csv` direction once) | Not yet (`examples/df_memory_check.py` pending) | Built via `BUILD MODE` in `risk_monitor.py` (`load_transactions`, `score_transactions`) | Learning |
| Formatting output (display vs data) | T3 | Partial (spotted `"15,000"` is text; needed correction on `int→str`, INR, and text sort bug) | Not yet (`examples/format_table_demo.py` pending) | Built via `BUILD MODE` in `risk_monitor.py` (`format_transactions_table`) | Learning |
| Filtering & multi-column sorting (tie-breaks) | T4 | Good (explained `ascending` booleans accurately; traced `[True, True]` correctly) | Not yet (`examples/filter_sort_demo.py` pending) | Built via `BUILD MODE` in `risk_monitor.py` (`get_review_queue`) | Learning |
| Safe aggregation & division guard (`value_counts`, `.loc.sum`, `0`-guard) | T5 | Good (caught `KeyError`; clarified it comes from `counts[...]`, not `read_csv`) | Earned solo `AC` on T5.1, T5.3, T5.4 (T5.2 algorithm solo, syntax assisted) | Wired user's functions into `build_summary` in `risk_monitor.py` | Learning |
| Top-1 tie-break lookup & normalized ID search | T6 | Explain-back skipped | Earned solo `AC` on T6.1 (`get_highest_value_transaction`); T6.2 syntax corrected after 2 tries | Wired into `risk_monitor.py` (`get_highest_value_transaction`, `search_transaction_by_id`) | Learning |
