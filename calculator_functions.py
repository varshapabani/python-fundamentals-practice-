
def add(a, b):
    result = a + b
    return result
print("Addition value is", add(2, 2))

def sub(a, b):
    result = a - b
    return result
print("Subtraction value is", sub(3, 2))
    

def mul(a, b):
    result = a * b
    return result
print("Multiplication value is", mul(5, 2))

def div(a, b):
    if b == 0:
        return "Division is not possible"
    else:
        result = a/ b
        return result
     
print(div(4, 0))