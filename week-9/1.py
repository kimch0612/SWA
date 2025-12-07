def func1():
    global a
    a = 10
    print(a)

def func2()->None:
    print(a)

a = 20
func1()
func2()