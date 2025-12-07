from tkinter import *
from tkinter import messagebox

## 함수 선언 부분 ##
def func_open() :
   messagebox.showinfo("메뉴 선택", "열기 메뉴를 선택함")
   
def func_open1() :
   messagebox.showinfo("메뉴 선택", "종료1 메뉴를 선택함")

def func_open2() :
   messagebox.showinfo("메뉴 선택", "종료2 메뉴를 선택함")
   messagebox.showinfo("메뉴 선택", "진짜 종료함")
   window.quit()
   window.destroy()
    
## 메인 코드 부분 ##
window = Tk()

mainMenu = Menu(window)
window.config(menu=mainMenu)

fileMenu = Menu(mainMenu)
mainMenu.add_cascade(label = "파일", menu = fileMenu)
fileMenu.add_command(label = "열기", command = func_open)
fileMenu.add_separator()
fileMenu.add_command(label = "종료1", command = func_open1)
fileMenu.add_separator()
fileMenu.add_command(label = "종료2", command = func_open2)

window.mainloop()
