'''
classmates=['Machael','Bob','Tracy']
classmates.append('Adam')
classmates.insert(0,'Jack')
classmates[2]='Jenny'
print(classmates)
L=[123,'Apple',True]
s=['python','java',['asp','php'],'scheme']
print(len(s),len(L))
L=[]
print(len(L))
tuple与list
tuble用小括号（）而list要用中括号【】
'''
from os import write

'''
L=[
    ['Apple','Google','Microsoft'],
    ['Java','Python','Ruby','PHP'],
    ['Adam','Bart','Bob']
]
print(L[0][0])
print(L[1][1])
print(L[2][2])
age = 20
if age >= 18:
    print('你的年龄是',age)
    print('Adult')
age = 12
print('Your Age is %s' % age)
if age >= 18:
    print('adult')
elif age>=6:
    print('teenager')
else:
    print('kid')
s = input('birth=')
birth = int(s)
if birth <= 2000:
    print('00前')
else:
    print('00后')
input返回类型为str,不能直接与整形数据做比较
'''
'''
height = 1.75
weight = 80.5
bmi = weight / height ** 2
if bmi < 18.5:
    print('过轻')
elif bmi < 25:
    print('正常')
elif bmi < 28:
    print('过重')
elif bmi < 32:
    print('肥胖')
else:
    print('严重肥胖')
score = 'B'
if score == 'A':
    print('A')
elif score == 'B':
    print('B')
elif score == 'c':
    print('C')
else:
    print('invalid score.')
score = 'B'
match score:
    case 'A':
        print('A')
    case 'B':
        print('B')
    case 'C':
        print('C')
    case _:#_表示匹配到其他情况
        print('invalid score.')
match语句除了可以匹配简单的单个值外，还可以匹配多个值、匹配一
定范围，并且把匹配后的值绑定到变量：
'''
'''
age = 15
match age:
    case x if x <= 10:
        print(f'< 10 years old: {x}')
    case 10:
        print('10 years old')
    case 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18:
        print('11~18 years old.')
    case 19:
        print('19 year old.')
    case _:
        print('not sure.')
在上面这个示例中，第一个case x if x < 10表示当age < 10成立
时匹配，且赋值给变量x，第二个case 10仅匹配单个值，第三个case
11|12|...|18能匹配多个值，用|分隔。
匹配列表
match语句还可以匹配列表，功能非常强大。

我们假设用户输入了一个命令，用args = ['gcc', 'hello.c']存储，
下面的代码演示了如何用match匹配来解析这个列表：
args = ['gcc','hello.c','world.c']
#args = ['gcc']
#args = ['clean']
match args:
    case ['gcc']:
        print('gcc: missing source file(s).')
    case ['gcc', file1, *files]:
        print('gcc complie: '+ file1 + ',' + ','.join(files))
    case ['clean']:
        print('clean')
    case _:
        print('invalid command.')
第一个case ['gcc']表示列表仅有'gcc'一个字符串，没有指定文件名，
报错；
第二个case ['gcc', file1, *files]表示列表第一个字符串是'gcc'
，第二个字符串绑定到变量file1，后面的任意个字符串绑定到*files
（符号*的作用将在函数的参数中讲解），它实际上表示至少指定一个文件；
第三个case ['clean']表示列表仅有'clean'一个字符串；
最后一个case _表示其他所有情况。
可见，match语句的匹配规则非常灵活，可以写出非常简洁的代码。
'''
# 这是单行注释
'''
这是多行注释
可以写好多行
'''
'''
# 合法变量
name='小明'
age=18
height=1.75
is_student=True
print(name)
print(age)
print(height)
print(is_student)
'''
'''
a=b=c=100##多变量赋同值
x,y,z=10,20,30#一行多变量赋值
m=5
n=8
m,n=n,m
print(m,n)
'''
'''
name='关关'
sex='男'
telephone=13633185129
grade=100
print(name)
print(sex)
print(telephone)
print(grade)
'''
'''
# 整型int
num1=20
# 浮点float
num2=3.14
# 字符串str
s='Python入门'
# 布尔bool
flag1=True
flag2=False
# 空值None
n=None
#查看类型type()
print(type(num1))
print(type(num2))
print(type(s))
print(type(flag1))
print(type(flag2))
print(type(n))
'''
'''
a='18'
age=int(a)
print(age,type(age))
'''
'''
b='3.14'
pi=float(b)
print(pi,type(pi))
'''
'''
c=666
s_c=str(c)
print(s_c,type(s_c))
'''
'''
num1=18
num2=3.14
s='wangqiang'
print(num1)
print(num2)
print(s)
'''
'''
print('我正在学Python')
'''
'''
print('姓名：','关关','年龄：','21')
'''
'''
name=input('请输入您的名字：')
print('你好，',name)
'''
'''
age=int(input('请输入您的年龄：'))
print('明年年龄：',age+1)
'''
'''
name=input('请输入您的姓名：')
age=int(input('请输入您的年龄：'))
print(f'我的名字是{name},今年{age}岁')
'''
'''
a=int(input('请输入第一个数：'))
b=int(input('请输入第二个数：'))
print('两数之和为',a+b)
print('两数之差为',a-b)
'''
'''
num1=18
num2=3.14
s='wangqiang'
print(type(num1))
print(type(num2))
print(type(s))
'''
'''
age=18
if age>=18:
    print('你已成年，可以进入')
print('程序结束')
'''
'''
age=18
if age>=18:
    print('你已成年，可以进入')
else:
    print('未成年')
'''
'''
score=int(input('请输入您的分数：'))
if score>=90:
    print('等级A（优秀）')
elif score>=80:
    print('等级B（良好）')
elif score>=60:
    print('等级C（及格）')
else:
    print('不及格')
'''
'''
age=int(input('请输入你的年龄：'))
if age>=18:
    has_license=input('你是否有驾照？（是/否）')
    if has_license=='是':
        print('可以开车上路')
    else:
        print('成年了但没驾照，不允许上路')
else:
    print('未成年，不允许上路')
'''
'''
year=int(input('请输入一个年份：'))
if year%4==0:
    if year%100==0 and year%400!=0:
        print('否')
    elif year%100==0 and year%400==0:
        print('是')
    else:
        print('是')
else:
    print('否')
'''
'''
year=int(input('请输入年份：'))
if(year%4==0 and year%100!=0 or year%400==0):
    print('是闰年')
else:
    print('不是闰年')
'''
'''
i=1
while i<=5:
    print(i)
    i+=1
'''
'''
i=1
sum=0
while i<=100:
    sum+=i
    i+=1
print(sum)
'''
'''
password='123456'
while True:
    input_pwd=input('请输入密码：')
    if input_pwd==password:
        print('密码正确，登陆成功')
        break
    else:
        print('密码错误，请输入密码：')
'''
'''
i=1
while i<=100:
    while i % 2 == 0:
        print(i)
        break
    i+=1
'''
'''
i=1
while i<=100:
    if i%2==0:
        print(i)
    i+=1
'''
'''
for i in range(1,6):
    print(i)
'''
'''
for i in range(0,11,2):
    print(i)
'''
'''
test='Python入门'
for char in test:
    print(f'当前字符为{char}')
'''
'''
sum=0
for i in range(1,101):
    sum+=i
print(sum)
'''
'''
total=0
for i in range(1,101):
    total+=i
print(f'1-100的累加和为{total}')
'''
'''
for i in range(1,10):
    for j in range(1,i+1):
        print(f'{j}*{i}={j*i}',end='\t')#\t表示不换行，用制表符分隔
    print()
'''
'''
for i in range(1,10):
    for j in range(1,i+1):
        print(f'{j}*{i}={i*j}',end='\t')
    print()
'''
'''
for i in range(1,101):
    if i%3==0:
        print(i)
'''
'''
import random
target=random.randint(1,10)#生成1-10的随机数
print('猜字数游戏：猜1-10之间的数字，猜对就结束！')
while True:
    guess=int(input('请输入数字：'))
    if guess==target:
        print(f'恭喜你答对了！答案就是{target}')
        break
    elif guess<target:
        print('小了')
    elif guess>target:
        print('大了')
'''
'''
import random
target=random.randint(1,10)
while True:
    guess = int(input('输字'))
    if guess==target:
        print(f'猜对了，答案就是{target}')
        break
    elif guess<target:
        print('小了')
    elif guess>target:
        print('大了')
'''
'''
for i in range(1,11):
    if i==5:
        continue
    print(f'{i}',end=' ')
    i+=1
'''
'''
num=int(input('请输入一个正整数：'))
if num<=1:
    print(f'{num}不是质数')
else:
    for i in range(2,num):
        if num%i==0:
            print(f'{num}bu是质数')
            break
    else:
        print(f'{num}是质数')
'''
'''
num=int(input('数字：'))
if num<=1:
    print(f'{num}不是质数')
else:
    for i in range(2,num):
        if num%i==0:
            print(f'{num}不是质数')
            break
    else:
        print(f'{num}是质数')
'''
'''
a=int(input('请输入数字a:'))#简易计算机
b=int(input('请输入数字b:'))
c=input('请输入运算符:')
if c=='+':
    print(f'{a}+{b}={a+b}')
elif c=='-':
    print(f'{a}-{b}={a-b}')
elif c=='*':
    print(f'{a}*{b}={a*b}')
elif c=='/':
    print(f'{a}/{b}={a/b}')
'''
'''
fruit=['苹果','香蕉','橙子','芒果']
# print(fruit[0])
# print(fruit[-1])
# print(fruit[1:3])#切片操作： list[start:end:step] （左闭右开）
print(fruit[::2])
'''
'''
# - 核心知识点：- 增加： append() 、 insert() 、 extend()
# - 删除： pop() 、 remove() 、 del
# - 修改：直接赋值  list[index] = new_value
# - 查询： index() 、 count()
fruit=[]
fruit.append('葡葡')
fruit.append('葡萄')
fruit.insert(1,'草莓')
fruit.extend(['西瓜','梨'])
print(fruit)
print('删除之后')
# fruit.pop()   删除最后一个元素
# fruit.pop(1)  删除指定位置的元素
# fruit.remove('西瓜')删除指定元素
# del fruit[0]  删除索引为0的元素
print('改变之后')
# fruit[0]='榴莲' 直接赋值
print(fruit)
# 查 index()  count()
print(fruit.index('梨'))
print(fruit.count('草莓'))

#增：append列表加元素   list.append('元素')
# insert在指定位置插入元素  list.insert(x,'元素')
# extend合并列表          list.extend(['元素一','元素二',.....])
'''
'''
nums=[165,98,37,49,55,69,91]
print('最大值',max(nums))
print('最小值',min(nums))
print('平均值',sum(nums)/len(nums))#len()列表长度
'''
'''
nums=[165,98,37,49,55,69,91]
for index,value in enumerate(nums):
    print(f'索引{index}:{value}')
'''
'''
colors=('红','绿','蓝')
single=(5,)
# print(colors[0])
# print(colors[1:])
# colors[0]='紫'
'''
'''
def get_user_info():
    return '张三',18,'男'
name,age,gender=get_user_info()
print(name,age,gender)
'''
'''
student={
    'name': '小明',
    'age': 18,
    'gender': '男',
    'score': {'语文': 90,'数学': 95}
}
'''
'''
# print(student.get('name'))
# print(student.get('height',180))
# print(student.get('height'))
# print(student.get('age'))
# student['grade']='高一'
# student['age']=19
# print(student)
# student.pop('gender')#删除指定键值对
# student.popitem()   #删除最后一个键值对
# del student['score']#删除指定键值对
# student.clear()     #清空字典
# print(student)
for key in student.keys():
    print(key,end=' ')
print()
for value in student.values():
    print(value,end=' ')
print()
print()
for k,v in student.items():
    print(f'{k}:{v}')
'''
'''
score={'张三': 85,'李四':99,'王五':77}
# if score.get('张三')>score.get('李四') and score.get('张三')>score.get('王五'):
#     print('张三')
# elif score.get('李四')>score.get('张三') and score.get('李四')>score.get('王五'):
#     print('李四')
# else:
#     print('王五')
max_score=max(score.values())
for name,value in score.items():
    if value == max_score:
        print(f'{name}:{value}')
'''
'''
s1={1,4,2,3,3,}
s2=set([1,2,2,3])
# print(s2)
s1.add(5)       #添加一个元素
s1.remove(2)    #删除指定元素（不存在不报错）
s1.discard(10)  #删除指定元素（不存在不报错）
s1.pop()        #随机删除一个元素
print(s1)
'''
'''
a={1,2,3,4}
b={3,4,5,6}
print(a&b)#交集
print(a|b)#并集
print(a-b)#差集
print(a^b)#对称差集（两者不共有的元素）{1，2，5，6}
'''
'''
list=[1,2,3,3,4,4,4,5,5,9,6,7]
s1=set(list)
print(s1)
'''
'''
student={
    'name':'关关',
    'age':18,
    'sex':'男',
    'score':{'数学':100,'语文':99}
}
student['name']='guanguan'
print(student.get('name'))
for key in student.keys():
    print(key,end=' ')
print()
for value in student.values():
    print(value,end=' ')
'''
'''
# def add_num(a,b):
#     return a+b
#     print(f'两数之和为{a+b}')
def add_num(a,b):
    result=a+b
    print(f'两数之和为{result}')
add_num(15,89)
add_num(19,10)
'''
'''
# def greet(name,msg='你好'):
#     print(f'{msg},{name}!')
def greet(name,msg='你好'):
    print(f'{name},{msg}!')
greet('小明')
greet('小美','早上好')
greet(msg='晚上好',name='小刚')
'''
# def mutiply(a,b):
#     return a*b
# result=mutiply(5,6)
# print(f'乘积是{result}')
'''
def mutiply(a,b):
    return a*b
result=mutiply(4,5)
print(f'乘积是{result}')
'''
'''
count=0
def add_count():
    global count
    count+=1
    print(f'函数内count：{count}')
add_count()
print(f'函数外count:{count}')
'''
'''
count=0
def add_num():
    global count
    count +=1
    print(f'函数内{count}')
add_num()
print(f'函数外{count}')
'''
'''
def text():
    x=10
    print(x)
text()
# print(x)
'''
'''
def text():
    x=10
    print(x)
text()
'''
#定义一个函数，判断输入的数是否为偶数，返回True/False
'''
def judge(x):
    if x%2==0:
        print(True)
    else:
        print(False)
judge(int(input('请输入一个数字：')))
'''
# 写一个函数，接收一个列表，返回列表中所有奇数的和
'''
def sum_odd(numbers):
    total=0
    for num in numbers:
        if num%2!=0:
            total+=num
    return total
numbers=[]
i=int(input('请输入您要的列表的元素数量：'))
for x in range(0,i):
    numbers.append(int(input('请输入元素：')))
print(sum_odd(numbers))
'''
'''
def caculate(a,b,s):
    if s=='*':
        return a*b
    elif s=='+':
        return a+b
    elif s=='-':
        return a-b
    else:
        return a/b
a,b=map(int,input('请输入要算的数字：(用空格分隔)').split( ))
s=input('请输入运算符：（+ - * /）')
print(caculate(a,b,s))
'''
'''
def caculate_BMI(height,weight):
    BMI=weight/(height**2)
    if BMI<18.5:
        return f'你的BMI是{BMI:.1f},偏瘦'
    elif BMI<24:
        return f'你的BMI是{BMI:.1f},正常'
    else:
        return f'你的BMI是{BMI:.1f},偏胖'
height,weight=map(float,input('请输入您的身高和体重：（用空格隔开）').split())
print(caculate_BMI(height,weight))
'''
'''
s='hello,python'
print(s[0])     #取第一个字符
print(s[-1])    #取最后一个字符
print(s[2:6])   #切片：从索引2到5
print(s[::-1])   #字符串反转
'''
'''
s='hello,python'
print(s[0])
print(s[-1])
print(s[2:6])
print(s[::-1])  #索引（1）：索引（2）：step
'''
'''
s='hello python,hello world'
print(s.find('hello'))  #返回首次出现的索引
print(s.count('hello')) #统计出现次数
print(s.index('hello')) #找不到会报错，和find区别
'''
'''
s='hello python,hello world'
# print(s.find('python'))
# print(s.count('python'))
# print(s.index('python'))
# print('hello'.upper())              #全大写
# print('python'.lower())             #全小写
# print('hello world,python'.title()) #每个单词首字母大写
print('hello'.upper())
print('python'.lower())
print('python'.title())
'''
'''
# s='  hello ,pthon  '
# print(s.strip())                #去除两端空白
# print('abc123'.strip('abc'))    #去除两端指定字符
# print('abc123abc'.strip('abc'))
s='  hello world  '
print(s.strip())
print('123abc123'.strip('123'))
'''
'''
# s='apple,banana,orange'
# print(s.split(','))                         #按逗号分隔成列表
# print(' '.join(['hello','world']))          #用空格拼接链表
# print(s.replace('apple','grape'))  #替换指定内容
s='apple,banana,orange'
print(s.split(' '))
print(' '.join(s))
print(s.replace('apple','banana'))
'''
'''
# print('text.txt'.endswith('.txt'))  #判断是否以.txt结尾
# print('12345'.isdigit())            #判断是否全为数字
# print('python'.isalpha())           #判断是否全为字母
print('text.txt'.startswith('text'))
print('text.txt'.endswith('.txt'))
print('1234567'.isdigit())
print('sdhjgal'.isalpha())
print('s1dhjgal'.isalpha())
'''
'''
user_name=input('请输入您的用户名：（只能包含字母和数字）')
user_pwd=input('请输入您的密码：（只能包含字母和数字）')
if len(user_name)<6 or len(user_name)>12:
    print('用户名长度应在6-12位！')
elif not user_name.isalnum():#.sialnum()判断是否都是字母或数字
    print('用户名只能包含数字和字母')
elif len(user_pwd)<6 or len(user_pwd)>12:
    print('密码长度应在6-12位')
elif not (any(c.isdigit() for c in user_pwd) and any(c.isalpha() for c in user_pwd)):
    print('密码必须同时包含字母和数字')
else:
    print('校验通过')
'''
'''
# with open('test.txt','w',encoding='utf-8') as f:
#     f.write('第一行内容\n')
#     f.write('第二行内容\n')
#with open('test.txt','w',encoding='utf-8') as f:
    f.write('第一行内容\n')
    f.write('第二行内容\n')
'''
'''
# with open('test.txt','r',encoding='utf-8') as f:
#     content=f.read()
#     print(f'全部内容\n{content}')
#with open('test.txt','r',encoding='utf-8') as f:
#    content=f.read()
#    print(f'全部内容如下：\n{content}')
'''
'''
 #with open('test.txt','r',encoding='utf-8') as f:
 #    f.seek(0)
 #    lines=f.readlines()
 #    print('按行读取：',lines)
#with open('test.txt','r',encoding='utf-8') as f:
#    f.seek(0)
#    lines=f.readlines()
#    print('按列输出',lines)
'''
'''
# with open('test.txt','a',encoding='utf-8') as f:
#     f.write('追加的第三行内容：\n')
#with open('test.txt','a',encoding='utf-8') as f:
#    f.write('追加的第好几行内容\n')
'''
'''
# with open('test.txt','r',encoding='utf-8') as f:
    content=f.read()
    print('全部内容如下\n',content)
'''
'''
# import csv
# data = [
#     ['姓名','年龄','城市'],
#     ['张三',18,'北京'],
#     ['李四',20,'上海'],
#     ['王五',19,'广州']
# ]
# with open('data.csv','w',encoding='utf-8',newline='') as f:
#     writer=csv.writer(f)
#     writer.writerows(data)
# import csv
# data=[
#     ['姓名','年龄','城市'],
#     ['张三','18','北京'],
#     ['李四','19','上海'],
#     ['王五','20','深圳']
# ]
# with open('data.csv','w',encoding='utf-8',newline='') as f:
#     writer=csv.writer(f)
#     writer.writerows(data)
import csv
data=[
    ['姓名','年龄','城市'],
    ['张三','18','北京'],
    ['李四','19','上海'],
    ['王五','20','深圳']
]
with open('data.csv','w',encoding='utf-8',newline='') as f:
    writer=csv.writer(f)
    writer.writerows(data)
'''
# import csv
# with open('data.csv','r',encoding='utf-8',newline='') as f:
#     reader=csv.reader(f)
#     header=next(reader)
#     print('表头',header)
#     for row in reader:
#         print(row)
# import csv
# with open('data.csv','r',encoding='utf-8',newline='') as f:
#     reader=csv.reader(f)
#     header=next(reader)
#     print('表头',header)
#     for row in reader:
#         print(row)
# import csv
# data =[
#     {'姓名':'张三','年龄':'18','城市':'北京'},
#     {'姓名':'李四','年龄':'19','城市':'上海'},
# ]
# with open('data.csv','w',encoding='utf-8',newline='') as f:
#     fieldnames=['姓名','年龄','城市']
#     writer=csv.DictWriter(f,fieldnames=fieldnames)
#     writer.writeheader()
#     writer.writerows(data)
# import csv
# data=[
#     {'姓名':'王五','年龄':'20','城市':'深圳'},
#     {'姓名':'赵六','年龄':'21','城市':'上海'}
# ]
# with open('data.csv','w',encoding='utf-8',newline='') as f:
#     fieldnames=['姓名','年龄','城市']
#     writer=csv.DictWriter(f,fieldnames=fieldnames)
#     writer.writeheader()
#     writer.writerows(data)
# import csv
# with open('data.csv','r',encoding='utf-8',newline='') as f:
#     reader=csv.DictReader(f)
#     for row in reader:
#         print(dict(row))
# import csv
# with open('data.csv','r',encoding='utf-8',newline='') as f:
#     reader=csv.DictReader(f)
#     for row in reader:
#         print(dict(row))
'''
try:
    #可能出错的代码
    num=int(input('请输入一个整数：'))
    print(10/num)
except:
    #出错时执行的代码
    print('出错了！请检查输入是否正确')
'''
'''
try:
    num=int(input('请输入一个整数：'))
    print(10/num)
except:
    print('出错了！请检查输入的数字是否正确'0
'''
'''
try:
    num=int(input('请输入一个整数：'))
    print(10/num)
except ValueError:
    print('输入的不是有效的整数：')
except ZeroDivisionError:
    print('除数不能为0')
'''
'''
try:
    num=int(input('请输入一个整数：'))
    print(10/num)
except ValueError:
    print('输入的不是有效的整数')
except ZeroDivisionError:
    print('除数不能为0')
'''
'''
try:
    with open('test.txt','r',encoding='utf-8')as f:
        content=f.read()
        print('文件内容：',content)
except FileNotFoundError:
    print('错误：文件不存在，请检查路径是否正确')
'''
'''
try:
    with open('test.txt','r',encoding='utf-8') as f:
        content=f.read()
        print('文件内容：',content)
except FileNotFoundError:
    print('错误：文件不存在，请检查路径是否正确')
'''
'''
try:
    num=int(input('请输入一个整数：'))
    result=10/num
except (ValueError,ZeroDivisionError)as e:
    print(f'发生错误：{e}')
else:
    print(f'计算结果：{result}')
finally:
    print('程序结束，无论是否出错都会执行这句话')
'''
'''
try:
    num=int(input('请输入一个整数：'))
    result=10/num
except (ZeroDivisionError,ValueError) as e:
    print(f'发生错误：{e}')
else:
    print(f'结果是{result}')
finally:
    print('程序结束')
'''
'''
def age_check(age):
    if age<0 or age>120:
        raise ValueError('年龄必须在0-120岁之间')
    print(f'年龄：{age}合法')

try:
    age=int(input('请输入你的年龄：'))
    age_check(age)
except ValueError as e:
    print(f'输入不合法：{e}')
'''
'''
def age_check(age):
    if age<0 or age>120:
        raise ValueError('年龄应在0-120岁之间')
    print(f'年龄{age}合法')

try:
    age=int(input('请输入您的年龄：'))
    age_check(age)
except ValueError as e:
    print(f'错误：{e}')
finally:
    print('程序结束')
'''
# import math
# print(math.pi)
# print(math.sqrt(16))
# import math
# print(math.pi)
# print(math.sqrt(25))
# from math import pi,sqrt
# print(pi)
# print(sqrt(81))
# from math import pi,sqrt
# print(pi)
# print(sqrt(49))
# import math as m
# print(m.pi)
# print(m.sqrt(4))
# import math as m
# print(m.pi)
# print(m.sqrt(0))
# from utils import add,sub
# print(add(2,5))
# print(sub(6,3))
# import utils as u
# print(u.add(2,5))
# print(u.sub(6,3))

# import random
# target=random.randint(0,100)
# print('猜数字游戏（1-100）')
# while True:
#     try:
#         guess=int(input('请输入你的猜测数字：'))
#         if guess==target:
#             print('猜对了！')
#             break
#         elif guess<target:
#             print('猜小了')
#         else:
#             print('猜大了')
#     except ValueError:
#         print('请输入有效的整数！')

# import random
# target=random.randint(0,10)
# while True:
#     try:
#         guess=int(input('请输入你的猜测：'))
#         if guess==target:
#             print('猜对了！')
#             break
#         elif guess<target:
#             print('猜小了')
#         else:
#             print('猜大了')
#     except ValueError:
#         print('请输入有效的整数！')

# import time as t
# start=t.time()
# print('程序开始运行')
# t.sleep(2)
# end=t.time()
# print(f'程序开始时间：{start}')
# print(f'程序结束时间：{end}')
# print(f'程序耗时：{end - start:.2f}秒')

# import time as t
# start=t.time()
# print('程序开始执行')
# t.sleep(2)
# end=t.time()
# print(f'程序运行耗时{end-start:.2f}秒')
