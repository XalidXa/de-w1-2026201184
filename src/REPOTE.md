# Həftə 1 — Hesabat (ID: 2026201184)

**Data:** sales_2026201184.csv, ___ sətir, ___ MB.

## (a) Ən səmərəli format

| Format | Ölçü (MB) | Yazma (s) | Tam oxu (s) | Yalnız amount (s) |
|---|---|---|---|---|
| CSV | ___ | – | – | – |
| JSONL | ___ | ___ | ___ | ___ |
| Parquet snappy | ___ | ___ | ___ | ___ |
| Parquet zstd | ___ | ___ | ___ | ___ |

Mənim datamda ən səmərəli format Parquet-___ oldu: ___ MB, yəni CSV-dən ___ dəfə,
JSONL-dən ___ dəfə kiçik. Yalnız amount oxumaq JSONL-da ___ s, Parquet-də ___ s çəkdi.
JSONL CSV-dən böyükdür, çünki hər sətirdə sütun adları təkrar yazılır. Parquet isə
sütun-sütun saxlayır, category/store üçün dictionary encoding işləyir, amount 8 baytlıq
ikili ədəddir. Qeyd: müddətlər 3 ölçmənin medianıdır, ilk oxumadan sonra fayl OS keşinə düşür.

**Üç üsul:**

| Üsul | Müddət (s) | Peak yaddaş (MB) | Nəticə |
|---|---|---|---|
| Generator (csv) | ___ | ___ | eyni |
| pandas chunksize | ___ | ___ | eyni |
| DuckDB | ___ | ___ | eyni |

Yaddaş hər skript ayrı prosesdə işlədilərək psutil ilə prosesin peak RSS-i kimi ölçüldü.
Step 3-də tracemalloc ilə Python yaddaşı: ___ MB. Fərq: ___ (varsa səbəbi: float toplama sırası).

## (b) Store sütunundakı vergül

`Bakı, Nərimanov` CSV-də qoşa dırnaq içində saxlanılıb:
`___ (Select-String nəticəsini bura yaz)`.
Oxuyucu dırnaq içindəki vergülü ayırıcı yox, mətnin hissəsi sayır (RFC 4180),
ona görə sütunlar sürüşmür. Yazan tərəf (csv.writer) dırnağı avtomatik qoyur.

## (c) Çevrilməyən sətirlər

- Sayı: ___ (ümumi sətirlərin ___ %-i), nümunələr: ___
- Səbəb: generator ~0.3% halda məbləği `12,34` (onluq vergül) yazır, `float()` bunu qəbul etmir.
- Emal: `,` → `.` ilə əvəz edib hesaba qatdım, atmadım.
- Təsir: bu sətirlərin cəmi ___ idi, ümumi cəmin ___ %-i. Atsaydım, cəm bu qədər azalardı.

## Maraqlı məsləhətlər

1. **Seçdiyim alət 1:** ___ — öyrəndim: ___ (bir cümlə).
2. **Seçdiyim alət 2:** ___ — öyrəndim: ___ (bir cümlə).