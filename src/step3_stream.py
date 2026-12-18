import csv, sys, time, json, tracemalloc
from collections import defaultdict

def read_rows(path):
    with open(path, encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f):
            yield row          # generator: hər dəfə bir sətir verir

def main(path):
    totals = defaultdict(float)
    bad = 0
    bad_sum = 0.0
    examples = []
    tracemalloc.start()
    t0 = time.perf_counter()
    for r in read_rows(path):
        raw = r["amount"]
        try:
            amt = float(raw)
        except ValueError:
            bad += 1
            amt = float(raw.replace(",", "."))   # 12,34 -> 12.34
            bad_sum += amt
            if len(examples) < 5:
                examples.append(raw)
        totals[(r["category"], r["store"])] += amt
    _, peak = tracemalloc.get_traced_memory()
    dt = time.perf_counter() - t0

    total = sum(totals.values())
    print("Çevrilməyən sətir:", bad, "| nümunələr:", examples)
    print("Onların cəmi:", round(bad_sum, 2), "| ümumi cəm:", round(total, 2))
    print("Onların payı: %.4f%%" % (bad_sum / total * 100))
    print(f"Peak yaddaş: {peak/1024/1024:.2f} MB | müddət: {dt:.1f} s")

    out = {f"{c}|{s}": round(v, 2) for (c, s), v in sorted(totals.items())}
    with open("result_stream.json", "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=1)

main(sys.argv[1])