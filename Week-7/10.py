def calc(calcStr) -> int:
    if '+' in calcStr:
        calcStr = calcStr.split('+')
        return int(calcStr[0]) + int(calcStr[1])
    elif '-' in calcStr:
        calcStr = calcStr.split('-')
        return int(calcStr[0]) - int(calcStr[1])
    elif '*' in calcStr:
        calcStr = calcStr.split('*')
        return int(calcStr[0]) * int(calcStr[1])
    elif '/' in calcStr:
        calcStr = calcStr.split('/')
        return int(calcStr[0]) / int(calcStr[1])
    else:
        return "잘못된 계산식"

print(calc(input("계산식을 입력하세요: ")))