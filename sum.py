def calculate_sum(n):
    total = 0
    for count in range(1, n+1):
        total = total + count
    return total

print(calculate_sum(5))