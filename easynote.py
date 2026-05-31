def write_note():
    try:
        with open('note.txt','a',encoding='utf-8') as f:
            content=input('请输入要记录的内容：')
            f.write(content)
            print('写入成功')
    except FileNotFoundError:
        print('错误：文件不存在，请检查文件路径是否准确')
def read_note():
    try:
        with open('note.txt','r',encoding='utf-8') as f:
            content=f.read()
            print('读取成功')
            print(content)
    except FileNotFoundError:
        print('还没有添加笔记，快去添加吧   ：）   ')
while True:
    try:
        print('简易记事本\n')
        print('1.添加笔记')
        print('2.查看笔记')
        print('3.退出')
        choice=int(input('选择您的需求'))
        if choice==1:
            write_note()
        elif choice==2:
            read_note()
        elif choice==3:
            break
        else:
            print('请输入有效数字')
    except ValueError:
        print('请输入有效数字！')