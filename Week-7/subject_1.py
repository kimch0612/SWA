# 6주차 과제

bStr = "파이썬은완전재미있어요"
aStr = ""

for i in range(0, len(bStr)):
    if i % 2 != 0: aStr += "#"
    else: aStr += bStr[i]

print(aStr)