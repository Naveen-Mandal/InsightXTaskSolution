# InsightXTaskSolution
It loads the event log CSV, detects duplicated events and out-of-order timestamps, cleans the timeline using a reproducible strategy (dedupe + stable chronological sorting), generates two required visualizations (raw vs cleaned index–timestamp), and prints key metrics . It also exports the cleaned timeline to ps2_cleaned_timeline.csv.
