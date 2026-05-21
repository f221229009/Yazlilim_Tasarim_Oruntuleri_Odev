from abc import ABC, abstractmethod
from typing import List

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
        encrypted_message = f"Şifreli Data: {message[::-1]}"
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

class SendingStrategy(ABC):
    @abstractmethod
    def pick_channel(self) -> str:
        pass

class EconomyStrategy(SendingStrategy):
    def pick_channel(self) -> str:
        return "email"

class FastTrackStrategy(SendingStrategy):
    def pick_channel(self) -> str:
        return "sms"

class Command(ABC):
    @abstractmethod
    def execute(self):
        pass

class SendNotificationCommand(Command):
    def __init__(self, strategy: SendingStrategy, message: str, receiver: str):
        self.strategy = strategy
        self.message = message
        self.receiver = receiver

    def execute(self):
        channel_type = self.strategy.pick_channel()
        notifier = NotificationFactory.create_notification(channel_type)
        notifier.send(self.message, self.receiver)

class NotificationQueueManager:
    def __init__(self):
        self._queue: List[Command] = []

    def add_to_queue(self, command: Command):
        self._queue.append(command)

    def process_buffer(self):
        print(f"\nKuyruk İşleniyor: {len(self._queue)} adet bildirim")
        for command in self._queue:
            command.execute()
        self._queue.clear()

if __name__ == "__main__":
    queue_manager = NotificationQueueManager()

    cmd1 = SendNotificationCommand(EconomyStrategy(), "Sisteme hoş geldiniz", "deneme@email.com")
    queue_manager.add_to_queue(cmd1)

    cmd2 = SendNotificationCommand(FastTrackStrategy(), "Hesabınıza şüpheli giriş tespit edildi", "+901234567890")
    queue_manager.add_to_queue(cmd2)

    queue_manager.process_buffer()