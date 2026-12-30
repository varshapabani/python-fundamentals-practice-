def find_largest(a, b, c):
    if (a > b) and (a > c):
        return "Value of A is the largest of all."
    elif (b > a) and (b > c):
        return "Value of B is the largest of all."
    elif (a == b):
        return "Values of A and B are equal."
    elif (b == c):
        return "Values of B and C are equal."
    elif (c == a):
        return "Values of A and C are equal."
    elif (a == b) and (b == c):
            return "All values are equal."
    else:
        return "Value of C is the largest of all."

print(find_largest(3, 10, 7))