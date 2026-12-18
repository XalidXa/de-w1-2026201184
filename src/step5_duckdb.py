import duckdb, sys, time, json

path = sys.argv[1]
t0 = time.perf_counter()
rows = duckdb.sql(f"""
    SELECT category, store,
           SUM(CAST(replace(amount, ',', '.') AS DOUBLE)) AS s
    FROM read_csv('{path}', header=true, types={{'amount':'VARCHAR'}})
    GROUP BY 1, 2
    ORDER BY 1, 2
""").fetchall()

print(f"duckdb: {time.perf_counter()-t0:.1f}s")
with open("result_duckdb.json", "w", encoding="utf-8") as f:
    json.dump({f"{c}|{s}": round(v, 2) for c, s, v in rows},
              f, ensure_ascii=False, indent=1)