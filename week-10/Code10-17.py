from tkinter import *

window = Tk()

mainMenu = Menu(window)
window.config(menu = mainMenu)

fileMenu = Menu(mainMenu, tearoff=0)
mainMenu.add_cascade(label = "메뉴", menu = fileMenu)
fileMenu.add_command(label = "파일 불러오기")
fileMenu.add_separator()
fileMenu.add_command(label = "파일 저장하기")
fileMenu.add_separator()
fileMenu.add_command(label = "파일 새로운 이름으로 저장")
fileMenu.add_separator()
fileMenu.add_command(label = "종류")
fileMenu.add_separator()
fileMenu.add_command(label = "종료")

window.mainloop()
