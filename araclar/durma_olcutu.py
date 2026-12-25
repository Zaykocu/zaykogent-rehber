"""Taramayı bırakabilir miyim? Hipergeometrik durma sınaması.

Yöntem: Callaghan ve Müller-Hansen (2020), Systematic Reviews 9:273.
Sınanan varsayım (H0): hedeflenen yakalama oranına henüz ULAŞILMADI. p < alfa ise bu varsayım reddedilir.

Kayıtlar ilgi sırasıyla elenmişse hesap temkinlidir (geç durmaya meyleder). Parti boyunu elemeden ÖNCE sabitle;
en iyi görünen parti boyunu sonradan seçmek p-değerini geçersiz kılar.

Kullanım:
    python durma_olcutu.py --havuz 5000 --kararlar kararlar.csv --parti 200 --hedef 0.95
CSV, eleme sırasında olmalı ve bir `karar` sütunu taşımalı; "dahil" dışındaki her değer dahil sayılmaz.
"""
from __future__ import annotations

import argparse
import csv
import math
from math import comb


def durma_p(havuz: int, kararlar: list[int], parti: int, hedef: float = 0.95) -> float:
    """Son partide bu kadar az dahil görmenin H0 altındaki olasılığı."""
    n = len(kararlar)
    if not 0 < hedef <= 1:
        raise ValueError("hedef 0 ile 1 arasında olmalı")
    if not 0 < parti <= n or n > havuz:
        raise ValueError("0 < parti <= elenen <= havuz olmalı")
    if any(k not in (0, 1) for k in kararlar):
        raise ValueError("kararlar yalnız 0 ve 1 içermeli")
    bulunan, son = sum(kararlar), sum(kararlar[-parti:])
    # Hedefe ulaşılmadıysa havuzdaki toplam dahil sayısı en az bu kadardır.
    h0_toplam = math.floor(bulunan / hedef + 1e-9) + 1
    torba = havuz - (n - parti)                 # son partiden önce elenmemiş kayıtlar
    torba_dahil = h0_toplam - (bulunan - son)   # H0'a göre o torbadaki dahiller
    if h0_toplam - bulunan > havuz - n:
        return 0.0                              # kalan kayıtlar H0'ı karşılamaya yetmiyor
    toplam = comb(torba, parti)
    return sum(comb(torba_dahil, x) * comb(torba - torba_dahil, parti - x) for x in range(son + 1)) / toplam


def main() -> None:
    ap = argparse.ArgumentParser(description="Hipergeometrik durma sınaması")
    ap.add_argument("--havuz", type=int, required=True, help="toplam aday sayısı (elenen + elenmeyen)")
    ap.add_argument("--kararlar", required=True, help="eleme sırasında CSV")
    ap.add_argument("--sutun", default="karar")
    ap.add_argument("--parti", type=int, default=200)
    ap.add_argument("--hedef", type=float, default=0.95)
    ap.add_argument("--alfa", type=float, default=0.05)
    a = ap.parse_args()
    with open(a.kararlar, encoding="utf-8-sig", newline="") as f:
        satirlar = list(csv.DictReader(f))
    if not satirlar or a.sutun not in satirlar[0]:
        raise SystemExit(f"'{a.sutun}' sütunu bulunamadı ya da dosya boş.")
    kararlar = [int(r[a.sutun].strip().casefold() == "dahil") for r in satirlar]
    p = durma_p(a.havuz, kararlar, a.parti, a.hedef)
    print(f"elenen {len(kararlar)}/{a.havuz} · dahil {sum(kararlar)} · son {a.parti} kayıtta {sum(kararlar[-a.parti:])}")
    print(f"p = {p:.4f} · hedef %{a.hedef * 100:g} · {'DURULABİLİR' if p < a.alfa else 'DEVAM'}")


if __name__ == "__main__":
    main()
