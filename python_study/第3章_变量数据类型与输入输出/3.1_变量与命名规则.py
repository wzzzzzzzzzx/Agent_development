# -*- coding: utf-8 -*-
"""
================================================================================
第 3 章 变量、数据类型与输入输出
3.1 变量与命名规则
================================================================================
本节包含：
    3.1.1 变量的概念与作用
    3.1.2 标识符命名规则
    3.1.3 语义化命名习惯

语法边界说明：
    本文件只使用第 3 章已讲过的语法（变量赋值、基本类型、print、注释），
    不出现分支、循环、函数定义、列表字典等后续章节内容。

C++ 对比说明：
    每个知识点后面紧跟 "# C++ 对比:" 注释，给出 C++ 中的等价写法与差异。
================================================================================
"""

print("=" * 72)
print("3.1.1 变量的概念与作用")
print("=" * 72)

# ------------------------------------------------------------------------------
# 【知识点 1】变量是什么
# ------------------------------------------------------------------------------
# Python 的变量不是「装数据的盒子」，而是「贴在对象上的名字标签」。
# 执行 name = value 时，实际发生两步：
#     (1) 先算出等号右边的值，在内存中创建一个对象；
#     (2) 再让左边的名字指向这个对象（建立「名字 -> 对象」的绑定关系）。
#
# C++ 对比：
#     int age = 18;
#     // C++ 的 age 是「一块确定大小的内存」，类型在编译期固定，
#     // 赋值是把 18 拷进这块内存。
#     // Python 没有「声明」这个动作，赋值语句本身就是创建 + 绑定。

student_count = 42          # 创建一个 int 对象 42，并让名字 student_count 指向它
course_price = 199.0        # 创建一个 float 对象
course_name = "Python 入门"  # 创建一个 str 对象
is_open = True              # 创建一个 bool 对象

# 变量的作用：给数据起一个有意义的名字，之后可以反复使用、参与运算
print("课程：", course_name)
print("价格：", course_price)
print("报名人数：", student_count)
print("是否开放报名：", is_open)

# 变量可以直接参与运算
total_income = student_count * course_price
print("预计总收入：", total_income)

# C++ 对比：
#     std::cout << course_name << std::endl;
#     double total_income = student_count * course_price;

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 2】变量不需要声明，第一次赋值就创建
# ------------------------------------------------------------------------------
# Python 里没有 int a; 这种「先声明后使用」的写法。
# 名字第一次出现在等号左边时就被创建；之前从未赋值就使用，会抛 NameError。

score = 90                  # 此时 score 才被创建
print("score =", score)

# 下面这行如果取消注释，会报 NameError: name 'unknown_value' is not defined
# print(unknown_value)
#
# C++ 对比：
#     int score = 90;             // 必须先声明类型
#     std::cout << unknown_value; // 编译错误（未声明），而不是运行期错误
#     int x;                      // 只声明不初始化，x 是「未定义的值」（垃圾值）
#     // Python 不会出现「未初始化垃圾值」，但会出现「名字不存在」错误。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 3】变量可以重新绑定到不同类型的对象（动态类型）
# ------------------------------------------------------------------------------
value = 10
print("第一次：value =", value, type(value))

value = "现在变成了字符串"
print("第二次：value =", value, type(value))

value = 3.14
print("第三次：value =", value, type(value))

# 同一个名字先后指向不同类型的对象，完全合法。
# 注意：这不是「变量类型变了」，而是「名字改指向了另一个类型的对象」。
#
# C++ 对比：
#     int value = 10;
#     value = "hello";        // 编译错误：const char* 不能赋给 int
#     // C++ 变量类型在编译期固定，想换类型必须换一个变量或用 union/variant。
#     // std::variant<int, std::string> v = 10; v = "hello";  // C++17 才勉强类似

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 4】赋值是「引用绑定」，不是「复制对象」
# ------------------------------------------------------------------------------
a = 10
b = a               # 让 b 也指向 10 这个对象（不是复制一个 10 给 b）
b = b + 1           # int 不可变：b + 1 产生新对象 11，再让 b 指向它
print("a =", a, " b =", b)      # a 仍然是 10

# 也就是说：对不可变对象做运算/赋值，永远不会影响另一个名字。
# 真正的「共享同一对象」问题会在列表、字典等可变对象上出现（第 9、10 章）。
#
# C++ 对比：
#     int a = 10;
#     int b = a;      // 值拷贝：b 是独立的 10
#     b = b + 1;      // a 不变，表现和 Python 这一段相同
#     int& r = a;     // C++ 的引用类似「另一个名字」
#     // Python 的赋值默认就是「引用语义」，类似 C++ 的指针/引用，
#     // 只是对不可变对象做运算时会重新绑定，看起来像值语义。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 5】同时给多个变量赋值（第 4 章会从运算符角度再讲）
# ------------------------------------------------------------------------------
width = height = 5              # 链式赋值：两个名字指向同一个对象
print("width =", width, " height =", height)

