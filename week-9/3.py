def para2_func(v1, v2):
    return v1 + v2, v1 * v2

def para3_func(v1, v2, v3):
    return v1 + v2 + v3, v1 * v2 * v3

ress1, ress2 = para2_func(10, 20)
print(ress1, ress2)
print(para3_func(10, 20, 30))