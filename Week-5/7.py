aa = []
bb = []
value = 0

for i in range(0, 10):
    value += 3 
    aa.append(value)
    print(aa)

for i in range(0, 10):
    bb.append(aa[9-i])
    print(bb)

print(bb[0], bb[-1])