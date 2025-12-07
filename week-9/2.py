def multi(v1, v2):
    resList = []
    res1 = v1 + v2
    res2 = v1 - v2
    res3 = v1 * v2
    res4 = v1 / v2
    resList.append(res1)
    resList.append(res2)
    resList.append(res3)
    resList.append(res4)
    return resList

myList = []
myList = multi(100, 200)

for i in range(0, len(myList)): print(myList[i], end=' ')
print()