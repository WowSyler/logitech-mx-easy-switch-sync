<h1 align="center">🖱️⌨️ Easy-Switch Sync<br>Logitech MX klavye ve mouse'lar için</h1>

<p align="center"><b>Logitech MX Keys · MX Master · MX Anywhere ve Easy-Switch özellikli diğer Logitech cihazlarla uyumlu</b></p>

<p align="center">
<img alt="Logitech MX" src="https://img.shields.io/badge/Logitech-MX%20series-00B8FC?style=for-the-badge&amp;logo=logitech&amp;logoColor=white">
<img alt="Windows" src="https://img.shields.io/badge/Windows-supported-0078D4?style=for-the-badge&amp;logo=windows&amp;logoColor=white">
<img alt="macOS" src="https://img.shields.io/badge/macOS-supported-000000?style=for-the-badge&amp;logo=apple&amp;logoColor=white">
<img alt="License MIT" src="https://img.shields.io/badge/license-MIT-green?style=for-the-badge">
</p>

[English](../README.md) · **Türkçe** · [Deutsch](README.de.md) · [Español](README.es.md) · [Français](README.fr.md)

Logitech klavyende **Easy-Switch 1 / 2 / 3** tuşuna bas, **Logitech mouse'un da onunla birlikte geçsin**.

Logitech klavye ve mouse'lar üç bilgisayarla eşleşebiliyor, ama her cihaz ayrı ayrı geçiyor: klavyede kanal tuşuna basıyorsun, sonra mouse'un altındaki tuşa basıyorsun. easy-switch-sync, mouse'un klavyeyi takip etmesini sağlayan küçük bir arka plan programı. Zaten alışık olduğun tuşları kullanıyor.

- Yeni kısayol öğrenmek yok: klavyenin kendi Easy-Switch tuşlarını kullanır
- Unifying / Bolt alıcısıyla da Bluetooth ile de çalışır
- Windows ve macOS, karışık kurulumlar dahil (ör. 2× Windows + 1× Mac)
- Hesap, ağ veya bulut gerekmez; cihazlarla doğrudan konuşur
- Yaklaşık 300 satır Python, okuması kolay

## Logi Flow'dan farkı

Logi Flow (Logi Options+ içinde) imleci ekranın kenarına götürünce geçiş yapar ve tüm bilgisayarların aynı ağda olmasını ister. easy-switch-sync **tuş tabanlıdır**: kanal tuşuna basarsın, iki cihaz birlikte geçer. Ağ kullanılmaz. İkisini aynı anda kullanabilirsin.

## Gereksinimler

- Easy-Switch tuşları yazılıma yönlendirilebilen bir Logitech klavye. Test edilen: MX Keys for Mac. Diğer MX Keys modellerinin de çalışması muhtemel.
- Easy-Switch özellikli bir Logitech mouse. Test edilen: MX Master 3. Diğer MX mouse'ların da çalışması muhtemel.
- Her bilgisayarda iki cihaz da **aynı kanal numarasına** eşlenmiş olmalı. Örneğin A bilgisayarı klavyede de mouse'ta da kanal 1, B bilgisayarı ikisinde de kanal 2.
- Python 3.8+ (yoksa Windows kurulumu kendisi kurar)

## Kurulum

easy-switch-sync, arasında geçiş yaptığın **her** bilgisayara kurulmalı. Geçiş komutunu her zaman ayrılan bilgisayar gönderir: mouse C bilgisayarına bağlandığında başka hiçbir bilgisayar ona ulaşamaz.

Komutu her bilgisayarda, klavye ve mouse o bilgisayara bağlıyken çalıştır.

**Windows** (PowerShell):

```powershell
irm https://raw.githubusercontent.com/WowSyler/logitech-mx-easy-switch-sync/main/install_windows.ps1 | iex
```

**macOS** (Terminal):

```bash
curl -fsSL https://raw.githubusercontent.com/WowSyler/logitech-mx-easy-switch-sync/main/install_mac.sh | bash
```

