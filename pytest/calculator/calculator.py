class Calculator:
    def type_error(self, a, b):
        if(not isinstance(a, (int, float)) or not isinstance(b, (int, float))):
            raise TypeError("Inputs must be number")
      
    def add(self, a, b):
        self.type_error(a, b)
        return a + b

    def subtract(self, a, b):
        self.type_error(a, b)
        return a - b

    def multiply(self, a, b):
        self.type_error(a, b)
        return a * b

    def divide(self, a, b):
        self.type_error(a, b)
        if b == 0:
            raise ZeroDivisionError("The division cannot be zero")
        return a / b