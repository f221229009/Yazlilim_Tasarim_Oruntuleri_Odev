# Evrimleşen Bildirim Sistemi Projesi (Notification System)

Bu proje, yapısal olarak spagetti kod barındıran esnek olmayan bir sistemin, Nesne Yönelimli Programlama prensipleri ve Tasarım Örüntüleri kullanılarak adım adım sürdürülebilir bir mimariye kavuşturulma ödevidir.

# Seçilen Konu ve Gerekçesi
- Seçim: Konu A - Bildirim Sistemi
- Gerekçe: Gerçek dünya senaryolarında nesne üretim süreçlerinin, API entegrasyonlarının ve çalışma zamanındaki davranış esnekliklerinin en net gözlemlenebildiği ve esnetilebildiği sistem yapısı olduğu için seçilmiştir.

# Kullanılan Tasarım Örüntüleri
1. Factory Method (Creational): Somut sınıfların üretim detayları istemciden tamamen gizlenmiştir.
2. Adapter Pattern (Structural): Standart dışı `SMSAPI` yapısı sisteme `SMSAdapter` yardımıyla entegre edilmiştir.
3. Decorator Pattern (Structural): `EncryptedNotificationDecorator` aracılığıyla mevcut gönderim sınıfları bozulmadan bildirimlere şifreleme kabiliyeti kazandırılmıştır.
4. Strategy Pattern (Behavioral): `Economy` ve `FastTrack` modları ile kanalların runtime esnasında dinamik değişimi sağlanmıştır.
5. Command Pattern (Behavioral): İstekler kapsüllenerek `NotificationQueueManager` ile asenkron tabanlı bir işlem kuyruğuna alınmıştır.

# Github Linki
https://github.com/f221229009/Yazlilim_Tasarim_Oruntuleri_Odev

# Nasıl Çalıştırılır?
```bash
python src/notification_service.py

