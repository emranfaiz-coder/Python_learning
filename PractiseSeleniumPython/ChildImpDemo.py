from ClassDemo import LEARN


class CHILDIMP(LEARN):
    num2=200

    def __init__(self):
        LEARN.__init__(self,2,4)

    def ALL_calc(self):
        return self.num2+self.c+self.add()

obj=CHILDIMP()
print(obj.ALL_calc())
