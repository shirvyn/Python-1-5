class Employee: #base class
    company = "ITC"
    name = None
    salary = None
    def show(self):
        print(f"The name is {self.name} and the salary is {self.salary}")
    

class Programmer(Employee):  #inherited class
    company = "InfoTech"
    def showLanguage(self):
        print()
        
a = Employee()
b = Programmer()

b.name = "Shirshak"
b.salary = 99999999
print(b.show())