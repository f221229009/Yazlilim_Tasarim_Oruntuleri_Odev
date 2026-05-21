# Projedeki Tasarım Sorunları (Faz 0)

1. SRP İhlali: `NotificationService` sınıfı hem e-posta, hem SMS hem de push bildirimlerinin iş mantığını tek başına yürütüyor.
2. OCP İhlali: Sisteme yeni bir bildirim tipi eklemek istediğimizde mevcut `send_notification` metodunun içine girip yeni bir `elif` bloğu eklemek zorundayız. Bu durum mevcut çalışan kodu bozma riski taşır.
3. if-else Bağımlılığı: Bildirim tipleri string ifadelere bağlı kontrol ediliyor. Yazım hatalarına çok açıktır.
4. Esneklik Eksikliği: Her bildirimin kendine has parametreleri ve gönderim mimarileri ileride değiştiğinde tek bir devasa metodu değiştirmek gerekecektir.
5. Nesne Yaratım Sorumluluğu: Bildirimlerin nasıl parametrelerle oluşturulacağı merkezi bir yapıda değil, doğrudan fonksiyonun içinde çözülmeye çalışılmıştır.


# AI ile Karşılaştırma

Yapay Zeka aracı da bu kodda SRP ve OCP ihlalleri olduğunu söyledi. İlerleyen fazlarda Creational (Factory), Structural ve Behavioral örüntülerle bu spagetti yapının çözülmesini önerdi.