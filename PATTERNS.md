# Uygulanan Tasarım Örüntüleri

# Faz 1: Factory Method (Creational)
- Nerede Kullanıldı: Bildirim nesnelerinin istemci tarafından doğrudan `new` anahtar kelimesiyle veya spagetti kodla üretildiği yer yerine `NotificationFactory` sınıfında kullanıldı.
- Neden Kullanıldı: İstemciyi somut sınıfların detaylarından kurtarmak ve nesne yaratımını tek bir merkeze toplamak için.
- Ne Kazandırdı: Artık sistem yeni bir bildirim nesnesi üretirken somut sınıflara bağımlı değil, sadece interface üzerinden konuşuyor.