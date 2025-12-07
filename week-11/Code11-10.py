inFp, outFp = None, None 
inStr = ""

inFp = open("./gif/dog2.jpg", "rb")
outFp = open("C:/Temp/dog2.jpg", "wb")

while True :
    inStr = inFp.read(1)
    if not inStr :
        break
    outFp.write(inStr)

inFp.close()
outFp.close()
print("--- 이진 파일이 정상적으로 복사되었음 ---")
