print("hello world")

a = 10
print(id(a))

a = 20
print(id(a))

# id:identity of an object
4344637832
4344638152

a = 10
print(id(a))
4313721224

print(type(10))
# <class 'int'>
# int类实例化出来的一个对象

##
import random
target = random.randint(1,100)
while True:
    num = int(input("请输入一个数字："))
    if num<target:
        print("猜小了")
    elif num>target:
        print("猜大了")
    else:
        print("恭喜你猜对了")
