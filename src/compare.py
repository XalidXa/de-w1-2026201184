import json
a, b, c = (json.load(open(f"result_{n}.json", encoding="utf-8"))
           for n in ("stream", "pandas", "duckdb"))
ok = True
for k in a:
    d1, d2 = abs(a[k] - b[k]), abs(a[k] - c[k])
    flag = d1 < 0.011 and d2 < 0.011
    ok &= flag
    print(f"{k:28} {a[k]:>14} {b[k]:>14} {c[k]:>14}  {'OK' if flag else 'FƏRQ'}")
print("Hamısı eynidir" if ok else "Fərq var!")