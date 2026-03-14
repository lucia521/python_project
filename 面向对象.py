class FatherA():
    def __init__(self, name):         #实例属性 __init__
        self.name = name


def showA(self):
    print('父类A中的方法')


class FatherB():
    def __init__(self, age):
        self.age = age

    def showB(self):
        print('父类B中的方法')

class Son(FatherA, FatherB):
    def __init__(self, name, age,gender):
        FatherA.__init__(self, name)
        FatherB.__init__(self, age)
        self.gender =gender

def demo():
    print('hello world')
demo()
print(dir(demo))#    dir   查看对象内所有属性及方法

class Cat:
    def eat(self):              #类属性
       print('小猫爱吃鱼')
    def drink(self):
        print('小猫爱喝水')
tom=Cat()
tom.eat()
tom.drink()
tom.name ='Tom'#      直接增加属性

print(tom)
print(dir(tom))

class A:
    def eat(self):
        print("爱吃")                     #单继承
                                         # 多继承用class C(A,B)

class B(A):
    def drink(self):
        print('好喝')
    def __test(self):          #私有方法这样表示
        print('私有方法')

    def eat(self):
        print("bu爱吃")
b = B()
b.eat()
b.drink()

#super().__init__()    super语句调用父类的作用

class Tool(object):      #正常括号里什么也没有，想填只能填object 不能填self
    count = 0
    def __init__(self, name):
        self.name=name
        Tool.count += 1
tool1 = Tool('斧头')
tool2 = Tool('榔头')
print('工具数量为：%d' % Tool.count)   #%s 指插入字符串  %d指插入整数
print(Tool.count)

class Tool(object):
    count = 0
    @classmethod
    def tool_count(cls):
        print('工具的数量为：%d' % cls.count)#定义怎么输出
    def __init__(self, name):            #定义计算步骤
        self.name=name
        Tool.count += 1
Tool1=Tool('斧头')
Tool2=Tool('菜刀')
Tool.tool_count()

class Dog(object):
    @staticmethod
    def run():
        print('run')
Dog.run()  #通过类名.的方式调用静态方法，不用创建对象



class Student:                                  #运行不起来
    def __init__(self,name,age):
        self.name=name
        self.age=age
    def show(self):
        print(f"我叫{self.name},今年{self.age}岁了")
stu=Student('dsf',13)
stu1=Student('fde',42)
lst=[stu,stu1]
for item in lst:
    item.show()
print(stu.name,stu.age)

class Student:
    def __init__(self,name,age):
        self.name=name
        self.__age=age#私有的实例属性

class Musicplayer(object):
    def __new__(cls, *args, **kwargs):
        print("创建对象，分配空间")#创建对象时，new方法会自动被调用
        instance = super().__new__(cls)#为对象分配空间,父类调用new方法
        return instance#返回对象的引用
    def __init__(self):
        print('播放器')
player=Musicplayer()
print(player)





















