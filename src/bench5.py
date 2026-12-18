import subprocess, sys, time, statistics, psutil

def run(cmd):
    t0 = time.perf_counter()
    p = subprocess.Popen(cmd, stdout=subprocess.DEVNULL)
    ps = psutil.Process(p.pid)
    peak = 0
    while p.poll() is None:
        try:
            peak = max(peak, ps.memory_info().rss)
        except psutil.Error:
            break
        time.sleep(0.05)
    return time.perf_counter() - t0, peak / 1024 / 1024

csv = sys.argv[1]
scripts = {
    "generator (csv)": "../src/step3_stream.py",
    "pandas chunksize": "../src/step5_pandas.py",
    "duckdb": "../src/step5_duckdb.py",
}
for name, s in scripts.items():
    res = [run([sys.executable, s, csv]) for _ in range(3)]
    print(f"{name:18} müddət (median): {statistics.median(r[0] for r in res):.1f}s | "
          f"peak yaddaş: {max(r[1] for r in res):.0f} MB")