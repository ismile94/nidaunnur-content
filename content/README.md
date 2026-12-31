# Nida – uzaktan güncellenen içerik

Bu klasördeki dosyaları Nida (Flutter) uygulaması doğrudan GitHub'dan okur.
Buradaki bir düzeltme **uygulama güncellemesi gerekmeden** kullanıcılara ulaşır.

| Dosya | İçerik |
|---|---|
| `duas.json` | Dualar (14 dil) |
| `hadiths.json` | Hadisler (14 dil) |
| `esmaulhusna.json` | Esmaül Hüsna: anlam ve kullanım (14 dil) |
| `gunun_ayeti/gunun_ayeti_<dil>.json` | Günün ayeti, Hicri takvimin 355 günü |
| `occasions.json` | Kandil, bayram, Ramazan karşılama ve bildirim metinleri (14 dil) |
| `calendar.json` | Hicri ay başlangıcı düzeltmeleri |
| `cards.json` | Ana ekrana istediğiniz kart |
| `flags.json` | Ana ekran kartlarını ve dinî gün özelliklerini aç / kapa |
| `prayer_times/<yıl>/<İl>.json` | Uygulamaya gömülmemiş yılların Türkiye vakitleri |

> `occasions`, `calendar`, `cards`, `flags` ve `prayer_times` 24 Aralık 2026'dan
> sonraki sürümlerle çalışır. Eski sürümler bu dosyaları okumaz.

> Kökteki eski `duas.json` / `hadiths.json` bu klasörden bağımsızdır; uygulama onları okumaz.

## Değişiklik ne zaman görünür?

- Uygulama her dosyayı en çok **6 saatte bir** kontrol eder (değişmediyse yeniden indirmez).
- GitHub'ın kendi önbelleği ~5 dakikadır.
- Yeni metin, kart bir sonraki açılışta yeniden yüklendiğinde görünür.

Yani bir düzeltme genelde birkaç saat içinde, en geç ~6 saatte kullanıcılara ulaşır.

## Kart ekleme (`cards.json`)

`cards` listesine bir blok ekleyin:

```json
{
  "id": "ramazan-2027-duyuru",
  "from": "2027-02-01",
  "until": "2027-02-07",
  "image": "images/ramazan.webp",
  "countdownTo": "2027-02-08",
  "link": "https://nidaadhan.com",
  "text": {
    "tr": {"title": "Başlık", "body": "Metin", "button": "Siteyi aç"},
    "en": {"title": "Title", "body": "Text", "button": "Open site"}
  }
}
```

- **Ne zaman:** `from` ve `until` günleri dahildir. Her yıl tekrar etsin
  isterseniz tarihler yerine `"occasion": "berat"` yazın. Adlar: `regaip`,
  `mirac`, `berat`, `ramadan`, `kadir`, `eidFitr`, `arafahEve`, `arafah`,
  `eidAdha`, `hijriNewYear`, `ashura`, `mevlid`.
- **Kime:** Kart yalnızca metni yazılmış dillerde görünür. İsterseniz
  `"countries": ["TR", "DE"]`, `"platforms": ["ios"]`, `"minBuild": 99` ekleyin.
- **Nerede:** Üstte görünür; alta almak için `"position": "bottom"`.
- **Görsel:** `content/images/` klasörüne yükleyin, en çok 600 KB.
- **Kapatma:** Kullanıcı kartı kapatabilir; istemezseniz `"dismissible": false`.
- `id` her kartta farklı olmalı. Aynı `id` ile değiştirilen kart, onu kapatmış
  kişilere yeniden görünmez.

### Önce kendiniz görün

1. Karta `"test": true` ekleyip kaydedin. Kimse görmez.
2. Telefonunuzda Ayarlar'da **Dinî gün bildirimleri** satırına uzun basın:
   "İçerik önizlemesi açık". Kart 🧪 işaretiyle görünür ve uygulama her
   açılışta yeni içeriğe bakar.
3. Beğenince `"test": true` satırını silin.

## Herkese anlık bildirim

Kart yerine telefona bildirim göndermek için: [push/README.md](../push/README.md).

## Takvim düzeltme (`calendar.json`)

Yalnızca hesaptan farklı ilan edilen ay yazılır; `default` herkes içindir:

```json
{"version": 1, "monthStarts": {"1449-09": {"default": "2028-01-28", "PK": "2028-01-29"}}}
```

## Özellik açma / kapama (`flags.json`)

`true` açık, `false` kapalı. `{"android": 99, "ios": 72}` o derleme numarasından
itibaren açar. `checkHours`, uygulamanın kaç saatte bir baktığıdır (1-24).

## Yeni yılın vakitleri

nida-flutter klasöründe `tools/build_turkey_prayer_times.py` üretir; kullanımı
dosyanın başında yazar. Uygulama gelecek yılı aralık ayında önceden indirir, bu
yüzden dosyalar **kasım sonuna kadar** burada olmalı.

## Otomatik kontrol ve geri alma

Her değişikliği GitHub denetler (**Actions** sekmesi). Hata varsa `content/`
klasörü önceki sağlam hâline döner ve GitHub e-posta gönderir. Bu 1-2 dakika
sürer; o arada bozuk dosyayı uygulama da kabul etmez.

Düzgün ama yanlış bir metni geri almak için dosyada **History** → eski sürüm →
içeriği kopyalayıp yeniden kaydedin.

Dosyaları silmeyin; kaldırmak istediğiniz listeyi boşaltın.

## Düzenleme kuralları

Yalnızca **metinleri** değiştirin:

- dua / hadis: `text` (hadiste `source` de olabilir)
- esma: `meaning`, `usage`
- günün ayeti: `ayet.metin_<dil>`

`id`'leri, alan adlarını, sayıları ve listelerin uzunluğunu değiştirmeyin.

### Bozuk düzenleme uygulamayı bozmaz

Uygulama indirdiği dosyayı kullanmadan önce kontrol eder. Şu durumlarda dosyayı yok sayar ve elindeki son sağlam içerikle devam eder:

- JSON bozuksa (ör. eksik virgül),
- bir alan eksikse ya da tipi yanlışsa (ör. sayı yerine metin),
- Esma listesi 99 değilse,
- takvimde bir ay eksikse.

Hata düzelince bir sonraki kontrolde yeni dosya alınır.

### Dil ekleme ve çıkarma

- Dua/hadis/esma dosyasında bir dil eksikse, o dil için uygulamanın gömülü kopyası kullanılır.
- Yeni dil kodu eklemek yalnızca uygulama da o dili destekliyorsa işe yarar.

## Uygulama reposuyla eşitleme (nida-flutter)

Uygulamadan buraya kopyalamak için:

```
python tools/sync_nidaunnur_content.py
```

Buradaki düzeltmeleri bir sonraki sürüme gömmek için (`--pull`), ardından bundle'ı yeniden üretin:

```
python tools/sync_nidaunnur_content.py --pull
python tools/embed_l10n_bundles.py
```
