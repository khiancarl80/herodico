class Person_khb:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    
    def display_info_khb(self):
        print("Name:", self.name)
        print("Age:", self.age)

p1_khb = Person_khb("Juan", 20)
p1_khb.display_info_khb()
