#模仿登录
i=0
while i<3:#总共有0.1.2，三次机会
    user_name=input('请输入用户名')
    password=input('请输入密码')
    if user_name=='ha' and password=='1234':
      print('登录成功请稍后')
      i=6#结束进程 或者使用break
    else:
        if i<2:
            print('用户名或密码不正确，您还有',2-i,'次机会')
    i+=1
if i == 3:
    print('对不起，请稍后再输入')




















