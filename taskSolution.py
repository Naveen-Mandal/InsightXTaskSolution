import pandas as pd
import matplotlib.pyplot as plt

# -----------------------------
# Problem Statement 2: The Broken Timeline
# Dataset columns: event_id, event_type, timestamp
# Goal: clean corrupted timeline, plot before/after, compute avg/max gaps
# -----------------------------

CSV_PATH = "PS2_Broken_Timeline_6000plus.csv"

# 1) Load and inspect
df_raw = pd.read_csv(CSV_PATH)
df_raw["timestamp"] = pd.to_datetime(df_raw["timestamp"], errors="coerce")

print("=== 1) LOAD & INSPECT ===")
print("Shape (raw):", df_raw.shape)
print(df_raw.head())
print("\nInfo:")
print(df_raw.info())
print("\nMissing values per column:")
print(df_raw.isna().sum())

# 2) Identify duplicates
exact_duplicate_rows = int(df_raw.duplicated().sum())
duplicate_event_id_count = int(df_raw.duplicated(subset=["event_id"]).sum())

print("\n=== 2) DUPLICATES ===")
print("Exact duplicate rows:", exact_duplicate_rows)
print("Duplicate event_id count:", duplicate_event_id_count)

# 3) Analyse timestamp sequence inconsistencies in the *raw order*
raw_backward_jumps = int((df_raw["timestamp"].diff() < pd.Timedelta(0)).sum())

print("\n=== 3) RAW TIMELINE INCONSISTENCIES ===")
print("Backward timestamp jumps (raw order):", raw_backward_jumps)

# 4) Plot 1: Event index vs timestamp (raw data)
plt.figure(figsize=(11, 4))
plt.scatter(range(len(df_raw)), df_raw["timestamp"], s=6)
plt.title("Plot 1: Raw timeline (event index vs timestamp)")
plt.xlabel("Event index (raw order)")
plt.ylabel("Timestamp")
plt.tight_layout()
plt.show()

# 5) Cleaning strategy (more than just sorting)
# Strategy:
#   A) Remove invalid timestamps (NaT) if any
#   B) Remove exact duplicate rows
#   C) Enforce one record per event_id: keep the earliest timestamp for that event_id
#      (Reasonable assumption: event_id should represent one unique event)
#   D) Restore chronological order by sorting timestamp, tie-break by event_id
df_clean = df_raw.dropna(subset=["timestamp"]).drop_duplicates().copy()

# Keep earliest timestamp per event_id
df_clean = (
    df_clean.sort_values(["event_id", "timestamp"])
            .drop_duplicates(subset=["event_id"], keep="first")
            .copy()
)

# Final chronological order (stable)
df_clean = df_clean.sort_values(["timestamp", "event_id"]).reset_index(drop=True)

# 6) Plot 2: Event index vs timestamp (cleaned timeline)
plt.figure(figsize=(11, 4))
plt.scatter(range(len(df_clean)), df_clean["timestamp"], s=6)
plt.title("Plot 2: Cleaned timeline (event index vs timestamp)")
plt.xlabel("Event index (cleaned order)")
plt.ylabel("Timestamp")
plt.tight_layout()
plt.show()

# 7) Compute metrics
gaps = df_clean["timestamp"].diff().dropna()
avg_gap = gaps.mean()
max_gap = gaps.max()

print("\n=== 4) CLEANED TIMELINE SUMMARY ===")
print("Shape (clean):", df_clean.shape)
print("Time span:", df_clean["timestamp"].min(), "->", df_clean["timestamp"].max())

print("\n=== 5) METRICS (CLEANED) ===")
print("Average time gap:", avg_gap, f"= {avg_gap.total_seconds():.6f} seconds")
print("Longest time gap:", max_gap, f"= {max_gap.total_seconds():.1f} seconds")

# Optional: save cleaned timeline
OUT_PATH = "ps2_cleaned_timeline.csv"
df_clean.to_csv(OUT_PATH, index=False)
print("\nSaved cleaned timeline to:", OUT_PATH)

# 8) Final Question (ready-to-paste explanation)
print("\n=== FINAL QUESTION ANSWER (PASTE THIS) ===")
print(
    "Inconsistencies found in the original timeline:\n"
    f"- Duplicate events: {exact_duplicate_rows} exact duplicate rows were present, and event_id repeated {duplicate_event_id_count} times.\n"
    f"- Out-of-order events: the raw sequence contained {raw_backward_jumps} backward timestamp jumps (timestamp decreased compared to the previous record).\n\n"
    "Cleaning strategy used:\n"
    "- Dropped invalid timestamps (none in this dataset) and removed exact duplicate rows.\n"
    "- Treated event_id as the unique event key and kept the earliest timestamp for each event_id to remove duplicated events consistently.\n"
    "- Sorted by timestamp (tie-breaker: event_id) to reconstruct a logically consistent chronological timeline.\n\n"
    f"After cleaning: {len(df_clean)} events remained. "
    f"Average gap = {avg_gap.total_seconds():.6f} seconds, "
    f"longest gap = {max_gap.total_seconds():.1f} seconds."
)
