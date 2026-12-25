# Ölçülmüş literatür taraması: bir sistem rehberi

Yüksek lisans veya doktora tezi için yapay zekâ destekli literatür taraması kurmak isteyenlere yol gösterir.
Kendi tezim için kurduğum sistemin **mimarisini**, işe yarayan ve yaramayan kararlarını ve uyarlanabilir şablonlarını içerir.

> *English summary: an architecture guide for building your own AI-assisted systematic literature review: search, screening,
> verified reading, synthesis, with every step measured. It ships templates and two small tools, not a turnkey app.*

**Bu depo ne değil:** Hazır bir uygulama değil. İçinde makale, tarama verisi ya da tez içeriği yok. Araştırma konun farklı
olduğu için kopyalayacağın şey benim ayarlarım değil, yapı ve kurallar.

## Fikir tek cümlede

Yapay zekâ okur ve yazar; **kod sayar, doğrular ve kaydeder; kararı sen verirsin.**

Bir modelden "bu konudaki literatürü özetle" diye istemek akıcı ama denetlenemeyen bir metin verir. Bu yapıda ise her cümle
bir iddiaya, her iddia bir alıntıya, her alıntı da makalenin sayfasına bağlıdır ve alıntının orada gerçekten geçtiğini
kod kontrol eder.

## Akış

```mermaid
flowchart TD
    P[Protokol: soru, kriterler, terimler] --> A[Arama: anahtar kelime, atıf, yazar]
    A --> E[Eleme: iki farklı model, özet üzerinden]
    E --> D{Durma ölçütü}
    D -- devam --> E
    D -- durulabilir --> F[PDF edinimi]
    F --> S[Süzgeç: hangisi derin okumaya değer?]
    S --> O[Derin okuma: iddia + birebir alıntı]
    O --> K[Kod alıntıyı PDF'te arar]
    K --> N[Not kasası: makale kartları, kavramlar]
    N --> Z[Sentez: her cümle adresli]
    Z --> T[Tez bölümlerine derleme]
    T -. yeni soru .-> P
```

## Nereden başlamalı

| Sıra | Belge | Ne verir |
|---|---|---|
| 1 | [Mimari](docs/1-mimari.md) | Katmanlar, her birinin girdisi ve çıktısı |
| 2 | [Kurulum yolu](docs/2-kurulum-yolu.md) | Küçükten büyüğe altı adım, her adımın "tamam" ölçütü |
| 3 | [Ölçülmüş dersler](docs/3-olculmus-dersler.md) | Ne denendi, ne çıktı, hangi sayıyla |
| 4 | [Sınırlar ve etik](docs/4-sinirlar-ve-etik.md) | Telif, beyan, güvenilmeyecek yerler |

**En kısa yol:** Boş bir klasör aç, `sablonlar/` içeriğini kopyala, kod yazabilen bir yapay zekâ aracını (Claude Code, Codex
gibi) o klasörde başlat ve [BASLA.md](BASLA.md) içindeki istemi ver.

## İçindekiler

- `sablonlar/`: protokol, proje talimatı, eleme ve okuma talimatları, makale kartı, sentez notu, sentez ajanı
- `araclar/durma_olcutu.py`: "taramayı bırakabilir miyim?" sorusuna istatistikle cevap verir
- `araclar/alinti_dogrula.py`: bir okuma notundaki alıntıların makalede gerçekten geçip geçmediğini denetler
- `araclar/test_araclar.py`: iki aracın testleri

## Ne gerekir

Python 3.10+. İki araç ek paket istemez; PDF okutmak için `pip install pypdf`. Bir yapay zekâ aboneliği yeter, ayrıca API
bütçesi şart değil. Zotero ve Obsidian önerilir ama zorunlu değildir.

## Lisans

[MIT](LICENSE). Kopyalayabilir, değiştirebilir, kendi sisteminde kullanabilirsin.
