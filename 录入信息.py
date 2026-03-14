s=set()
for i in range(1,6):
    info=input(f'请输入第{i}位好友姓名和手机号：')#f让i能去赋值
    s.add(info)
    for item in s:
     print(item)