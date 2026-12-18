# -*- coding: utf-8 -*-
"""
================================================================================
第 4 章 运算符与表达式
4.4 赋值与复合赋值
================================================================================
本节包含：
    4.4.1 基础赋值
    4.4.2 复合赋值
    4.4.3 多变量赋值与交换

语法边界说明：
    只使用第 3、4 章已讲语法，不出现分支、循环、函数、列表字典等后续内容。
    （4.4.3 的「a, b = b, a」本质是元组解包，第 9 章讲元组，
      这里先把它当成固定写法使用。）
================================================================================
"""

print("=" * 72)
print("4.4.1 基础赋值")
print("=" * 72)

# ------------------------------------------------------------------------------
# 【知识点 1】= 是赋值，不是比较
# ------------------------------------------------------------------------------
#      =   赋值：把右边的值绑定给左边的名字
#      ==  比较：判断两边的值是否相等（4.2 节）
#
# 两者只差一个字符，但是完全不同的操作，写错必错。
price = 199              # 赋值
print("price =", price)
print("price == 199 ?", price == 199)     # 比较，得到 True

# C++ 对比：
#     int price = 199;            // 初始化
#     price = 200;                // 赋值
#     bool b = (price == 199);    // 比较
#     // C++ 里 if (price = 199) 能编译通过（赋值表达式有值），是经典 bug；
#     // Python 的 = 不是表达式，写在表达式位置会直接 SyntaxError，更安全。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 2】赋值语句的执行顺序
# ------------------------------------------------------------------------------
# 执行 name = 表达式 时：
#     (1) 先完整算出右边表达式的值；
#     (2) 再把左边名字绑定到这个值（覆盖原来的绑定）。
value = 10
print("初始 value =", value)

value = value + 5          # 先算右边 10 + 5 = 15，再绑定回 value
print("执行 value = value + 5 后：", value)

# 所以「x = x + 1」在 Python 里是合法的：右边用的是旧的 x。
count = 1
count = count + 1
print("count =", count)     # 2

# C++ 对比：
#     int value = 10;
#     value = value + 5;      // 完全相同
#     // C++ 里 x = x + 1 也是先算右边再写入，语义一致。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 3】链式赋值
# ------------------------------------------------------------------------------
# 一次给多个名字赋同一个值：
width = height = 5
print("width =", width, " height =", height)

# 注意：这是三个名字指向「同一个对象」。
# 对不可变对象（int/str/float）没有影响，
# 但对可变对象（列表/字典，第 9、10 章）会造成「改一个全变」的问题。
number_a = number_b = 100
number_a = number_a + 1         # 只是让 number_a 指向新对象 101
print("number_a =", number_a, " number_b =", number_b)    # 101 100

# C++ 对比：
#     int width, height;
#     width = height = 5;         // 赋值表达式从右往左，两个变量都是 5
#     // 形式相同，但 C++ 是「值拷贝」，两个变量各有一份独立的 5。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 4】赋值不是「复制对象」，而是「绑定名字」
# ------------------------------------------------------------------------------
# 这一点在第 3 章提过，这里从赋值角度再强调一次。
original = 1000
copied = original           # 两个名字指向同一个 int 对象
copied = copied + 1         # 不可变对象：copied 改指向新对象
print("original =", original, " copied =", copied)     # 1000 1001

# 结论：对不可变对象，看起来和 C++ 的「值拷贝」一样。
#      真正的引用陷阱要等第 9 章的 list 才会遇到。

# C++ 对比：
#     int original = 1000;
#     int copied = original;          // 值拷贝
#     copied = copied + 1;            // original 不变
#     int& ref = original;            // 引用：改 ref 会改 original
#     // Python 的赋值默认是引用绑定，但因为 int 不可变，
#     // 「重新赋值」看起来和值拷贝一致。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 5】变量交换的三种写法（提前预览，4.4.3 会细讲）
# ------------------------------------------------------------------------------
left = 1
right = 2
temp = left
left = right
right = temp
print("用临时变量交换：left =", left, " right =", right)

left = 1
right = 2
left, right = right, left
print("Python 式交换：left =", left, " right =", right)

# C++ 对比：
#     int left = 1, right = 2, temp = left;
#     left = right; right = temp;
#     或 std::swap(left, right);
#     // Python 一行 a, b = b, a 即可，不需要临时变量。

print("=" * 72)
print("4.4.2 复合赋值")
print("=" * 72)

# ------------------------------------------------------------------------------
# 【知识点 6】复合赋值 = 运算 + 赋值
# ------------------------------------------------------------------------------
# x += y  等价于  x = x + y
# 其余同理。好处是少写一次变量名，语义更集中。
score = 60
print("初始分数：", score)

