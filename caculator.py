def add(a,b):
    try:
        print(a+b)
    except ValueError:
        raise ValueError('请输入有效数字!')
        print(f'错误：{ValueError}')

def sub(a,b):
    try:
        print(a-b)
    except ValueError:
        raise ValueError('请输入有效数字!')
        print(f'错误：{ValueError}')

def mul(a,b):
    try:
        print(a*b)
    except ValueError:
        raise ValueError('请输入有效数字！')
        print(f'错误：{ValueError}')

def div(a,b):
    try:
        print(a/b)
    except (ValueError,ZeroDivisionError)as e:
        print(f'错误：{e}')
        print(a/b)

while True:
    try:
        a,b=map(int,input('输入要计算的数字并以空格间隔').split(' '))
        print('请选择你需要的计算类型\n')
        print('1.加')
        print('2.减')
        print('3.乘')
        print('4.除')
        choice=int(input())
        if choice==1:
            add(a,b)
        elif choice==2:
            sub(a,b)
        elif choice==3:
            mul(a,b)
        elif choice==4:
            div(a,b)
        else:
            print('请输入1-4之间的数字')
    except ValueError:
        print('请输入恰当的整数！')