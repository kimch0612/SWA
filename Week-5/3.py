n, b, area, sum = 0, 2, 0, 0
no_halfcircle = 0
rowarea = 0

for n in range(1, 11, 1):
    no_halfcircle = 2 ** n
    area = 0.5 * b * b * 3.141592
    rowarea = no_halfcircle * area
    sum = sum + rowarea
    print(n, b, area, rowarea, sum)
    b = b * (1/(2**n))

print(n, b, area, rowarea, sum)