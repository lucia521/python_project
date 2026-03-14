row=eval(input('请输入菱形行数：'))
while row%2==0:
    print('请重新输入菱形行数：')
    row = eval(input('请输入菱形行数：'))
top=(row+1)//2
bottom=(row-1)//2
for i in range(1,top+1):
    for j in range(1,top-i+1):
        print(' ',end='')
    for k in range(1,2*i):
        print('*',end='')
    print()
for i in range(1,bottom+1):
    for j in range(1,i+1):
      print(' ',end='')
    for k in range(1,2*bottom+2-2*i):
      print('*',end='')
    print()

row = eval(input('请输入菱形行数：'))
while row % 2 == 0:
    print('请重新输入菱形行数：')
    row = eval(input('请输入菱形行数：'))
top = (row + 1) // 2
bottom = (row - 1) // 2
for i in range(1, top + 1):
    for j in range(1, top - i + 1):
        print(' ', end='')
    for k in range(1, 2 * i):
       if k==1 or k==2*i-1:
        print('*', end='')
       else :
        print(' ', end='')
    print()
for i in range(1, bottom + 1):
    for j in range(1, i + 1):
        print(' ', end='')
    for k in range(1, 2 * bottom + 2 - 2 * i):
        if k==1 or k==2 * bottom + 2 - 2 * i-1:
            print('*', end='')
        else :
            print(' ', end='')
    print()





















































