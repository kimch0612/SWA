from tkinter import *
from tkinter.simpledialog import *

pStr = "당신이 입력한 숫자는 "

## 함수 선언 부분 ##
window = Tk()
window.geometry("400x100")

label1 = Label(window, text = "입력된 값 : ")
label1.pack()

value = askinteger("확대 배수", "주사위 숫자(1~6)을  입력하세요", minvalue = 1, maxvalue = 6)

label1.configure(text = pStr + str(value) + "입니다.")
window.mainloop()
