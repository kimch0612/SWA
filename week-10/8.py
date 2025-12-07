def selfCall(i):
    i = i+1
    print('하', end='')
    if i < 20: selfCall(i)
    else: print()

selfCall(0)