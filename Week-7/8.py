def Coffee_Machine(coffee = 4) -> None:
    if coffee != '': coffee = int(coffee)
    print("#1. 뜨거운 물을 준비한다.")
    print("#2. 종이컵을 준비한다.")
    if coffee == 1: cStr = "보통"
    elif coffee == 2: cStr = "설탕"
    elif coffee == 3: cStr = "블랙"
    else: cStr = "아무"
    print("#3. %s커피를 탄다" % (cStr))
    print("#4. 물을 붓는다")
    print("#5. 스푼으로 젓는다.")
    print("완료\n")

Coffee_Machine(input("A 손님 어떤 커피를 드릴까요? (1.보통, 2:설탕, 3:블랙): "))
Coffee_Machine(input("B 손님 어떤 커피를 드릴까요? (1.보통, 2:설탕, 3:블랙): "))
Coffee_Machine(input("C 손님 어떤 커피를 드릴까요? (1.보통, 2:설탕, 3:블랙): "))