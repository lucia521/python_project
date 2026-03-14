my_name="亲兔兔"
print(my_name,"的数据类型是：",type(my_name))

print(round(0.2+0.6,2))#保留两位小数

city="沈阳"
info='''地址：阿斯弗
        收件人：收到回复
        手机号：15463766336
'''
print(city,info)
print('--------------')
print(info)

print('沈阳\n欢迎你')
print('abaabaabaaba\t案件收款付款吧')#空格
print('老师说：\"好好学习，天天向上\"')

s='HELLOWORLD'
print(s[1:6])
print(s[-9:-4])

n='2025爱你'
print(n*20)
print('爱'in n)#看在n中是否存在
print('s'in n)

y=9
x=100
x%=y
print(x)

a,b=12,15
a,b=b,a #将ab值互换
print(a,b)

num='1234'
print('千位数字为：',num[3])#得到4
print('个位数字为：',num[0])#1

n=8
if not  n%2!=0:  #因为本来语句不成立，如果没有not，print语句写的什么都不会输出，加not双重否定表肯定，可以输出
    print('n为偶数')

a=10
b=6
if a>=b: max=a
print('最大值：',max)

for i in range(100,2000):
    g=i%10
    t=i//10%10
    h=i//100
if g**3+t**3+h**3==i:
 print(i)

for i in range(1,11):
  s=0
  s+=i
print(s)


s=0
i=1
while i<100:#1-99的累加和
    s+=i
    i+=1
print(s)



for i in range(1,5):#4行
    for j in range(1,4):#内层循环列
        print('*',end='')#接着打，不是打一个*换一行
    print()#空的print语句作用是换行

for i in range(1,6):#5hang
    for j in range(1,i+1):
        print('*',end='')
    print()

for i in range(1,6):
    for j in range(1,6-i):
        print(' ',end='')     #for i in range(1,6):
                              # print(' '*(5-i)+'*'*(2*i-1))
    for k in range(1,2*i):    #六行代码简化版
        print('*',end='')
    print()

for i in range(-3,4):
    if i<0:
        print(' '*(-i)+'*'*(4+i))            #简易版！！！！！！！！！！！！
    elif i>0:
        print(' '*3+'*'*(4-i))
    else:
        print('*'*7)

for i in 'world':#不要写for i in range(world)
    if i=='d':
        break
    print(i)#输出world

s=0
for i in range(1,101):
    if i%2==1:
        continue
    s+=i
print(s)#要顶格写，不然输出的是每一步相加完的结果

s=0
i=1
while i<=100:
    if i%2==1:
       i+=1            #while语句中一定要写，用来改变变量，for语句不用写
       continue
    i+=1
    s+=i
print(s)

for i in range(6):#表示0-5中的数
    pass#没有pass只有上面语句就会报错

for i in range(1,10):
    for j in range(1,i+1):
        print(str(j)+'*'+str(i)+'='+str(j*i),end='\t')
    print()

s='helloworld'
print(s[0:5:1])#索引

#创建列表
l=['hello',66,10.6]
print(l)#结果含有[]
p=list(range(1,10,2))#输出1-9，步长为2的数，1.3.5.7.9
print(p)
a=list('hello')
print(a)
print(a.count('h'))#a中h的数量

l=[4,52,12,59,50,6]      #若为单词，排序先大写后小写，也可l.sort(key=str.lower),将所有单词变为小写进行排序
l.sort()
print(l)     #按升序排列

l=[4,52,12,59,50,6]
l.sort(reverse=True)
print(l)      #降序

lst=[
    ['城市','环比','同比'],
    ['北京',102,103],
    ['上海',104,526]
]
for i in lst:       #列表语句
    for j in i:
        print(j,end='\t')   #\t制表符会产生一个较宽的间隔，使得各列内容能够对齐，看起来像表格的一行。
    print()

lst2=[[j for j in range(6)]for i in range(4)]    #四行六列列表
print(lst2,end='\t')
print()

