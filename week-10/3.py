def add_five(x):
    return x + 5

numb = [0, 1, 2, 3, 4]
result = list(map(add_five, numb))
print(result)