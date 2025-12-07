n, b, area, sum = 0, 2, 0, 0
for n in range(1, 31, 1):
    area = b * b
    sum = sum + area
    print(n ,b, area, sum)
    b = b * 0.5 * 1.414213
print(n, b, area, sum)