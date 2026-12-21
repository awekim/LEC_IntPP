class MyClass:
    def __init__(self, value):
        self.value = value
        print("Class is created!, Value =", self.value)
    
    def __del__(self):
        print("Class is deleted!")
        
d = MyClass(10)
del d
