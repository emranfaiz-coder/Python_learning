class LEARN:
    c=100

    def __init__(self,a,b):
        self.firstnum=a
        self.secondnum=b
        print("i will be called always default constructor")

    def stepone(self):
        print("learning python method one")
        print("Faizan you can do it")

    def add(self):
        return self.firstnum+self.secondnum+LEARN.c

obj=LEARN(2,6)
obj.stepone()
print(obj.add())
print(obj.c)

