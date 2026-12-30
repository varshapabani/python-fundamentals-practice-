num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))
num3 = int(input("Enter third number: "))

if (num1 > num2) and (num1 > num3):
    print("First number is the largest number.")
elif (num2 > num1) and (num2 > num3):
    print("Second number is largest number.")
elif (num3 > num1) and (num3 > num2):
    print("Third number is the largest number.")
elif (num1 == num2):
    print("Number 1 and number 2 are equal.")
elif (num1 == num3):
    print("Number 1 and number 3 are equal.")
elif (num2 == num3):
    print("Number 2 and number 3 are equal.")
else:
    print("All numbers are equal.")