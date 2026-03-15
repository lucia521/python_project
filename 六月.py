nums=[1,2,3,4,5,6,7,8,9,10]
even=[x for x in nums if x%2==0]
square=[x**2 for x in even]
total=sum(square)

words={'apple','banana','apple','orange','banana','apple'}
count={}
for w in words:
    if w in count:
        count[w]+=1
    else:
        count[w]=1

s='   Hello,Python!123AI  '
clean=s.strip().lower()
result=[x for x in clean if x.isalpha()]
print(''.join(result))

even_squares=[x**2 for x in range(0,10) if x%2==0]
print(even_squares)

word_dict={word:len(word) for word in words}
print(word_dict)

numbers=[1,5,2,6,5,1,3]    #去重
print(set(numbers))
num=[x for x in numbers if numbers.count(x)==1]
print(num)

double_plus=list(map(lambda x:x*2+1,[1,2,3]))    #转换
print(double_plus)

positive_only=list(filter(lambda x:x>0,[-1,-6,1,2,3]))    #筛选
print(positive_only)



import csv
def write_csv_dict():
    headers = ["name", "age", "city", "score"]
    rows = [
        {"name": "张三", "age": 20, "city": "北京", "score": 88},
        {"name": "李四", "age": 21, "city": "上海", "score": 95},
        {"name": "王五", "age": 22, "city": "深圳", "score": 76},
    ]
    with open('students.csv','w',encoding='utf-8',newline='') as f:
        writer=csv.DictWriter(f,fieldnames=headers)
        writer.writeheader()
        writer.writerows(rows)
def read_csv_dict():
    with open('students.csv','r',encoding='utf-8',newline='') as f:
        reader=csv.DictReader(f)
        for row in reader:
            row["score"]=int(row["score"])
            print(row)
if __name__=='__main__':
    write_csv_dict()
    read_csv_dict()

import json
def save_complex_data():
    data = {
        "class": "计算机1班",
        "students": [
            {"name": "张三", "score": [88, 90, 76]},
            {"name": "李四", "score": [95, 92, 98]}
        ]
    }
    with open('students.json','w',encoding='utf-8',newline='') as f:
        json.dump(data,f,ensure_ascii=False,indent=4)

def load_and_calc():
    try:
        with open('students.json','r',encoding='utf-8',newline='') as f:
            data=json.load(f)
            for s in data['students']:
                avg=sum(s['score'])/len(s['score'])
                print(s['name'],avg)
    except FileNotFoundError:
        print('cuo')
    except Exception as e:
        print(f'cuowu:{e}')

if __name__=='__main__':
    load_and_calc()
    save_complex_data()

def safe_read_csv(filename):
    try:
        with open('filename.csv','r',encoding='utf-8') as f:
            reader=csv.DictReader(f)
            return list(reader)
    except FileNotFoundError:
        print(f'错误：{filename}不存在')
        return[]
    except PermissionError:
        print('没有读写权限')
        return []
    except Exception as e:
        print(f'错误:{e}')
        return[]
data=safe_read_csv('filename.csv')
print(data)

def count_words(text):
    import string
    text=text.lower().strip()
    for c in text:
        if c in string.punctuation:
            text=text.replace(c,' ')
    word=text.split()
    return len(word),word
a,b=count_words('HELLO,python,forget,you')
print(a,b)

def filter(nums,threhold=10,reverse=False):
    if not reverse:
        return[x for x in nums if x>threhold]
    else:
        return[x for x in nums if x<=threhold]

print(filter([1,5,12,65,49,33]))

def fact(n):
    if n==0 or n==1:
        return 1
    else:
        return n*fact(n-1)

print(fact(6))

def reverse_num(num):
    rev=str(abs(num))[::-1]
    return int(rev) if num>=0 else -int(rev)

print(reverse_num(-630120))
































