try:
    a=eval(input('请输入一个整数：'))
    b=eval(input('请输入另一个整数:'))
    result=a/b

except ZeroDivisionError:
    print('除数不能为0')
except ValueError:
    print('不能输非整数的东西')
except BaseException:
    print('未知异常')
else:
    print(result)
finally:
    print('程序执行结束')

try:
    gender=input('请输入您的姓别：')
    if gender!='男' and gender!='女':
       raise Exception('性别只能是男女')
    else:
        print('您的性别是：',gender)
except Exception as e:
    print(e)   #将性别只能是男女输出

try:
    s=eval(input('请输入成绩:'))
    if 0<=s<=100:
        print('你的成绩为:',s)
    else:
        raise Exception('分数不正确')
except Exception as e:
    print(e)




















