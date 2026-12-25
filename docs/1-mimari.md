# Mimari

## Üç rol

| Rol | Kim | Yaptığı iş |
|---|---|---|
| Karar | Sen | Araştırma sorusu, kriterler, sınır vakalar, hangi sentezin yazılacağı |
| Yargı | Yapay zekâ modelleri | Özet eleme, makale okuma, makaleler arası bağ kurma |
| Denetim | Kod | Sayma, tekilleştirme, alıntı arama, durma hesabı, kayıt |

Bir işi modele vermeden önce şunu sor: *sonucun doğruluğu ucuz ve kesin biçimde ölçülebiliyor mu?* Ölçülebiliyorsa o iş kodundur.

## Katmanlar

| # | Katman | Girdi | Çıktı | Denetimi |
|---|---|---|---|---|
| 1 | **Protokol** | Senin kararların | `protokol.yaml` (sürümlü) | Her değişiklikte sürüm artar, eskisi saklanır |
| 2 | **Arama** | Terimler, bilinen makaleler | Aday tablosu | Bilinen makalelerin kaçı bulundu? |
| 3 | **Eleme** | Başlık + özet + kriterler | dahil / dışla / belirsiz + gerekçe | Kör sınav, ikinci model |
| 4 | **Durma** | Eleme sırası ve kararlar | Dur / devam + p-değeri | Kalan havuzdan rastgele örnek |
| 5 | **Edinim** | Dahil makaleler | PDF | Dosyanın başlığı kayıtla eşleşiyor mu? |
| 6 | **Süzgeç** | PDF | Kısa bilgi kartı + ilgi puanı 0–3 | Eşik kodda, modelde değil |
| 7 | **Derin okuma** | PDF metni + şablon | İddia, açıklama, birebir alıntı, değerler | Kod her alıntıyı PDF'te arar |
| 8 | **Not kasası** | Doğrulanmış okumalar | Makale kartları, kavram sayfaları | Doğrulanmayan alıntı işaretli kalır |
| 9 | **Sentez** | Kasadaki iddialar | Konu notu | Her adres ve sayı kartla karşılaştırılır |
| 10 | **Teze derleme** | Tez iskeleti + sentezler | Bölüm başına malzeme | Hangi başlık boş? |

Katmanlar yalnız **dosyalar üzerinden** konuşur. Böylece bir katmandaki modeli ya da aracı değiştirmek ötekileri bozmaz.

## Aday tablosu: sistemin belkemiği

Tek bir tablo (CSV yeter) bütün taramanın kaydıdır. Her makalenin değişmeyen bir kimliği olur (`CAND-000001`).

| Alan grubu | Örnek alanlar |
|---|---|
| Kimlik | `candidate_id`, `doi`, `title`, `year`, `abstract` |
| Nereden geldi | `discovery_source`, `discovery_query`, `discovered_at` |
| Karar | `decision`, `codes`, `confidence`, `relevance`, `rationale` |
| Kararı kim verdi | `model`, `protocol_version`, `screened_at` |
| Senin etiketin | `gold_label` |

İki kural:
- **Kayıt silinmez.** Yalnız durumu değişir; yoksa taramanı raporlayamazsın.
- **Tabloya tek kapıdan yazılır.** Modelin kararları önce bir ara dosyaya düşer, kod biçimini ve sayısını doğrular, sonra yazar.

## İki geçişli eleme

1. Birinci model bütün kayıtlara bakar.
2. "Dahil" demediği **her kayıt**, ilk kararı görmeyen farklı bir modele gider.
3. Hâlâ karar verilemeyenler "belirsiz" kalır ve sana gelir.

Amaç iki modelin anlaşması değil, ilk modelin kaçırdığını ikincinin yakalamasıdır. Aynı modeli iki kez koşturmak bağımsız ikinci
göz sayılmaz.

## Alıntı adresi

Bir iddianın kanıt sayılması için şu zincir gerekir:

`makale kimliği → sayfa → birebir alıntı → iddia → sentez cümlesi`

Yanında DOI bulunması bir cümleyi doğru yapmaz. Doğrulayan şey, alıntının o sayfada geçtiğini kodun bulmasıdır.
Kod yalnız alıntının **varlığını** kanıtlar; iddianın alıntıdan gerçekten çıkıp çıkmadığına yine bir insan bakmalıdır.

## Örnek klasör yapısı

```text
tezim/
├── TALIMAT.md            proje kuralları (yapay zekâ aracı her oturumda okur)
├── DEVIR.md              nerede kaldık, sıradaki iş (kısa tutulur)
├── protokol.yaml
├── adaylar.csv
├── protokol_gecmisi/
├── eleme/                dilimler ve karar dosyaları
├── pdf/                  git'e girmez
├── okuma/                model yanıtları ve doğrulama kayıtları
├── kod/  testler/
└── kasa/                 Obsidian: Makaleler/ Kavramlar/ Sentez/ Tez/
```

`DEVIR.md` küçük görünür ama önemlidir: sohbet kaybolur, dosya kalır. Yeni oturum oradan devam eder.
