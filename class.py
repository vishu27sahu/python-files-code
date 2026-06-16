class B:
    a=10
    def x1(self):
        print("Vasundhara")

    def sum(self,x,y):
            print("Sum is",x+y)

obj=B()
print(obj.a)
obj.x1()
obj.sum(5,5)
print(B.a)

class Car: 
    wheels=4 
    
    def __init__(self,brand,model): 
        self.brand=brand
        self.model=model

    def display_info(self):
        print(f"{self.brand} {self.model} has {self.wheels} wheels")

obj1=Car("Tata","Nexon")
obj1.display_info()
    