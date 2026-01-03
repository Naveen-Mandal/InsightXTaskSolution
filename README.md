A system log contains event_id, event_type, and timestamp, but the timeline is corrupted: duplicates exist and timestamps appear out of order. The task is to rebuild a logically consistent timeline, visualize before/after, and compute time-gap metrics.

What this solution does
Loads and inspects the dataset (shape, head, info, missing values).

Finds and reports:

Exact duplicate rows

Duplicate event_ids

Backward timestamp jumps in raw order

Cleans the timeline:

Drops invalid timestamps (if any)

Removes exact duplicate rows

Keeps the earliest timestamp per event_id (treating event_id as unique event key)

Sorts by timestamp (tie-breaker: event_id) for stable chronological order

Produces:

Plot 1: Raw event index vs timestamp

Plot 2: Cleaned event index vs timestamp

Computes:

Average time gap between consecutive events

Longest time gap between consecutive events

Saves cleaned file: ps2_cleaned_timeline.csv
