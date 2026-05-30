# def write_note():
#     try:
#         with open('note.txt','a',encoding='utf-8')as f:
#             content=input('请输入要记录的内容：')
#             f.write(content+'\n')
#             print('记录成功！')
#     except Exception as e:
#         print(f'写入失败：{e}')
#
# def read_note():
#     try:
#         with open('note.txt','r',encoding='utf-8')as f:
#             content=f.read()
#             print('记事本内容'+'\n')
#             print(content)
#     except FileNotFoundError:
#         print('记事本不存在，请先填加内容')
# while True:
#     print('\n简易记事本')
#     print('1.添加笔记')
#     print('2.查看笔记')
#     print('3.退出')
#     try:
#         choice=int(input('请输入你的选择：'))
#         if choice==1:
#             write_note()
#         elif choice==2:
#             read_note()
#         elif choice==3:
#             print('程序结束')
#             break
#         else:
#             print('请输入1-3之间的数字')
#     except ValueError:
#         print('请输入有效的数字！')
def write_note():
    try:
        with open('note.txt','a',encoding='utf-8')as f:
            content=input('请输入要记录的信息')
            f.write(content)
            print('写入成功')
    except Exception as e:
        print(f'写入失败：{e}')
def read_note():
    try:
        with open('note.txt','r',encoding='utf-8')as f:
            content=f.read()
            print('内容如下'+"\n"+content)
    except FileNotFoundError:
        print('记事本不存在，请先添加内容')
while True:
    try:
        print('\n+简易记事本')
        print('1.添加笔记')
        print('2.查看笔记')
        print('3.退出')
        choice=int(input('请输入你的选择：'))
        if choice==1:
            write_note()
        elif choice==2:
            read_note()
        elif choice==3:
            print('程序结束')
            break
        else:
            print('请输入1-3之间的数字')
    except ValueError:
        print('请输入正确的数字！')