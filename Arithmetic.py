"Addition "


def do_something():
    """this functions declares two variables and add them together"""
    a = 5
    b = 10
    z = a+b
    return z

result = do_something()
print(result)

result1 = do_something()
result2 = do_something()
result3 = do_something()

print(result1)
print(result2)
print(result3)

def add_numbers(x, y):
    """Adds two numbers and returns the result"""
    return x + y

result = add_numbers(7, 12)
print("Addition result:", result)

"Subtraction"
num1 = 10
num2 = 4

result = num1 - num2

print( result)

"Multiplication"
Ac=5
Bc= 8
result = Ac*Bc
print(result)

"Division"
def divide_numbers(a, b):
    """Divides a by b"""
    if b == 0:
        return "Error: Cannot divide by zero"
    return a / b

result = divide_numbers(20, 5)
print(result)
L.remove("divide_numbers",result,"Division result":)