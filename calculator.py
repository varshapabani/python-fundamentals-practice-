#calculator
a = float(input("Enter value of a: "))
b = float(input("Enter value of b: "))

add = a + b
sub = a - b
mul = a * b
div = 0

if (b==0):
    print("Value of division is not possible")
else:
    div = a / b
    print("Value of division", div)


print("Value of addition", add)
print("Value of subtraction", sub)
print("Value of multiplication", mul)