for i in range(3):      # 外层循环，控制行数（这里会循环3次，即3行）
    for j in range(5):  # 内层循环，控制每行的列数（这里每行循环5次，即5列）
        print(j, end='\t') # 打印j的值，用制表符结尾而不是换行
    print()             # 一行结束后换行

for i in range(3):      # 外层循环，控制行数（这里会循环3次，即3行）
    for j in range(5):  # 内层循环，控制每行的列数（这里每行循环5次，即5列）
        print(j, end='\n') # 打印j的值，每行输出一个字母，换行
    print()             # 一行结束后换行

a=['ffks',[10,20],'dkvvf','ssss']
print(a)
b=tuple('weight')
print(b)
c=tuple([1,2,25])
print(c)

t=[i for i in range(1,5)]
print(t)
t=tuple(t)
print(t)

t=(i for i in range(1,5))
print(t)
t=tuple(t)
print(t)

for i in range(1,2):
    for j in range(1,5):
      if j==1:
        print('(',i*j,',',end='\t')
      elif j==4:
        print(i*j,')',end='\t')
      else:
        print(i*j,',',end='\t')

t=(i for i in range(1,5))
print(t)
print(t.__next__())#把元素拿出来
print(t.__next__())
print(t.__next__())
print(t.__next__())
t=tuple(t)
print(t)

d={10:'cat',20:'dog',30:'horse',20:'fish'}#覆盖
print(d)
a=[10,20,60]
b=['a','b','c']
c=zip(a,b)
print(c)
d=dict(c)
print(d)

a=dict(cat=1,dog=2,horse=3)
print(a)

s=set('helloworld')#乱序
print(s)

s=set(range(1,11))
print(s)

A={10,12,13,50}
B={10,20,30,50}
print(A&B)#交
print(A|B)#并
print(A-B)#差
print(A^B)#补

s={10,20,30,50}
for item in s:
    print(item)
for index,item in enumerate(s):               #index检索起始索引
    print(index,'-->',item)

a={10,20,30,50}    #输出为集合形式
print(a)
a={i for i in range(1,9)}     #输出为集合形式
print(a)

                       #列表list []
                       #元组tuple ()
                       #字典dict  {key:value}
                       #集合set  {}

s='hellowiorlldhello'
n=''
for item in s:
    if item not in n:
        n+=item
print(n)
l=''
for i in range(len(s)):
    if s[i]not in l:
        l+=s[i]
print(l)

import re                     #实现正则表达式操作
pattern='\d\.\d+'
s='I study python every day'
match=re.match(pattern,s,re.I)
print(match)
s2='3.13 I study python every day'
match2=re.match(pattern,s2)
print(match2)

import re
pattern='黑客|反爬'#|表示或者
s='我想成为黑客，并学习反爬技能'
new_s=re.sub(pattern,'xxx',s)
print(new_s)

s='hello?wo!rk'              #分割！！！！！
pattern='[?|!]'
l=re.split(pattern,s)
print(l)

s='hellopeople'                    #居中
d=str.center(s,20)
print(d)

l=['京8888','津6666','辽8866']
for item in l:
    area=item[0:1]
    print(item,'归属地为:',area)

list=[
    ['01','电风扇',500],
    ['02','冰箱',600]
]
for item in list:
    for i in item:
        print(i,end='\t')
    print()

def get_sum(num):
    s=0
    for i in range(1,num+1):
        s+=i
    print(f'1到{num}之间的累加和为:{s}')

get_sum(10)
get_sum(100)

def c(a,b):
    return a+b
print(c(10,20))
#匿名函数
s=lambda a,b:a+b
print(s(10,20))

def c(n):
    if n==1:
        return 1
    else:
        return n*c(n-1)
print(c(10))#相当于可多次调用
print(c(5))

def c(n):
    if n==1 or n==2:
        return 1
    else:
        return c(n-1)+c(n-2)
print(c(10))
for i in range(1,10):
    print(c(i),end='\t')
print()

print(abs(100))#绝对值
print(divmod(14,5))#商和余数
#print(max('hello'))#o 显示类型错误 int型不可使用

s = [1,5,3,6,2,9,8]
s.sort()
print(s)
s.sort(reverse=True)
print(s)










































































































