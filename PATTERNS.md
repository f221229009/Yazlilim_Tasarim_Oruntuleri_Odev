# Uygulanan Tasarım Örüntüleri

# Faz 1: Factory Method (Creational)
- Nerede Kullanıldı: Bildirim nesnelerinin istemci tarafından doğrudan `new` anahtar kelimesiyle veya spagetti kodla üretildiği yer yerine `NotificationFactory` sınıfında kullanıldı.
- Neden Kullanıldı: İstemciyi somut sınıfların detaylarından kurtarmak ve nesne yaratımını tek bir merkeze toplamak için.
- Ne Kazandırdı: Artık sistem yeni bir bildirim nesnesi üretirken somut sınıflara bağımlı değil, sadece interface üzerinden konuşuyor.

# Faz 2: Structural Örüntüler (En az 2 Adet)

# 1. Adapter Pattern
- Nerede Kullanıldı: `SMSAPI` isimli projemize uyumsuz olan 3. parti SMS kütüphanesini sisteme dahil ederken `SMSAdapter` sınıfında kullanıldı.
- Neden Kullanıldı: Dış kütüphanenin fonksiyon isimleri projenin standart arayüzü (`send`) ile uyuşmuyordu. Mevcut yapıyı bozmadan bu uyumu yakalamak için seçildi.
- Ne Kazandırdı: Mevcut kodu kırmadan dış sistemleri entegre etme esnekliği sağladı.

# 2. Decorator Pattern
- Nerede Kullanıldı: Gönderilen bildirimlerin içeriğini çalışma zamanında şifrelemek amacıyla `EncryptedNotificationDecorator` sınıfında kullanıldı.
- Neden Kullanıldı: Tüm bildirim sınıflarının içine tek tek şifreleme kodu yazmak yerine, istenilen bildirimi dinamik olarak şifreleme özelliğiyle sarmallayabilmek için seçildi.
- Ne Kazandırdı: Alt sınıfları şişirmeden, Open/Closed prensibine uygun şekilde yeni yapısal özellikler eklendi.

# Faz 3: Behavioral Örüntüler

# 1. Strategy Pattern
- Nerede Kullanıldı: Gönderim önceliklerine göre (`EconomyStrategy`, `FastTrackStrategy`) kanal seçim mekanizmasında kullanıldı.
- Neden Kullanıldı: Çalışma zamanında kullanıcının bütçe veya hız tercihine göre uygulamanın esnek davranmasını sağlamak amacıyla seçildi.
- Ne Kazandırdı: OCP Prensibine tam uyum sağlandı; gelecekte eklenecek yeni gönderim modları için mevcut kodlar asla değişmeyecektir.

# 2. Command Pattern
- Nerede Kullanıldı: İsteklerin bir işlem kuyruğuna alınması sürecinde `SendNotificationCommand` ve `NotificationQueueManager` sınıflarında uygulandı.
- Neden Kullanıldı: Bildirimlerin doğrudan gitmesi yerine bellekte nesneleştirilerek sıraya sokulabilmesi (Queue) amacıyla seçildi.
- Ne Kazandırdı: Gönderim istekleri ile gönderimi yapan somut yapılar tamamen birbirinden bağımsız hale getirildi.