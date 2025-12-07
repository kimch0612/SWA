def calc(one, op, two):
    res = 0
    if op == "+": res = one + two
    elif op == "-": res = one - two
    elif op == "*": res = one * two
    elif op == "**": res = one ** two
    elif op == "/":
        if two != 0: res = one / two
        else: print("0으로는 나누면 안 됩니다"); return
    print("계산기: %d %s %d = %d" % (one, op, two, res))

one, two = 0, 0
op = ""

one = int(input("첫번째 수를 입력하세요: "))
op = input("계산식을 입력하세요: ")
two = int(input("두번째 수를 입력하세요: "))

calc(one, op, two)