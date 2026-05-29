list1 = [1, 2, 3, 4, 5]
list2 = [3, 4, 5, 6, 7]

difference = []

for item in list1:
    if item not in list2:
        difference.append(item)

print("List 1:", list1)
print("List 2:", list2)
print("Difference:", difference)