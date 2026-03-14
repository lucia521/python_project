lucknum=input("请输入你的幸运数字:")
print("我的幸运数字是:",lucknum)

age=eval(input('请输入您的年龄：'))#出来的数字为int型
print(age)
hei=eval(input('请输入您的身高：'))
print(hei)

num=eval(input('请输入数字:'))#eg：1234
print('千位为：',num//1000)#1
print('个位为：',num%10)#4

x=input('请输入一个字符串:')
if x: #非空字符串布尔值为True
    print('x是非空字符串')

num=eval(input('请输入数字：'))
print('恭喜中奖' if num==1234 else '未中奖')#简化版好理解代码少

score = eval(input('请输入你的成绩：')) #多分支结构
if score < 0 or score > 100:
    print('成绩有误')
elif 0 <= score < 60:
    print('C')
elif 60 <= score <= 90:
    print('B')
else:
    print('A')

answer=input('今天上课吗y/n')#输入y就无限循环，输入n直接结束进程
while answer=='y': #y是字符串   一定要加' '
   print('你真棒')
   answer=input('今天上课吗y/n')   #重复一遍
