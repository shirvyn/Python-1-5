"""1. Create a class (2-D vector) and use it to create another class representing a 3-D vector."""

class TwoD:
    def __init__(self,i,j):
        self.i = i
        self.j = j
    def show(self):
        print(f"Two Dimensional Vector: {self.i}i + {self.j}")

class ThreeD(TwoD):
    def __init__(self, i,j,k):
        self.k = k
        super().__init__(i,j)

    def show(self):
        print(f"The vector is {self.i}i + {self.j}j + {self.k}k")

a = TwoD(2,3)
b = ThreeD(2,3,4)
a.show()
b.show()