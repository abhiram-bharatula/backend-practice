class Product:
    def __init__(self,name,calories,price):
        self.name=name
        self.calorie=calories
        self.cost=price

    def printprice(self):
        print(f"this is the price {self.cost}")


p1=Product(name="banana",calories=105,price=50)
print(p1.name)
p1.printprice()

p2=Product(name="tomato",calories="35",price="70")
p2.printprice()
print(p2.name)
print(p2.calorie)
