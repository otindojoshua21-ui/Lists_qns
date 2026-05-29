color_names = ["Black", "Red", "Maroon", "Yellow"]
color_codes = ["#000000", "#FF0000", "#800000", "#FFFF00"]

result = []

for i in range(len(color_names)):
    dictionary = {
        "color_name": color_names[i],
        "color_code": color_codes[i]
    }
    result.append(dictionary)

print(result)