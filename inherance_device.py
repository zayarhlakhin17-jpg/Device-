class Device:
    def __init__(self, model, colour, storage):
        self.model = model
        self.colour= colour
        self.storage = storage

class Iphone(Device):
    def __init__(self, model, colour,storage):
        if model not in ["15 Pro Max","16 Pro Max","17 Pro Max"]:
            raise ValueError("Model not available!")
        if colour not in ["Orange","Black","White"]:
            raise ValueError("Colour not available!")
        if storage not in ["256GB","512GB","1TB"]:
            raise ValueError("Storage not available!")
        super().__init__(model, colour, storage)


class Macbook(Device):
    def __init__(self,model, colour, storage, chip):
        if model not in ["M3 Air","M4 Air","M4 Pro","M5 Pro"]:
            raise ValueError("Model not available") 
        if chip not in["M3", "M4", "M5"]:
            raise ValueError("Chip not available")
        super().__init__(model,colour,storage)
        
        self.chip = chip

iphone = Iphone("17 Pro Max","Orange", "512GB")
macbook = Macbook("M5 Pro","Black", "1TB", "M5")

print(iphone.model,"in",iphone.colour,"with",iphone.storage,"is available.")
print(macbook.model,"in", macbook.colour,"with",macbook.storage,"is available.")


