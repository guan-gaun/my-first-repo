import random as r
target = r.randint(0, 10)
while True:
    try:
        print('猜字数游戏（0到10之间）')
        guess=int(input('请输入你的猜测：'))
        if guess==target:
            print('猜对了')
            break
        elif guess<target:
            print('猜小了')
        else:
            print('猜大了')
    except ValueError:
        print('请输入有效的数字！')