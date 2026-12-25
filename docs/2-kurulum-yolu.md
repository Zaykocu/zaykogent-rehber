# Kurulum yolu

Hepsini birden kurma. Her adım tek başına işe yarar; ölçütü tutmadan sonrakine geçme.

## 1. Protokol
`sablonlar/protokol.yaml` dosyasını doldur. En çok düşünülecek yer burasıdır: kriterler muğlaksa model de muğlak karar verir.
- Dahil kriterlerini "zorunlu" ve "destekleyici" diye ayır.
- Dışlama kriterlerine kod ver (E1, E2…); sonra neyin neden elendiğini sayabilirsin.
- Konunun merkezindeki 5–15 makaleyi listele. Birkaçını **aramada kullanmadan** kenara ayır; bunlar kör sınavın olacak.

**Tamam ölçütü:** Kriterleri bilmeyen biri, verdiğin üç örnek özete senin vereceğin kararı verebiliyor.

## 2. Arama
[OpenAlex](https://openalex.org) iyi bir başlangıçtır: geniş kapsamlı ve programla sorgulanabilir. Güncel kota ve anahtar koşullarına kendi
sitesinden bak. Üç kol kur: anahtar kelime, atıf (bilinen makalelerin kaynakları ve onlara atıf yapanlar), yazar/grup.
- Her terimi toplu aramaya katmadan önce sonuç sayısını yokla.
- Fiili aç, çapayı sabitle: `powder bed (sintering OR melting OR processing) carbide`.

**Tamam ölçütü:** Kenara ayırdığın makalelerin kaçının bulunduğunu sayı olarak biliyorsun, kaçanların nedenini de.

## 3. Eleme
Önce özet boşluklarını başka kaynaklardan tamamla. Sonra `sablonlar/eleme_talimati.md` ile 50'şer kayıtlık dilimler koş.
- Önce 30–50 kaydı **kendin** etiketle, modelin etiketlerini görmeden. Sonra karşılaştır.
- Kaçırdıklarına bak, talimatı düzelt, **yeni** bir örnekte tekrar sına.

**Tamam ölçütü:** Kaçırma oranını güven aralığıyla söyleyebiliyorsun.

## 4. Durma
Kayıtları ilgi sırasına diz, sabit boyda partilerle ele (ör. 200). Parti boyunu ve hedefi **başlamadan önce** protokole yaz.

```bash
python araclar/durma_olcutu.py --havuz 5000 --kararlar kararlar.csv --parti 200 --hedef 0.95
```

"Durulabilir" çıkınca kalan havuzdan rastgele 100 kayıt seçip ele. Beklenenden fazla dahil çıkıyorsa durma.

**Tamam ölçütü:** Tezine "taramayı şu ölçütle durdurduk" diye yazabileceğin bir cümlen var.

## 5. Okuma ve doğrulama
Önce **bir** makaleyi kendin oku ve şablona göre doldur. Sonra aynı makaleyi modele okut, karşılaştır.

```bash
python araclar/alinti_dogrula.py --pdf pdf/CAND-000001.pdf --okuma okuma/CAND-000001.md
```

10 makalede sorunsuzsa ölçekle. Her makaleyi derin okutma: önce kısa bir süzgeç sorusu sor (ilgi 0–3), yalnız 2 ve 3'leri okut.

**Tamam ölçütü:** Bulunamayan alıntı sıfır ya da her birinin nedeni biliniyor.

## 6. Sentez ve tez
Doğrulanmış okumalardan `sablonlar/makale_karti.md` biçiminde kartlar üret. Sonra belirli bir **soru** için sentez iste; "konuyu özetle"
deme. En değerli bölüm çoğu zaman "boşluklar"dır: tezinin yeri orasıdır.

**Tamam ölçütü:** Sentezden rastgele seçtiğin üç cümleyi makaledeki yerine kadar izleyebiliyorsun ve anlam tutuyor.

## Büyütürken
- Birden fazla model kullanacaksan kimin neyi yaptığını tek dosyada yaz. Aynı dosyaya aynı anda iki ajan yazmasın.
- Çalışan bir modeli sırf yenisi çıktı diye değiştirme. Değiştireceksen aynı makalelerde kör karşılaştır.
- Bir özellik eklemeden önce "bugün hangi somut sorunu çözüyor?" diye sor.