score += 10             # 加分
print("+= 10 后：", score)          # 70

score -= 5              # 扣分
print("-= 5 后：", score)           # 65

score *= 2              # 翻倍
print("*= 2 后：", score)           # 130

score /= 4              # 除以 4
print("/= 4 后：", score)           # 32.5
print("注意类型变成了：", type(score))   # float！

score //= 2             # 整除 2
print("//= 2 后：", score)          # 16.0

score **= 2             # 平方
print("**= 2 后：", score)          # 256.0

score %= 7              # 取余
print("%= 7 后：", score)           # 4.0

# C++ 对比：
#     int score = 60;
#     score += 10;        // 70
#     score -= 5;         // 65
#     score *= 2;         // 130
#     score /= 4;         // 32  <-- C++ 的 int /= 结果是 int（截断）
#     // Python 的 /= 一定产生 float，score 会从 int 变成 float，
#     // 这会导致后续计算结果带小数，是迁移代码时的隐形坑。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 7】全部复合赋值运算符一览
# ------------------------------------------------------------------------------
number = 20
number += 5;   print("+=   后 number =", number)      # 25
number -= 5;   print("-=   后 number =", number)      # 20
number *= 3;   print("*=   后 number =", number)      # 60
number //= 4;  print("//=  后 number =", number)      # 15
number %= 4;   print("%=   后 number =", number)      # 3
number **= 3;  print("**=  后 number =", number)      # 27

# 注意：//= 和 %= 对 int 保持 int，/= 会变成 float
float_number = 10
float_number /= 2
print("/=   后 float_number =", float_number, " 类型：", type(float_number))

# C++ 对比：
#     number += 5;  number -= 5;  number *= 3;
#     number /= 4;  number %= 4;
#     // 前五个写法完全一致；C++ 没有 **=（幂运算），
#     // 需要写成 number = std::pow(number, 3);（且结果类型会变 double）

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 8】Python 没有 ++ 和 --
# ------------------------------------------------------------------------------
# C++ 程序员最不习惯的一点：Python 不支持自增自减运算符。
counter = 1
counter += 1            # 正确写法
print("自增：counter =", counter)      # 2

# counter++             # SyntaxError
# ++counter             # 不报错，但只是两个一元 + 叠加，值不变！
print("++counter 的结果：", ++counter, "（值没有变化）")     # 2
print("--counter 的结果：", --counter, "（值没有变化）")     # 2

# 原因：Python 里 ++ 会被解析成「两个连续的 +x」，即正号套正号，
#      而不是 C++ 的自增运算符。
#
# C++ 对比：
#     int counter = 1;
#     counter++;          // 后置自增，counter 变成 2
#     ++counter;          // 前置自增，counter 变成 3
#     // C++ 里前置/后置在表达式中的返回值不同，Python 完全没有这个概念。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 9】复合赋值在字符串上的表现
# ------------------------------------------------------------------------------
message = "Hello"
message += ", World"
print(message)                  # Hello, World

message *= 2
print(message)                  # Hello, WorldHello, World

# 注意：字符串不可变，+= 实际上是「创建新字符串再重新绑定」，
#      循环里大量 += 会有效率问题（第 5 章讲 join 时会说明）。
#
# C++ 对比：
#     std::string message = "Hello";
#     message += ", World";       // C++ 的 += 是原地追加，效率较高
#     // Python 的 str += 会新建对象，大文本拼接要用 join。

print("=" * 72)
print("4.4.3 多变量赋值与交换")
print("=" * 72)

# ------------------------------------------------------------------------------
# 【知识点 10】多重赋值：一次给多个变量赋值
# ------------------------------------------------------------------------------
# 右侧写多个值（用逗号分隔），左侧写对应个数的变量名。
name, age, score = "小明", 18, 92.5
print("name =", name, " age =", age, " score =", score)

# 数量必须一致，否则报 ValueError
# a, b = 1, 2, 3          # ValueError: too many values to unpack
# a, b, c = 1, 2          # ValueError: not enough values to unpack

# 其实右侧的「1, 2, 3」是一个元组（第 9 章），
# 左侧是按顺序把它「解包」到三个名字里。
#
# C++ 对比：
#     // C++17 的结构化绑定（structured binding）最接近：
#     auto [name, age, score] = std::make_tuple("小明", 18, 92.5);
#     // C++17 之前只能分开写三行赋值，或 std::tie 逐个接收。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 11】交换两个变量
# ------------------------------------------------------------------------------
first = "苹果"
second = "香蕉"
print("交换前：", first, second)

