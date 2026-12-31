# Duyuru gönderme

Buradan istediğiniz anda bütün Nida kullanıcılarına bildirim gönderirsiniz.
Uygulamanın duyuruları alan sürümü yüklü olmalı; eski sürümlere gelmez.

## Nasıl gönderilir

1. `announcements.json` dosyasına duyuruyu yazıp kaydedin. Kaydetmek **hiçbir şey göndermez**.
2. GitHub'da **Actions** → **Duyuru gönder** → **Run workflow**: `id`'yi yazın, "yalnızca bana" ile gönderin.
3. Bildirim telefonunuza gelince okuyun, dokunun.
4. Aynı düğmeden bu kez "herkese" seçin. **Geri alınamaz.**

```json
{
  "id": "ramazan-2027",
  "target": "timetable",
  "text": {
    "tr": {"title": "Ramazan yarın başlıyor", "body": "Şehrinizin imsakiyesi hazır."},
    "en": {"title": "Ramadan starts tomorrow", "body": "The timetable for your city is ready."}
  }
}
```

- **Dil:** herkes yalnızca kendi dilindeki metni alır. 14 dil: `ar ckb de en es fr ha hi id ku nl pt ru tr`.
  Eksik dil varsa düğme durur; bilerek istiyorsanız "Eksik dillerle de gönder" kutusunu işaretleyin.
- **Uzunluk:** başlık en çok 50, metin en çok 160 karakter.
- **Dokununca:** `target` uygulamada bir sayfa açar: `home`, `quran`, `khatm`, `qibla`, `dhikr`,
  `calendar`, `alarms`, `qadha`, `timetable`. Yerine `"link": "https://..."` yazarsanız o adres açılır.
- **Süre:** kapalı telefona 24 saat sonra artık gelmez; değiştirmek için `"hours": 6` (1-72).

## Ne zaman gönderilmeli

Bildirim sessizdir ve herkese aynı anda gider. Türkiye saatiyle **18.00-20.00** iyi bir aralıktır:
Avrupa'da akşamüstü, Amerika'da sabah ve öğle, Hindistan'da gece olmadan. Endonezya'da gecedir.

## Ne gönderilmemeli

- Reklam, indirim, üyelik satışı: Apple bunun için ayrıca izin istemeyi şart koşar.
- Her küçük yenilik. Sık gelen bildirim, kullanıcının **ezan bildirimini de** kapatmasına yol açar.
- İkinci bir kişinin okumadığı dinî metin.

## Kurallar kendiliğinden işler

- Metin önce size gitmeden herkese gidemez. Denemeden sonra değişirse yeniden denenir.
- Aynı `id` bir dile iki kez gitmez. Neyin ne zaman gittiği `sent.json` dosyasındadır; elle değiştirmeyin.
- Bir dilin metni Firebase'den dönerse hiçbir dile gönderilmez.

## Bir kez yapılacak hazırlık

**Gönderme anahtarı:** Google Cloud'da `nida-adhan` projesinde yalnızca **Firebase Cloud Messaging API
Admin** rolü olan bir hizmet hesabı açın, JSON anahtarını indirin. Bu depoda **Settings → Secrets and
variables → Actions → New repository secret**: adı `FIREBASE_SERVICE_ACCOUNT`, değeri dosyanın tamamı.
Sonra inen dosyayı silin. Anahtarı hiçbir dosyaya yazmayın; bu depo herkese açıktır.

**Deneme telefonu:** Nida'da yönetici hesabınızla giriş yapın, Menü → Ayarlar'da **Dinî gün
bildirimleri** satırına uzun basın: "İçerik önizlemesi açık". Yönetici olmayan birinin telefonuna
önizleme açık olsa da deneme gelmez.

**iPhone:** Apple Developer'da uygulama kimliğinde **Push Notifications** açık, Firebase'de
**Project settings → Cloud Messaging** altında APNs anahtarı yüklü olmalı.
