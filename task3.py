import random

class MyTuple:
    def __init__(self):
        self.data = ()
        print("Initial tuple:", self.data)

    def shevseba(self):
        self.data = tuple(random.randint(1, 100) for _ in range(20))
        print("After shevseba:", self.data)

    def sashualo(self):
        if not self.data:
            print("Tuple ცარიელია")
            return
        avg = sum(self.data) / len(self.data)
        print("Average:", avg)

    def chasma(self, index, value):
        self.data = self.data[:index] + (value,) + self.data[index:]
        print("After chasma:", self.data)

    def remove(self, value):
        if value not in self.data:
            print("Value ვერ მოიძებნა")
            return
        i = self.data.index(value)
        self.data = self.data[:i] + self.data[i+1:]
        print("After remove:", self.data)

    def pop(self):
        if not self.data:
            print("Tuple ცარიელია")
            return
        self.data = self.data[:-1]
        print("After pop:", self.data)

obj = MyTuple()

obj.shevseba()
obj.sashualo()
obj.chasma(2, 999)
obj.remove(999)
obj.pop()
