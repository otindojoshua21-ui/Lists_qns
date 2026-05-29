numbers = [22.4, 4.0, 16.22, 9.1, 11.0, 12.22, 14.2, 5.2, 17.5]

rounded = []
for num in numbers:
    rounded.append(round(num))


print("Minimum value:", min(rounded))
print("Maximum value:", max(rounded))

multiplied = []
for num in rounded:
    multiplied.append(num * 5)

unique = []
for num in multiplied:
    if num not in unique:
        unique.append(num)

unique.sort()


result = ""
for num in unique:
    result += str(num) + " "

print("Result:")
print(result.strip())