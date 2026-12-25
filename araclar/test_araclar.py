"""python -m unittest discover -s araclar"""
import unittest

from alinti_dogrula import denetle, dogrula, metin_sayfalari
from durma_olcutu import durma_p

SAYFALAR = metin_sayfalari(
    "[s1]\nThe density of the samples increased with holding time at every tempera-\nture that was tested.\n"
    "This closing sentence starts on the first page\n[s2]\nand it ends on the second page of the paper.\n"
    "[s3]\nNo further change was observed after sixty minutes of treatment.\n")


class Durma(unittest.TestCase):
    def test_dahil_kesilmediyse_devam(self):
        self.assertGreater(durma_p(1000, [1, 0] * 100, 50), 0.05)

    def test_uzun_bos_seri_durdurur(self):
        self.assertLess(durma_p(1000, [1] * 100 + [0] * 700, 600), 0.05)

    def test_havuz_bittiyse_sifir(self):
        self.assertEqual(durma_p(100, [1] * 10 + [0] * 90, 50), 0.0)

    def test_elle_hesap(self):
        # 10 kayıt, 1 dahil bulundu, son 4'te 0: H0 toplam 2, torbada 7 kayıt ve 1 dahil → C(6,4)/C(7,4) = 3/7
        self.assertAlmostEqual(durma_p(10, [1, 0, 0, 0, 0, 0, 0], 4), 3 / 7)

    def test_gecersiz_girdi(self):
        with self.assertRaises(ValueError):
            durma_p(10, [1, 0], 5)


class Alinti(unittest.TestCase):
    def test_satir_sonu_tiresi(self):
        self.assertEqual(dogrula("holding time at every temperature that was tested", 1, SAYFALAR), "BULUNDU")

    def test_sayfa_siniri(self):
        q = "starts on the first page and it ends on the second page"
        self.assertEqual(dogrula(q, 1, SAYFALAR), "BULUNDU")
        self.assertEqual(dogrula(q, 2, SAYFALAR), "BULUNDU")
        self.assertEqual(dogrula(q, 3, SAYFALAR), "BASKA_SAYFA")

    def test_yanlis_sayfa_ve_uydurma(self):
        self.assertEqual(dogrula("No further change was observed after sixty minutes", 2, SAYFALAR), "BASKA_SAYFA")
        self.assertEqual(dogrula("No further change was observed after ninety minutes", 3, SAYFALAR), "YOK")
        self.assertEqual(dogrula("density", 1, SAYFALAR), "KISA")

    def test_bozuk_bicim_sessizce_atlanmaz(self):
        iyi = 'QUOTE: "No further change was observed after sixty minutes" (s3)\n'
        self.assertEqual(denetle(iyi, SAYFALAR)[0][0], "BULUNDU")
        with self.assertRaises(ValueError):
            denetle(iyi + "QUOTE: tırnaksız cümle\n", SAYFALAR)


if __name__ == "__main__":
    unittest.main()