first, second = second, first
print("交换后：", first, second)

# 原理：等号右边先被求值成一个整体（香蕉, 苹果），
#      然后再按顺序解包赋值给左边，所以不需要临时变量。
#
# C++ 对比：
#     std::string first = "苹果", second = "香蕉";
#     std::string temp = first;
#     first = second;
#     second = temp;              // 需要临时变量
#     // 或 std::swap(first, second);
#     // 或 std::tie(first, second) = std::make_tuple(second, first);

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 12】链式赋值 vs 多重赋值
# ------------------------------------------------------------------------------
# 链式：右边只有一个值，多个名字拿到同一个值
length = width = 10
print("链式赋值：length =", length, " width =", width)

# 多重：右边多个值，按顺序对号入座
length, width = 20, 5
print("多重赋值：length =", length, " width =", width)

# 组合起来（左边个数要与右边值个数一致）
x1 = x2 = 0
y1, y2 = 1, 2
print("x1, x2 =", x1, x2, " y1, y2 =", y1, y2)

# C++ 对比：
#     int length, width;
#     length = width = 10;        // 链式赋值
#     // C++ 没有「多重赋值」语法，只能逐个赋值或结构化绑定。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 13】用多重赋值简化「计算后分别保存」
# ------------------------------------------------------------------------------
total_seconds = 3725
minutes, seconds = total_seconds // 60, total_seconds % 60
print(total_seconds, "秒 =", minutes, "分", seconds, "秒")

hours, rest_minutes = minutes // 60, minutes % 60
print("即", hours, "小时", rest_minutes, "分", seconds, "秒")

# C++ 对比：
#     int minutes = total / 60;
#     int seconds = total % 60;
#     // 两行分开写；Python 可以一行完成，但可读性取决于表达式长度。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 14】常见错误与坑
# ------------------------------------------------------------------------------
# 坑 1：把 == 写成 =（在表达式位置会语法错误）
#     if price = 100:       # SyntaxError

# 坑 2：以为 ++ 能自增
self_inc = 5
print("坑 2：++self_inc =", ++self_inc, "，self_inc 仍是", self_inc)

# 坑 3：/= 之后变量变成 float，后续整数运算全变味
mix = 10
mix /= 2
print("坑 3：10 /= 2 得到", mix, " 类型：", type(mix))

# 坑 4：多重赋值两边数量不一致
#     a, b = 1, 2, 3        # ValueError

# 坑 5：原地修改可变对象与重新绑定混淆（第 9 章 list 才会真正遇到）
text = "abc"
alias = text
alias += "d"                # str 不可变：alias 指向新字符串
print("坑 5：text =", text, " alias =", alias)     # abc abcd

# C++ 对比：
#     坑 2 在 C++ 里是正常语法（++x 自增），这是最容易带过来的习惯；
#     坑 3 在 C++ 里 int /= int 仍是 int，不会变类型。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 15】综合练习：账单计算（只用赋值与算术）
# ------------------------------------------------------------------------------
unit_price = 25.5
quantity = 4
member_discount = 0.9
tax_rate = 1.13

subtotal = unit_price * quantity
print(f"小计：{subtotal:.2f} 元")

subtotal *= member_discount            # 会员 9 折
print(f"会员折后：{subtotal:.2f} 元")

subtotal *= tax_rate                   # 加税
print(f"含税合计：{subtotal:.2f} 元")

paid = 200.0
change = paid - subtotal
print(f"实付 {paid:.2f} 元，找零 {change:.2f} 元")

# 一次性多重赋值让「计算 + 保存」更紧凑
price_a, price_b = 19.9, 29.9
total_price = price_a + price_b
print("两件商品总价：", total_price)

# C++ 对比：
#     double subtotal = unit_price * quantity;
#     subtotal *= member_discount;
#     subtotal *= tax_rate;
#     // 完全对应的写法，只是 C++ 需要先声明类型。

print("=" * 72)
print("本节小结")
print("=" * 72)
print("1. = 是赋值，== 是比较，Python 的 = 不能出现在表达式中；")
print("2. 赋值是「右边先算完，再绑定给左边」；")
print("3. 复合赋值 += -= *= /= //= %= **= 是「运算 + 赋值」的缩写；")
print("4. /= 会把变量变成 float，//= 和 %= 对整数保持 int；")
print("5. Python 没有 ++ / --，用 x += 1 代替；")
print("6. 多重赋值可以一次赋多个值，并优雅地交换两个变量。")
