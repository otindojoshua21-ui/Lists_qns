sample_list = ['p', 'q']
n = 5
result = []
for i in range(1, n + 1):
    for item in sample_list:
        result.append(item + str(i))
print(result)



