hap, i = 0, 0

for i in range(1, 101):
    hap += i
    print("hap = %d, i = %d" % (hap, i))
    if hap >= 1000: break

print(hap, i)