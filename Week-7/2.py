inStr = ""
inStr = input("문자열을 입력하세요: ")

if inStr.startswith('<') == False:
    print("<", end='')

print(inStr, end='')

if inStr.endswith(']') == False:
    print("]")