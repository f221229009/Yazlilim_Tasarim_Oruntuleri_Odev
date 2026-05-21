
class NotificationService:
    def send_notification(self, notification_type, message, receiver):

        if notification_type == "email":
            print(f"{receiver} kişisine e-posta gönderiliyor..")
            print(f"İçerik: {message}")
            print("E-posta başarıyla gönderildi.\n")

        elif notification_type == "sms":
            print(f"{receiver} telefon numarasına SMS gönderiliyor..")
            print(f"İçerik: {message}")
            print("SMS başarıyla gönderildi.\n")
        
        elif notification_type == "push":
            print(f"{receiver} cihaz ID'sine push gönderiliyor..")
            print(f"İçerik: {message}")
            print("Push başarıyla gönderildi.\n")
        
        else:
            print("Hata")

if __name__ == "__main__":
    service = NotificationService()
    service.send_notification("email", "Deneme", "deneme@email.com")
    service.send_notification("sms", "Deneme", "+901234567890")