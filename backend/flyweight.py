class ProductFlyweight:
    def __init__(self, name, description, image_filename=None):
        self.name = name
        self.description = description
        self.image_filename = image_filename  # เพิ่มฟิลด์เก็บชื่อไฟล์รูปภาพ

class ProductFactory:
    _flyweights = {}

    @classmethod
    def get_flyweight(cls, name, description, image_filename=None):
        key = (name, description)
        if key not in cls._flyweights:
            cls._flyweights[key] = ProductFlyweight(name, description, image_filename)
        return cls._flyweights[key]

class ConsignmentItem:
    def __init__(self, flyweight, price, seller):
        self.flyweight = flyweight
        self.price = price
        self.seller = seller

    def display(self):
        return f"{self.flyweight.name} - {self.flyweight.description} | ราคา {self.price} | ผู้ขาย {self.seller}"
