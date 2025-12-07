inStr = input("문자열을 입력하시오: ")

if inStr.startswith('(') and inStr.endswith(')'):
    inStr = '<' + inStr[1:-1] + '>'

print(inStr)