left, right = 1, 2              # 多重赋值：右侧先打包，再按顺序解包
print("left =", left, " right =", right)

left, right = right, left       # 交换（右侧先求值，所以不需要临时变量）
print("交换后 left =", left, " right =", right)

# C++ 对比：
#     int width, height;
#     width = height = 5;               // 形式相同，但 C++ 是值拷贝
#     int left = 1, right = 2;
#     int temp = left; left = right; right = temp;   // 必须用临时变量
#     // 或 std::swap(left, right);
#     // 或 C++11：std::tie(left, right) = std::make_pair(right, left);

print("=" * 72)
print("3.1.2 标识符命名规则")
print("=" * 72)

# ------------------------------------------------------------------------------
# 【知识点 6】标识符的四条硬性规则
# ------------------------------------------------------------------------------
# 1) 只能由「字母、数字、下划线」组成（Unicode 字母也算，包括中文）；
# 2) 不能用数字开头；
# 3) 区分大小写；
# 4) 不能与 Python 关键字（保留字）重名。
#
# 合法的标识符示例：
age = 18
_age = 18                   # 单下划线开头：约定表示「内部使用」
student_name = "小明"        # 下划线分隔多个单词
price2 = 9.9                # 数字可以出现在中间或结尾
PI = 3.14159                # 全大写：约定表示常量
MAX_SIZE = 100
_2x = 2                     # 下划线开头 + 数字，合法

print(age, _age, student_name, price2, PI, MAX_SIZE, _2x)

# 不合法的标识符（取消注释会报 SyntaxError）：
# 2price = 10          # 不能以数字开头
# total-price = 10     # 减号不是合法字符（会被当成减号运算符）
# my name = "Tom"      # 不能包含空格
# class = 1            # class 是关键字
# price$ = 9.9         # $ 不是合法字符（C++ 里某些编译器允许，Python 不允许）
# True = 0             # True 是关键字（也不该给常量赋值）

# C++ 对比：
#     int age = 18;
#     int _age = 18;              // 相同，下划线合法
#     int 2price = 10;            // 同样非法（不能数字开头）
#     int total-price = 10;       // 同样非法
#     int class = 1;              // 同样非法（class 是 C++ 关键字）
#     // C++ 关键字有 int/class/return/const/new/delete/this 等；
#     // Python 关键字完全不同（见下一段）。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 7】关键字（保留字）不能用
# ------------------------------------------------------------------------------
# Python 3 的关键字共 35 个，完整列表如下（只作展示，不需要背）：
python_keywords = (
    "False None True and as assert async await break class continue def del "
    "elif else except finally for from global if import in is lambda nonlocal "
    "not or pass raise return try while with yield"
)
print("Python 关键字：")
print(python_keywords)

# 注意几个「容易拿来当变量名」的关键字：
#     class / for / in / is / not / and / or / None / True / False / pass
# 这些都不能作为变量名。
#
# C++ 对比：
#     C++ 关键字：int bool char class return const if else for while switch
#                 new delete this public private virtual template ...
#     // 两者关键字集合差异很大，写代码时注意：
#     // C++ 的 int/char/const 在 Python 里不是关键字（是内置类型/函数名）；
#     // C++ 的 true/false 在 Python 里必须写成 True/False（大写开头）；
#     // C++ 的 nullptr 在 Python 里是 None。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 8】区分大小写：不同的名字就是不同的变量
# ------------------------------------------------------------------------------
name = "小写 name"
Name = "大写 Name"
NAME = "全大写 NAME"
print(name, "|", Name, "|", NAME)

# 三个名字互不影响，可以同时存在。
# 所以 self.Name 和 self.name 在 Python 里可能指向完全不同的东西，容易踩坑。
#
# C++ 对比：
#     std::string name = "小写";
#     std::string Name = "大写";
#     // C++ 同样区分大小写，规则一致。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 9】下划线的特殊含义（命名约定，不是语法强制）
# ------------------------------------------------------------------------------
# _name      : 单下划线开头 —— 约定「内部使用，外部不要直接访问」
# __name__   : 双下划线开头和结尾 —— Python 的「特殊方法/特殊属性」，
#              如 __init__、__str__、__doc__，自己不要随便造这种名字
# name_      : 单下划线结尾 —— 用来避开与关键字冲突，如 class_、type_
# _          : 单独一个下划线 —— 常表示「不关心的临时值」
#
# C++ 对比：
#     C++ 用 private/protected 做「编译期访问控制」，非法访问会直接编译失败；
#     Python 没有真正的访问控制，单下划线只是「君子协定」；
#     C++ 成员变量常用 m_ 前缀或 name_ 后缀，Python 习惯用 _ 前缀。

