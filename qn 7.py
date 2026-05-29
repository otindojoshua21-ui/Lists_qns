list1 = [[1, 3], [5, 7], [9, 11], [13, 15, 17]]

count1 = 0
for item in list1:
    if type(item) == list:
        count1 += 1

print("Original list:")
print(list1)
print("Number of lists in said list of lists:")
print(count1)

list2 = [[2, 4], [[6, 8], [4, 5, 8]], [10, 12, 14]]

count2 = 0
for item in list2:
    if type(item) == list:
        count2 += 1

print("Original list:")
print(list2)
print("Number of lists in said list of lists:")
print(count2)