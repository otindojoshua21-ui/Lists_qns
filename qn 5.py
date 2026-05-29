numbers = [3, 4, 0, 0, 0, 6, 2, 0, 6, 7, 6, 0, 0, 0, 9, 10, 7, 4, 4, 5, 3, 0, 0, 2, 9, 7, 1]

non_zeros = []
zeros = []

for num in numbers:
    if num == 0:
        zeros.append(num)
    else:
        non_zeros.append(num)


result = non_zeros + zeros

print("Original list:")
print(numbers)
print("\nMove all zero digits to end of the said list of numbers:")
print(result)