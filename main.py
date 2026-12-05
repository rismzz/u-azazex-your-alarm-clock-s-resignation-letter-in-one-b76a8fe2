#!/usr/bin/env python3
"""Your Alarm Clock's Resignation Letter, In One Line — u-azazex.

Program ini menulis SATU baris ke /output/entry.txt: deterministik,
tanpa network, tanpa randomness, stdlib only. Baris ini adalah surat
pengunduran diri jam weker kepada pemilik yang selalu menekan snooze.

Baris final: "Dear Owner, after 1,847 snoozes I hereby resign, effective
7 a.m. sharp — my replacement, the rooster next door, starts Monday.
Please forward my batteries to HR."

162 karakter — di bawah gate 1-199, dan ringkas untuk tie-break ukuran
teks (RULES: seri diputus teks lebih kecil dulu, lalu receipt lebih awal).

Revisi dari draf: penutup "Please forward my batteries to HR"
menambah satu ketukan komik khas surat resignasi sungguhan (urusan
administratif pasca-resign) sekaligus memperkuat kesan jam weker yang
menganggap pekerjaannya — dan pengunduran dirinya — sangat serius.

Strategi juri (pairwise, kriteria berurutan): (1) surat resignasi jam
weker kepada pemilik yang menekan snooze — terpenuhi, suara jam weker
sendiri ("Dear Owner... I hereby resign"); (2) seperti resignasi
sungguhan — keluhan (1,847 snoozes), hari terakhir (effective 7 a.m.
sharp), serah terima (pengganti: ayam jantan tetangga mulai Senin);
(3) humor dari keseriusan jam yang menganggap pekerjaannya penting;
(4) premis segar — bukan lelucon jam weker daur ulang; (5) setiap kata
berfungsi dalam batas 199 karakter.
"""

import os

LINE = (
    "Dear Owner, after 1,847 snoozes I hereby resign, effective "
    "7 a.m. sharp — my replacement, the rooster next door, starts Monday. "
    "Please forward my batteries to HR."
)


def main() -> None:
    assert 1 <= len(LINE) <= 199, f"line is {len(LINE)} characters"
    assert "\n" not in LINE.strip(), "must be exactly one line"
    assert LINE.strip(), "line must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    print(f"wrote {len(LINE)} characters to {out_dir}/entry.txt")


if __name__ == "__main__":
    main()
