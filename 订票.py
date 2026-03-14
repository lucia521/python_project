dict1={
    'G1212':['北京南-天津南','18:06','18:39','00:33'],
    'G1567':['北京南-天津南','18:15','18:49','00:34'],
    'G8917':['北京南-天津西','18:20','18:59','00:39']
}
print('车次         出发站-到达站        出发时间           到达时间          历时时长')
for key in dict1:
    print(key, dict1[key])
    for item in dict1[key]:
        print(item)
    print()


print('车次   出发站-到达站       出发时间     到达时间     历时时长')
for key in dict1.keys():
    print(key,end=' ')
    for item in dict1[key]:
        print(item,end='\t\t ')
    print()
num=input('请输入购买的车次：')
info=dict1.get(num,'车次不存在')#检查输入车次是否存在
if info!='车次不存在':
    person=input('请输入乘车人姓名：')
    print(person,info)
else:
    print('你输入车次不存在')








