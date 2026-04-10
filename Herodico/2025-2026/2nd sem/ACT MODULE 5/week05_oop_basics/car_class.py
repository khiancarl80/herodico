class Car_khb:
    def __init__(self, brand, model, year):
        self.brand = brand
        self.model = model
        self.year = year
    
    def display_car_khb(self):
        print(self.brand, self.model, self.year)

car1_khb = Car_khb("Toyota", "Corolla", 2020)
car1_khb.display_car_khb()
