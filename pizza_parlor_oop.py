class PizzaParlor:
    def __init__(self, extra_cheese, pepperoni, mushrooms):
        self.extra_cheese = extra_cheese
        self.pepperoni = pepperoni
        self.mushrooms = mushrooms
        

    def total_price(self):
        (self.extra_cheese * 1.50) + (self.pepperoni * 1.50) + (self.mushrooms * 1.50) + 10.00 == self.total_price

    def recipt(self):
        print("extra cheese amount: ", self.extra_cheese)
        print("pepperoni amount: ", self.pepperoni)
        print("mushroom amount: ", self.mushrooms)
        print("base pizza: ", 10.00)
        print("--------------------")
        print(self.total_price)

  
Pizza1 = PizzaParlor(0, 5 ,10)
Pizza1.total_price()
