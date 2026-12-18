import pandas as pd, sys, time, json
from collections import defaultdict

path = sys.argv[1]
totals = defaultdict(float)
bad = 0
t0 = time.perf_counter()

for ch in pd.read_csv(path, chunksize=100_000, dtype={"amount": str}):
    bad += int(ch["amount"].str.contains(",", regex=False).sum())
    ch["amount"] = ch["amount"].str.replace(",", ".", regex=False).astype(float)
    for k, v in ch.groupby(["category", "store"])["amount"].sum().items():
        totals[k] += v

print(f"pandas: bad={bad} | {time.perf_counter()-t0:.1f}s")
with open("result_pandas.json", "w", encoding="utf-8") as f:
    json.dump({f"{c}|{s}": round(v, 2) for (c, s), v in sorted(totals.items())},
              f, ensure_ascii=False, indent=1)