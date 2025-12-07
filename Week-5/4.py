sum, n = 0, 0

for n in range(1, 200, 1):
    sum = sum + 1 / (n**2)
    print("n = %d, sum = %f" % (n, sum))