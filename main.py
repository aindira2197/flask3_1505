class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def info(self):
        print(self.name, self.price)

products = []

products.append(Product("Telefon", 300))
products.append(Product("Laptop", 900))
products.append(Product("Mouse", 40))

total = 0

for product in products:
    product.info()
    total += product.price

print("Jami summa:", total)

if total > 1000:
    print("Katta xarid")
else:
    print("Oddiy xarid")
