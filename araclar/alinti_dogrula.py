"""Okuma notundaki alıntılar makalede gerçekten geçiyor mu?

Not biçimi (sablonlar/okuma_talimati.md):  QUOTE: "birebir cümle" (s3)

Durumlar:
    BULUNDU      alıntı yazılan sayfada (ya da komşu sayfaya taşarak) geçiyor
    BASKA_SAYFA  alıntı makalede var ama yazılan sayfada değil
    KISA         alıntı doğrulanamayacak kadar kısa
    YOK          alıntı makalede bulunamadı; kanıt sayma

Yalnız varlığı denetler. İddianın alıntıdan çıkıp çıkmadığına sen bakmalısın.
Karşılaştırma harf ve rakam üzerinden yapılır: boşluk, noktalama ve % ile µ gibi işaretler atılır, birimleri ayrıca kontrol et.

Kullanım:
    python alinti_dogrula.py --pdf makale.pdf --okuma okuma.md          (pip install pypdf)
    python alinti_dogrula.py --metin makale.txt --okuma okuma.md        ([sN] sayfa işaretli düz metin)
"""
from __future__ import annotations

import argparse
import re
import unicodedata
from pathlib import Path

EN_AZ = 25
ALINTI = re.compile(r'^[ \t]*QUOTE:[ \t]*"(.+?)"[ \t]*(?:\(s\.?[ \t]*(\d+)\))?[ \t]*$', re.M | re.S)


def anahtar(metin: str) -> str:
    """Satır sonu tiresi, bitişik harf, boşluk ve noktalama farklarını siler."""
    metin = unicodedata.normalize("NFKC", metin)
    metin = re.sub(r"[-\u00ad\u2010]\s*\n\s*", "", metin)
    return "".join(c for c in metin.casefold() if c.isalnum())


def pdf_sayfalari(yol: Path) -> list[str]:
    from pypdf import PdfReader
    return [s.extract_text() or "" for s in PdfReader(str(yol)).pages]


def metin_sayfalari(metin: str) -> list[str]:
    parcalar = re.split(r"(?m)^\[s(\d+)\][ \t]*", metin)
    if len(parcalar) == 1:
        return [metin]
    sayfalar = {int(parcalar[i]): parcalar[i + 1] for i in range(1, len(parcalar), 2)}
    return [sayfalar.get(i, "") for i in range(1, max(sayfalar) + 1)]


def dogrula(alinti: str, sayfa: int | None, sayfalar: list[str]) -> str:
    a = anahtar(alinti)
    if len(a) < EN_AZ:
        return "KISA"
    anahtarlar = [anahtar(s) for s in sayfalar]
    if a not in "".join(anahtarlar):
        return "YOK"
    if sayfa is None:
        return "BULUNDU"
    if not 1 <= sayfa <= len(anahtarlar):
        return "BASKA_SAYFA"
    i = sayfa - 1
    # Sayfa sınırını aşan alıntı için komşu sayfayla birleşik metne de bakılır; yalnız komşuda duran sayılmaz.
    if a in anahtarlar[i]:
        return "BULUNDU"
    for sol, sag in ((i - 1, i), (i, i + 1)):
        if 0 <= sol and sag < len(anahtarlar) and a in anahtarlar[sol] + anahtarlar[sag] \
                and a not in anahtarlar[sol] and a not in anahtarlar[sag]:
            return "BULUNDU"
    return "BASKA_SAYFA"


def denetle(okuma: str, sayfalar: list[str]) -> list[tuple[str, int | None, str]]:
    sonuc = [(dogrula(m[1], int(m[2]) if m[2] else None, sayfalar), int(m[2]) if m[2] else None, m[1])
             for m in ALINTI.finditer(okuma)]
    # Biçimi bozuk QUOTE satırı sessizce atlanmasın.
    if len(sonuc) != len(re.findall(r"(?m)^[ \t]*QUOTE:", okuma)):
        raise ValueError("Bazı QUOTE satırları okunamadı; biçimi kontrol et: QUOTE: \"…\" (s3)")
    return sonuc


def main() -> int:
    ap = argparse.ArgumentParser(description="Alıntıları makale metninde ara")
    kaynak = ap.add_mutually_exclusive_group(required=True)
    kaynak.add_argument("--pdf", type=Path)
    kaynak.add_argument("--metin", type=Path)
    ap.add_argument("--okuma", type=Path, required=True)
    a = ap.parse_args()
    sayfalar = pdf_sayfalari(a.pdf) if a.pdf else metin_sayfalari(a.metin.read_text(encoding="utf-8-sig"))
    if not anahtar("".join(sayfalar)):
        raise SystemExit("Makaleden metin çıkmadı (taranmış PDF olabilir; önce OCR gerekir).")
    sonuc = denetle(a.okuma.read_text(encoding="utf-8-sig"), sayfalar)
    if not sonuc:
        raise SystemExit("Notta hiç QUOTE satırı yok; doğrulama yapılmadı.")
    sayim = {d: sum(s[0] == d for s in sonuc) for d in ("BULUNDU", "BASKA_SAYFA", "KISA", "YOK")}
    for durum, sayfa, alinti in sonuc:
        if durum != "BULUNDU":
            print(f"{durum:<12} s{sayfa or '?'}  {alinti[:90]}")
    print(f"alıntı {len(sonuc)} · " + " · ".join(f"{k} {v}" for k, v in sayim.items()))
    return 1 if sayim["YOK"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
