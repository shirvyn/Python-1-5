"""Create a class 'Employee' and add salary and increment properties to it.
Write a method 'salaryAfterlncrement' method with a @property decorator with a setter
hich chanqes the value of increment based on the sala
"""

class Employee:
    salary = 900
    increment = 20

    @property
    def salaryAfterIncrement(self):
        return self.salary + self.salary*(self.increment/100)

e = Employee()
print(e.salaryAfterIncrement)   