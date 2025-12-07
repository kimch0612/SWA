n, height, sum = 0, 10, 0
sum = height

for n in range (1, 1001, 1):
    height = height * (2/3)
    sum = sum + 2 * height
    print("n=%d, height=%f, sum=%f" % (n, height, sum))
    if n > 50: break

print("Last :: n=%d, height=%f, sum=%f" % (n, height, sum))