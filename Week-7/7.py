coffee = 0
cStr = ""
coffee = int(input("어떤 커피를 드릴까요? (1.보통, 2:설탕, 3:블랙): "))
print("\n#1. 뜨거운 물을 준비한다.")
print("#2. 종이컵을 준비한다.")

if coffee == 1: cStr = "보통"
elif coffee == 2: cStr = "설탕"
elif coffee == 3: cStr = "블랙"
else: cStr = "아무"

print("#3. %s커피를 탄다" % (cStr))
print("#4. 물을 붓는다")
print("#5. 스푼으로 젓는다.\n")
print("완료")