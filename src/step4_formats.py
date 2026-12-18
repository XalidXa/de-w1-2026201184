import duckdb, time, os, statistics, sys
import pandas as pd
import pyarrow.parquet as pq

ID = sys.argv[1]
csv_path = f"sales_{ID}.csv"

# Təmiz cədvəl: amount həmişə ədəd (vergüllər düzəldilib)
rel = duckdb.sql(f"""
    SELECT id, category, store,
           CAST(replace(amount, ',', '.') AS DOUBLE) AS amount,
           sold_at
    FROM read_csv('{csv_path}', header=true, types={{'amount':'VARCHAR'}})
""")
tbl = rel.to_arrow_table() if hasattr(rel, "to_arrow_table") else rel.fetch_arrow_table()
df = tbl.to_pandas()

def med3(fn):
    ts = []
    for _ in range(3):
        t = time.perf_counter()
        fn()
        ts.append(time.perf_counter() - t)
    return statistics.median(ts)

paths = {
    "jsonl": f"sales_{ID}.jsonl",
    "parquet_snappy": f"sales_{ID}_snappy.parquet",
    "parquet_zstd": f"sales_{ID}_zstd.parquet",
}

writers = {
    "jsonl": lambda: df.to_json(paths["jsonl"], orient="records", lines=True, force_ascii=False),
    "parquet_snappy": lambda: pq.write_table(tbl, paths["parquet_snappy"], compression="snappy"),
    "parquet_zstd": lambda: pq.write_table(tbl, paths["parquet_zstd"], compression="zstd"),
}
full = {
    "jsonl": lambda: pd.read_json(paths["jsonl"], lines=True),
    "parquet_snappy": lambda: pq.read_table(paths["parquet_snappy"]),
    "parquet_zstd": lambda: pq.read_table(paths["parquet_zstd"]),
}
only_amount = {
    # JSONL-da sütun seçmək olmur: hamısını oxuyub sonra amount götürürük
    "jsonl": lambda: pd.read_json(paths["jsonl"], lines=True)["amount"],
    "parquet_snappy": lambda: pq.read_table(paths["parquet_snappy"], columns=["amount"]),
    "parquet_zstd": lambda: pq.read_table(paths["parquet_zstd"], columns=["amount"]),
}

print("CSV MB:", round(os.path.getsize(csv_path) / 1e6, 1))
for k in paths:
    w = med3(writers[k])
    mb = os.path.getsize(paths[k]) / 1e6
    f_ = med3(full[k])
    a_ = med3(only_amount[k])
    print(f"{k}: {mb:.1f} MB | yazma {w:.2f}s | tam oxu {f_:.2f}s | yalnız amount {a_:.2f}s")