print("=" * 72)
print("3.1.3 语义化命名习惯")
print("=" * 72)

# ------------------------------------------------------------------------------
# 【知识点 10】PEP 8 官方命名风格
# ------------------------------------------------------------------------------
# 变量、函数：snake_case（小写 + 下划线）    student_name, total_price
# 常量       ：UPPER_CASE（全大写 + 下划线）  MAX_RETRY, DEFAULT_TIMEOUT
# 类名       ：PascalCase（大驼峰）           StudentInfo（第 16 章）
#
# C++ 对比：
#     C++ 常见 camelCase：studentName、totalPrice；
#     C++ 类名同样常写 PascalCase：StudentInfo；
#     C++ 常量常用 kMaxRetry（Google 风格）或全大写 MAX_RETRY；
#     语言社区习惯不同，团队内部统一最重要。

student_name = "张三"
student_age = 20
total_price = 199.0
average_score = 87.5

MAX_RETRY = 3
DEFAULT_TIMEOUT = 30

print(student_name, student_age, total_price, average_score)
print("重试次数上限：", MAX_RETRY, " 默认超时：", DEFAULT_TIMEOUT)

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 11】好名字 vs 坏名字
# ------------------------------------------------------------------------------
# 坏名字的问题：看不出含义、需要看上下文猜、容易混淆。
#     a = 20            # 是什么？年龄？数量？
#     data1 = "张三"    # data 系列命名，说明你没想清楚它是什么
#     pwd = "123456"    # 缩写过度，可读性差
#     iCount = 10       # 类型前缀（匈牙利命名），Python 不推荐
#     cx = 199.0        # 拼音缩写，团队其他成员看不懂
#
# 好名字：名词为主、能自解释、必要时带单位。
#     student_age = 20
#     password = "123456"
#     count = 10
#     price_cny = 199.0          # 带单位/币种
#     timeout_seconds = 30       # 带单位
#     is_active = True           # 布尔值加 is_ / has_ / can_ 前缀
#     has_permission = False
#     can_retry = True
#
# C++ 对比：
#     int iCount = 10;               // 匈牙利命名在 C++ 老代码里常见
#     double price_cny = 199.0;      // C++ 也可以用 snake_case
#     bool isActive = true;          // C++ 习惯 camelCase + is 前缀
#     // 命名逻辑是跨语言通用的：见名知意 > 简短 > 个人喜好。

student_age = 20
password = "123456"
price_cny = 199.0
timeout_seconds = 30
is_active = True
has_permission = False

print("年龄：", student_age)
print("价格（人民币）：", price_cny)
print("超时（秒）：", timeout_seconds)
print("是否激活：", is_active, "是否有权限：", has_permission)

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 12】名字长度与作用域匹配
# ------------------------------------------------------------------------------
# 只在一个表达式里用的临时变量可以用短名字，但不要在初学者代码里滥用。
# 本节为了演示「短名字」是合法的，故意用了 a / b，实际项目里应写完整单词。

radius = 5.0
area = 3.14159 * radius * radius
print("半径：", radius, " 面积：", area)

# 容易混淆的字符要避免：l（小写 L）、I（大写 i）、O（大写 o）、0（零）
# 例如：l = 1; O = 0  —— 看起来几乎分不清，绝对不要这样写。
#
# C++ 对比：
#     // C++ 同样建议避免 l、I、O 这类易混字符
#     // 另外 C++ 常给成员变量加 m_ 或 _ 后缀来区分局部变量，
#     // Python 类里用 self.xxx 访问，天然区分，不需要前缀。

print("=" * 72)
print("本节小结")
print("=" * 72)
print("1. 变量是名字到对象的绑定，赋值即创建，无需声明；")
print("2. 动态类型：同一个名字可以先后指向不同类型的对象；")
print("3. 赋值不复制对象，对不可变对象运算会重新绑定；")
print("4. 标识符只能由字母/数字/下划线组成，不能数字开头、区分大小写、避开关键字；")
print("5. 命名用 snake_case，常量用 UPPER_CASE，布尔值加 is_/has_ 前缀。")
