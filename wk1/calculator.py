class Calculator:
    def add (self,x,y):
        return x + y
    def subtract(self,x,y):
        return x - y
    def multiply(self,x,y):
        return x * y
    def divide(self,x,y):
        if (y == 0):
            return ZeroDivisionError("Cannot divide by 0")
        return x/y
    
calc = Calculator()

x,y = map(int,input().split())
operation = input()

match operation:
    case '+':
        print(calc.add(x,y))
    case '-':
        print(calc.subtract(x,y))
    case '*':
        print(calc.multiply(x,y))
    case '/':
        print(calc.divide(x,y))