Kurulum iki Python dosyasını indirir, `hidapi` kütüphanesini kurar, programı başlatır ve oturum açılışında otomatik başlayacak şekilde ayarlar. Sonunda bulduğu cihazları listeler. Klavyeni ve mouse'unu görmelisin.

> **macOS:** Hiç cihaz listelenmezse *Sistem Ayarları → Gizlilik ve Güvenlik → Giriş İzleme* bölümünü aç, `~/.easy-switch-sync/venv/bin/python3` dosyasını ekle (yolu yazmak için Cmd+Shift+G), sonra kurulumun ekrana yazdığı `launchctl kickstart` komutunu çalıştır.

## Kullanım

| İşlem | Sonuç |
|---|---|
| Klavyede Easy-Switch **1 / 2 / 3** | mouse ve klavye o kanala geçer |
| **Ctrl + Alt + Shift + 1 / 2 / 3** (sadece Windows) | aynısı, yedek kısayol olarak |
| `python easyswitch.py list` | cihazları ve şu anki kanallarını gösterir |
| `python easyswitch.py 2` | komut satırından her şeyi kanal 2'ye geçirir |

Program dosyaları `%LOCALAPPDATA%\EasySwitchSync` (Windows) ve `~/.easy-switch-sync` (macOS) klasörlerindedir.

## Kendi kendine, sürekli çalışır

Bir kez kurarsın, bir daha elle çalıştırman gerekmez.

- **Oturum açılınca başlar.** Windows'ta `EasySwitchSync` adında bir Görev Zamanlayıcı görevi, macOS'ta bir LaunchAgent ile.
- **Kendini yeniden başlatır.** Çökerse, kapatılırsa veya sonlandırılırsa Windows'ta 1 dakika, macOS'ta 10 saniye içinde yeniden başlar. İç hatalardan da 2 saniye içinde kendi kendine toparlanır.
- **Uyku, hazırda bekletme ve yeniden başlatmalardan etkilenmez.** Klavyenin bağlantısı kopup geri geldiğinde de tuşları otomatik olarak yeniden yakalar.
- **Tek kopya çalışır.** İki kez başlatmak sorun çıkarmaz.
- **Yönetici izni gerekmez.**

Windows'ta çalışıp çalışmadığını görmek için `Get-ScheduledTask EasySwitchSync` komutunu çalıştır; durum `Running` olmalı.

## Kaynak kullanımı

Windows 11 ve Python 3.14 ile ölçüldü:

