from abc import ABC, abstractmethod

class Notification(ABC):
    @abstractmethod
    def send(self, message, receiver):
        pass

class EmailNotification(Notification):
    def send(self, message, receiver):
        print(f"{receiver} kişisine e-posta gönderiliyor..\nİçerik: {message}\n")

class SMSNotification(Notification):
    def send(self, message, receiver):
        print(f"{receiver} telefon numarasına SMS gönderiliyor..\nİçerik: {message}\n")

class PushNotification(Notification):
    def send(self, message, receiver):
        print(f"{receiver} cihaz ID'sine push gönderiliyor..\nİçerik: {message}\n")

class NotificationFactory:
    @staticmethod
    def create_notification(notification_type) -> Notification:
        if notification_type.lower() == "email":
            return EmailNotification()
        elif notification_type.lower() == "sms":
            return SMSNotification()
        elif notification_type.lower() == "push":
            return PushNotification()
        else:
            raise ValueError(f"Bilinmeyen bildirim tipi: {notification_type}")

if __name__ == "__main__":
    notifier = NotificationFactory.create_notification("email")
    notifier.send("Deneme", "deneme@email.com")