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