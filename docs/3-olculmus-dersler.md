# Ölçülmüş dersler

Sayılar tek bir projeden (malzeme bilimi, yaklaşık 6.200 aday) ve 2026'nın ikinci yarısındaki modellerden geliyor. **Sayıları değil
yöntemi al;** kendi konunda yeniden ölç.

## 1. Ajan yerine ucuz geri besleme
Arama sorgusu üretme işinde dört yol denendi:

| Yol | Maliyet | Kullanılabilir sorgu |
|---|---:|---:|
| Elle | 0 | 2/4 |
| Tek model çağrısı | $0,001 | 0/8 |
| Araç kullanan ajan | $0,10–0,22 | ~3/7 |
| Model üretir, kod sonuç sayısını yoklar, modele geri bildirir | $0,003 | 7/7 |

Ajanı değerli kılan şey sorgu üretmesi değil, sonucu **yoklamasıydı**. Yoklamayı kod yapınca iş hem ucuzladı hem iyileşti.

## 2. Sonuç sayısı isabet demek değil
Makul sayıda sonuç dönen iki sorgunun sonuçlarında alan dışı kayıt oranı çok yüksek çıktı (alan içi oran %27 ve %39). Bu yüzden iki kapı var: sonuç
sayısı ve **çapa oranı** (sonuçların yüzde kaçında alanının vazgeçilmez kelimesi geçiyor).

Eş anlamlıları `OR` ile açmak faydalı, ama çapasız açınca alan içi oran %88'den %21'e düştü. Çapa sabit tutulup yalnız işlem fiili
açılınca %100'e çıktı ve kaçan makale bulundu.

## 3. Hazır eleme doğruluğuna güvenme
Dört yayımlanmış derlemenin insan kararlarına karşı küçük bir model, ilgili 49 makaleden 40'ını yakaladı (%82, %95 güven aralığı
69–90). Konudan konuya %50 ile %93 arasında oynadı. Başkasının ölçümü senin konunda geçerli olmayabilir.

## 4. Durma ölçütü ve bağımsız sağlaması
İstatistiksel ölçüt 4.800 kayıttan sonra "durulabilir" dedi (p = 0,0007, hedef %95). Sonra kalan 717 kayıttan rastgele 100'ü elendi: 1 dahil
çıktı (%1, güven aralığı %0,2–5,4). İki yöntem birbirini destekledi. Kontrol yine modelle yapıldı; insan etiketi değildir.

Yöntem: Callaghan ve Müller-Hansen (2020), *Systematic Reviews* 9:273.

## 5. Okuyan modeli kör hakemle seç
Dört makale üç ayarla okutuldu. Hangisinin hangisi olduğunu bilmeyen bir hakem, makalenin tam metnine bakarak karşılaştırdı.
- Bir model alıntıların %6'sını makalede olmayan biçimde yazdı; elendi.
- Seçilen modelin daha düşük çaba ayarı eşdeğer kalitedeydi ama yalnız %11 token kazandırdı; değiştirmeye değmedi.

## 6. Sessiz bozulma en pahalı hatadır
Bir kez kısmi bir doğrulama koşusu ortak kayıt dosyasının üzerine yazdı. Onlarca kart "alıntı bulunamadı" durumuna düştü ve hiçbir şey hata
vermedi; o gün yapılan model karşılaştırması da çöpe gitti. O günden beri:
- Her toplu iş girdi, çıktı ve boş sayısını yazar.
- Kısmi koşu eski kaydı silmez, birleştirir.
- Ölçümden önce verinin ölçüme uygun olduğu kontrol edilir.

## 7. Düzeltmeyi başarısız örnekte sına
Özet çeken bir düzeltme iki makalede denendi, çalıştı. Ama ikisinin de özeti zaten vardı. Gerçek boşluk kümesinde 1.263 kayıttan yalnız 1'ini
doldurdu. Sınav örneği, düzeltmenin hedeflediği kümeden seçilmeli.

## 8. Kör ölçüm bir kez kullanılır
Kaçan makaleye bakıp ona göre sorgu eklersen o makale artık kör sınav değildir. Yeni ölçüm için yeni makale gerekir.

## 9. Her şeyi kendin kurma
Kaynakça için Zotero, not için Obsidian, ilk süzgeç için hazır bir belge-soru aracı yeterli oldu. Kendin kurman gereken katman dar:
**protokol, ölçüm ve kayıt.** Tezde savunacağın şey de o.
