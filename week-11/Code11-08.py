inFp, outFp = None, None 
inStr = ""

inFp = open("./gif/dog1.jpg", "r")
outFp = open("./gif/dog1111.jpg", "w")

inList = inFp.readlines()
for inStr in inList :
    outFp.writelines(inStr)

inFp.close()
outFp.close()
print("--- 파일이 정상적으로 복사되었음 ---")