| | |
|---|---|
| CPU | ~%0: 3 saatte toplam yaklaşık 5 saniye işlemci zamanı (tek çekirdeğin ≈%0,05'i) |
| Bellek | ~20 MB |
| Ağ | yok |
| Disk | yalnızca küçük bir kayıt dosyası, en fazla 500 KB |

Zamanının neredeyse tamamını tuşa basılmasını bekleyerek geçirir. 3 saniyede bir klavyeye çok küçük bir kontrol mesajı gönderir.

## Kaldırma

**Windows:**

```powershell
irm https://raw.githubusercontent.com/WowSyler/logitech-mx-easy-switch-sync/main/uninstall_windows.ps1 | iex
```

**macOS:**

```bash
curl -fsSL https://raw.githubusercontent.com/WowSyler/logitech-mx-easy-switch-sync/main/uninstall_mac.sh | bash
```

## Sorun giderme

- **Kayıt dosyası:** `~/easy_switch_sync.log` (Windows: `C:\Users\<kullanıcı>\easy_switch_sync.log`). Her tuş basışı ve geçiş buraya yazılır.
- **Sadece klavye geçti.** Ayrıldığın bilgisayarda program çalışmıyor, ya da klavye geri geldikten hemen sonra tuşa bastın (program tuşları yaklaşık bir saniye içinde yeniden yakalar). O bilgisayardaki kayda bak.
- **Cihazlar hemen geri döndü.** Hedef bilgisayar kapalı veya menzil dışında. Cihazlar kendiliğinden son çalışan kanala döner. Bu Logitech'in normal davranışı.
- **Logi Options+** kurulu kalabilir. Program her cevabı iki kez doğruladığı için ikisi birbirini bozmaz.
- **`list` çıktısında bir cihaz eksik.** Mouse'u oynatarak veya bir tuşa basarak cihazı uyandır, sonra `list` komutunu tekrar çalıştır.

## Sık sorulan sorular

**Logitech klavye ve mouse'u tek tuşla aynı anda nasıl değiştiririm?**
easy-switch-sync'i her bilgisayara kur, sonra klavyede Easy-Switch 1, 2 veya 3'e bas. Mouse da otomatik olarak aynı kanala geçer.

**MX Keys'te Easy-Switch'e basınca MX Master mouse geçmiyor. Bu bir hata mı?**
Hayır. Logitech cihazları kanalı birbirinden bağımsız değiştirir. Logi Options+ ikisini yalnızca Flow ile bağlar; Flow için ağ gerekir ve imleci ekran kenarına götürmen gerekir. easy-switch-sync eksik olan bu bağlantıyı ekler.

**Bu bir Logi Flow alternatifi mi?**
Evet, tuşla geçiş isteyenler için. Ağ gerekmez; farklı ağlardaki ve birbirini göremeyen bilgisayarlarla da çalışır.

**Logi Bolt alıcı, Unifying alıcı veya Bluetooth ile çalışır mı?**
Unifying test edildi. Bolt ve Bluetooth aynı HID++ 2.0 protokolünü kullanır ve kodda destekleniyor; geri bildirim bekliyoruz.

**Hangi cihazlar destekleniyor?**
Test edilen: MX Keys for Mac + MX Master 3. Easy-Switch tuşları yönlendirilebilen diğer Logitech klavyelerle (MX Keys, MX Keys S, MX Keys Mini, MX Mechanical) ve Easy-Switch'li Logitech mouse'larla (MX Master 2S / 3 / 3S, MX Anywhere 2S / 3 / 3S) çalışması beklenir. Çalışanları bildirirsen listeye ekleriz.

**Bu bir yazılım KVM switch mi?**
Pratikte evet: Logitech çoklu cihaz klavye ve mouse'lar için, ek donanım gerektirmeyen küçük bir yazılım KVM. Ekranları değiştirmez.

## Nasıl çalışır

Logitech cihazlar HID++ 2.0 adlı bir protokol kullanır. easy-switch-sync bu protokolün iki özelliğini kullanır:

1. **Special Keys & Mouse Buttons (0x1B04).** Program klavyenin Easy-Switch tuşlarını *yönlendirir*. Klavye kendi başına geçmek yerine tuş basışını yazılıma bildirir.
2. **Change Host (0x1814).** Tuşa basılınca program "N kanalına geç" komutunu önce mouse'a, sonra klavyeye gönderir.

Yönlendirme geçicidir. Program durunca veya klavye yeniden bağlanınca tuşlar normale döner, yani klavye hiçbir zaman kilitli kalmaz.

## Test edilen cihazlar

| Cihaz | Bağlantı | İşletim sistemi | Durum |
|---|---|---|---|
| MX Keys for Mac + MX Master 3 | Unifying alıcı | Windows 11 | ✅ çalışıyor |
| Aynı cihazlar | Bluetooth | Windows 11 | ✅ çalışıyor |
| Aynı cihazlar | Bluetooth | macOS | 🧪 henüz test edilmedi: geri bildirimler memnuniyetle karşılanır |

Başka cihazlarla denedin mi? `easyswitch.py list` çıktısıyla bir issue aç.

## Sorumluluk reddi

Bu bağımsız bir topluluk projesidir. Logitech ile bir bağı yoktur ve Logitech tarafından onaylanmamıştır. "Logitech", "MX", "Easy-Switch", "Logi Options+" ve "Flow" Logitech'in ticari markalarıdır. Kullanım sorumluluğu kullanıcıya aittir.

## Lisans

[MIT](../LICENSE)
