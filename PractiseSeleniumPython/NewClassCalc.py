class BasicCalculator:

    def __init__(self, a, b):
        self.f1 = a
        self.f2 = b

    def add(self):
        return self.f1 + self.f2

    def sub(self):
        return self.f1 - self.f2

    def mul(self):
        return self.f1 * self.f2

    def div(self):
        return self.f1 / self.f2


obj = BasicCalculator(10, 5)
print("{}{}".format("Addition: ", obj.add()))
print("{}{}".format("Subtraction: ", obj.sub()))
print("{}{}".format("Multiplication: ", obj.mul()))
print("{}{}".format("Division: ", obj.div()))