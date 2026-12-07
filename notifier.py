
from abc import ABC, abstractmethod


# 1. Parent Abstract Class
class Notifier(ABC):

    @abstractmethod
    def send(self, message):
        # Har child class ko apna send() method banana padega
        pass


# 2. Child Class: Email
class EmailNotifier(Notifier):

    def send(self, message):
        print(f"Email sent: {message}")


# 3. Child Class: SMS
class SMSNotifier(Notifier):

    def send(self, message):
        print(f"SMS sent: {message}")


# 4. Child Class: Console
class ConsoleNotifier(Notifier):

    def send(self, message):
        print(f"Console message: {message}")


# 5. Child Class: WhatsApp
class WhatsAppNotifier(Notifier):

    def send(self, message):
        print(f"WhatsApp message sent: {message}")


# 6. Factory Design Pattern
class NotifierFactory:

                      # Dictionary: to map channel name with class
    _notifiers = {}

    @classmethod
    def register_notifier(cls, channel, notifier_class):  #to save new class in dict
        cls._notifiers[channel] = notifier_class

    @classmethod
    def create_notifier(cls, channel):
        notifier_class = cls._notifiers.get(channel)

    
        if notifier_class is None:                                                  #if not regd
            raise ValueError(f"Unknown notification channel: {channel}")

        # Class ka object banao aur return karo
        return notifier_class()


# 7. Channels to register 
NotifierFactory.register_notifier("email", EmailNotifier)
NotifierFactory.register_notifier("sms", SMSNotifier)
NotifierFactory.register_notifier("console", ConsoleNotifier)
NotifierFactory.register_notifier("whatsapp", WhatsAppNotifier)


# 8. Factory Testing
print("\n--- Factory Testing ---")

# Email notification
notifier = NotifierFactory.create_notifier("email")           #create #to send
notifier.send("Your order is confirmed!")

# SMS notification
notifier = NotifierFactory.create_notifier("sms")
notifier.send("Your OTP is 1234")

# Console notification
notifier = NotifierFactory.create_notifier("console")
notifier.send("Welcome to our application!")

# WhatsApp notification
notifier = NotifierFactory.create_notifier("whatsapp")
notifier.send("Your order has been shipped!")

