from abc import ABC, abstractmethod

class Notification(ABC):
    @abstractmethod
    def send(self, message, receiver):
        pass

class EmailNotification(Notification):
    def send(self, message, receiver):
        print(f"[E-Posta] Kime: {receiver} | İçerik: {message}")

class PushNotification(Notification):
    def send(self, message, receiver):
        print(f"[Push] Cihaz ID: {receiver} | İçerik: {message}")

class SMSAPI:
    def send_sms(self, phone_number, text_content):
        print(f"[SMS API] {phone_number} numarasına SMS gönderildi: {text_content}")

class SMSAdapter(Notification):
    def __init__(self):
        self.api = SMSAPI()

    def send(self, message, receiver):
        self.api.send_sms(phone_number=receiver, text_content=message)

class NotificationDecorator(Notification):
    def __init__(self, wrapped_notification: Notification):
        self._wrapped = wrapped_notification

    def send(self, message, receiver):
        self._wrapped.send(message, receiver)

class EncryptedNotificationDecorator(NotificationDecorator):
    def send(self, message, receiver):
        encrypted_message = f"🔒 [ŞİFRELİ DATA]: {message[::-1]}"
        super().send(encrypted_message, receiver)

class NotificationFactory:
    @staticmethod
    def create_notification(notification_type) -> Notification:
        if notification_type.lower() == "email":
            return EmailNotification()
        elif notification_type.lower() == "push":
            return PushNotification()
        elif notification_type.lower() == "sms":
            return SMSAdapter()
        else:
            raise ValueError(f"Bilinmeyen bildirim tipi: {notification_type}")

if __name__ == "__main__":
    sms = NotificationFactory.create_notification("sms")
    sms.send("Deneme", "+901234567890")

    raw_email = NotificationFactory.create_notification("email")
    secure_email = EncryptedNotificationDecorator(raw_email)
    
    secure_email.send("Deneme", "deneme@email.com")