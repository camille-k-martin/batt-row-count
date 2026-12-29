import csv, os, sys
import pyarrow.parquet as pq
paths = sorted(p for p in os.environ.get("BATT_PARQUET", "").split(":") if p)
w = csv.writer(sys.stdout)
w.writerow(["file", "rows"])
for p in paths:
    meta = pq.read_metadata(p)
    w.writerow([p, meta.num_rows])