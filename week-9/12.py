myList = [1, 2, 3, 4, 5]
myList2 = []
# def adder(num):
#     return num+10

adder = lambda num : num + 10

for i in range(0, len(myList)):
    myList[i] = adder(myList[i])

myList2 = list(map(adder, myList))

print(myList)
print(myList2)