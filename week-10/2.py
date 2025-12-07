li1 = [1, 2, 3]
li2 = [4, 5, 6]
li3 = [7, 8, 9]

sum_list = list(map(lambda x, y, z : x * y + z, li1, li2, li3))

print(sum_list)