class Calcul:
    def setdata(self, first, second):
        self.first = first
        self.second = second
    def add(self):
        result = self.first + self.second
        return result

a = Calcul()
a.setdata(5,7)
print(a.first)
print(a.second)
print(a.add())

