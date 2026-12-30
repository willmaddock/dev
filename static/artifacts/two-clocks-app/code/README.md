# Two Clocks, One Breath: run it yourself
    pip install -r requirements.txt
    python source/obs_trace.py
Expected output is in source/obs_trace_output.txt.
The other scripts read files from the current folder:
    cd source/original
    python run.py        # fits; rewrites breath_table.csv
    python use_tool.py   # scores by Breath level
    python check.py      # numeric and leave-one-out checks

The labels organize checkpoints; the two physical models supply the ages.
Data provenance and covariance are not yet confirmed. 30.54 Gyr is a local refit, not a measurement.
