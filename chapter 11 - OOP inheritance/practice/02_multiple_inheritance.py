class Aeroplane():
    def wheel(self):    
        print("I have two wheels")
        

class Car:
    def speed(self):
        print("I am fast")

class bike(Aeroplane,Car):   #Multiple inheritance
    def rowdy(self):  
        print("I am badass")

a = bike()
print(a.wheel())
print(a.speed())
print(a.rowdy())
