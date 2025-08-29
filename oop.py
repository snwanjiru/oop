# Parent Class
class Device:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def device_info(self):
        return f"{self.brand} {self.model}"

# Child Class (inherits from Device)
class Smartphone(Device):
    def __init__(self, brand, model, os, storage):
        super().__init__(brand, model)  # Call parent constructor
        self.os = os
        self.storage = storage

    def call(self, number):
        print(f"📞 Calling {number} from {self.device_info()}...")

    def install_app(self, app_name):
        print(f"📲 Installing {app_name} on {self.device_info()}")

# Create objects
phone1 = Smartphone("Apple", "iPhone 15", "iOS", "256GB")
phone2 = Smartphone("Samsung", "Galaxy S23", "Android", "512GB")

# Use methods
phone1.call("+123456789")
phone2.install_app("WhatsApp")
