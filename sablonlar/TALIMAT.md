# <Proje adı>: proje talimatı

> Yapay zekâ aracının her oturumda okuduğu dosya. Claude Code için `CLAUDE.md`, Codex için `AGENTS.md` adıyla kaydet.

Tez konusu: <iki cümle>. Kullanıcı: <alanın, kod bilgin, tercih ettiğin anlatım>.

## Oturum başında
1. `DEVIR.md` dosyasını oku: nerede kaldık, sıradaki iş, bekleyen kararlar.
2. `protokol.yaml` dosyasını oku. Kriterleri kullanıcı onayı olmadan değiştirme.

## Değişmez kurallar
- Sonucu ucuz ve kesin ölçülebilen iş kodundur, modelin değil.
- Aday kaydı silinmez; yalnız durumu değişir. `adaylar.csv` dosyasına yalnız doğrulama betiği yazar.
- PDF'te kodla bulunamayan alıntı kanıt değildir. DOI vermek kanıt değildir.
- Kaynak, ölçüm ve çıkarım ayrı yazılır. Bilinmeyen için "bilmiyorum" denir.
- Çalıştırılmayan test "geçti" diye yazılmaz.
- Her toplu iş girdi, çıktı ve boş kayıt sayısını raporlar.
- Protokol değişirse sürüm artar, eskisi saklanır.
- `.env` okunmaz, yazdırılmaz, commit edilmez. PDF ve tam metinler git'e girmez.

## Kim ne yapar
| İş | Yürütücü |
|---|---|
| Arama, sayım, doğrulama | kod |
| Özet eleme, 1. geçiş | <ucuz model> |
| Özet eleme, 2. geçiş (ilk kararı görmez) | <farklı bir model> |
| Derin okuma | <kör karşılaştırmayla seçtiğin model> |
| Sentez | <en güçlü model> |
| Kriter, sınır vaka, son karar | kullanıcı |

## Oturum sonunda
`DEVIR.md` dosyasının üst bölümünü yeniden yaz: ne bitti, ne ölçüldü, sıradaki tek adım, bekleyen karar. Kısa tut.
