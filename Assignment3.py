class Product:
    def __init__(self, name, price, brand, warranty):
        self.name = name
        self.price = price
        self.brand = brand
        self.warranty = warranty

    def display(self):
        print(f"Name: {self.name}")
        print(f"Price: {self.price}")
        print(f"Brand: {self.brand}")

    def calc_price(self):
        total_price = self.price * self.count
        print(f"Total price: {total_price}")



class Electronics(Product):
    type = "Electronics"
    count = 10

    def displayAlldetails(self):
        print(f"Name: {self.name}")
        print(f"Price: {self.price}")
        print(f"Brand: {self.brand}")
        print(f"Warranty: {self.warranty}")

        print(f"Type: {self.type}")
        print(f"Count: {self.count}")


e1 = Electronics("Mac book Air", 245000, "Apple", "2 years")
e1.display()
e1.displayAlldetails()
e1.calc_price()
