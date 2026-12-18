# -*- coding: utf-8 -*-
"""
================================================================================
第 3 章 变量、数据类型与输入输出
3.2 基本数据类型
================================================================================
本节包含：
    3.2.1 整型 int
    3.2.2 浮点型 float
    3.2.3 布尔型 bool
    3.2.4 字符串 str
    3.2.5 空值 None

语法边界说明：
    只使用第 3 章已讲语法，不出现分支、循环、函数、列表字典等后续内容。
================================================================================
"""

print("=" * 72)
print("3.2.1 整型 int")
print("=" * 72)

# ------------------------------------------------------------------------------
# 【知识点 1】整数的几种字面量写法
# ------------------------------------------------------------------------------
decimal_number = 42          # 十进制（最常用）
binary_number = 0b1010       # 二进制：0b 开头，值是 10
octal_number = 0o17          # 八进制：0o 开头，值是 15
hex_number = 0x1F            # 十六进制：0x 开头，值是 31
negative_number = -100       # 负号是运算符，不是数字的一部分
zero = 0

print("十进制 42  ->", decimal_number)
print("二进制 0b1010 ->", binary_number)
print("八进制 0o17   ->", octal_number)
print("十六进制 0x1F ->", hex_number)
print("负数：", negative_number, " 零：", zero)

# 注意：Python 没有「前导 0 表示八进制」的写法，07 是非法的（会报 SyntaxError）。
#
# C++ 对比：
#     int a = 42;        // 十进制
#     int b = 0b1010;    // C++14 起支持二进制字面量
#     int c = 017;       // C++ 用前导 0 表示八进制，值同样是 15
#     int d = 0x1F;      // 十六进制，写法一致
#     // 差异：Python 的八进制必须写 0o，C++ 写前导 0。
#     // 这在两门语言之间切换时极易写错，Python 里写 017 直接语法错误。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 2】下划线分隔：提升可读性
# ------------------------------------------------------------------------------
population = 1_400_000_000
price = 199_900             # 注意：下划线只是数字分组，值仍是 199900
print("人口：", population)
print("价格分值：", price)

# 下划线可以出现在数字中间任意位置，甚至连续多个，但不影响数值。
# C++ 对比：
#     long long population = 1'400'000'000;   // C++14 用单引号分隔
#     // Python 用下划线，C++ 用单引号，都是纯可读性语法糖。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 3】int 是任意精度整数，不会溢出
# ------------------------------------------------------------------------------
# 下面直接写一个 30 位的整数：Python 能原样保存，不会溢出。
# （幂运算 ** 属于第 4 章的运算符，这里先不用，避免超出本章语法范围。）
big_number = 123456789012345678901234567890
print("30 位整数：", big_number)
print("它的类型仍然是：", type(big_number))

huge_number = 1267650600228229401496703205376      # 也就是 2 的 100 次方
print("2 的 100 次方：", huge_number)
print("这个数的位数：", len(str(huge_number)))

# Python 的 int 只受内存限制，没有 32 位/64 位的上限。
# C++ 对比：
#     int a = 2147483647;
#     a = a + 1;                 // 有符号整型溢出，属于未定义行为（常见现象是变成负数）
#     long long b = 9223372036854775807LL;
#     b = b + 1;                 // 同样溢出
#     // C++ 想做大数运算必须用 boost::multiprecision::cpp_int 之类的库；
#     // Python 内置支持，代价是大数运算速度慢一些。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 4】int 没有 char 类型
# ------------------------------------------------------------------------------
# C++ 里 'A' 是 char，本质是小整数，可以和 int 互相转换。
# Python 没有 char 类型，'A' 就是长度 1 的字符串。
char_like = "A"
print(char_like, type(char_like), "长度：", len(char_like))

# 字符与整数互转用 ord() / chr()（第 5 章 5.5 会再讲编码时细说）
print("'A' 的码点是：", ord(char_like))
print("码点 65 对应的字符：", chr(65))

# C++ 对比：
#     char c = 'A';
#     int code = c;              // 隐式转换，得到 65
#     char d = static_cast<char>(65);
#     // Python 的 'A' 是 str，不能隐式当数字用，"A" + 1 会 TypeError。

print("=" * 72)
print("3.2.2 浮点型 float")
print("=" * 72)

# ------------------------------------------------------------------------------
# 【知识点 5】浮点数的写法
# ------------------------------------------------------------------------------
pi = 3.14159
half = 0.5
negative_float = -2.75
with_zero = 10.0                 # 带小数点就是 float，不是 int
scientific_1 = 1.5e3             # 1.5 × 10³ = 1500.0
scientific_2 = 2e-3              # 2 × 10⁻³ = 0.002
scientific_3 = 6.02E23           # 大写 E 也可以

print("pi =", pi, " half =", half)
print("负浮点：", negative_float, " 10.0：", with_zero)
print("科学计数法：", scientific_1, scientific_2, scientific_3)

# 注意：1e3 是 float（1000.0），不是 int。
print("1e3 的类型：", type(1e3), " 值为：", 1e3)
print("10 的类型：", type(10), " 10.0 的类型：", type(10.0))

# C++ 对比：
#     double pi = 3.14159;
#     double s1 = 1.5e3;         // 写法一致
#     // C++ 有 float（32 位）、double（64 位）、long double；
#     // Python 只有一种 float，等价于 C++ 的 double（IEEE-754 双精度）。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 6】浮点数精度问题（和 C++ 完全一样）
# ------------------------------------------------------------------------------
print("0.1 + 0.2 =", 0.1 + 0.2)
print("0.1 + 0.2 == 0.3 ?", 0.1 + 0.2 == 0.3)
print("1.0 - 0.9 =", 1.0 - 0.9)

# 原因：0.1、0.2、0.3 在二进制下都是无限循环小数，只能用近似值存储，
#      相加后的误差导致结果不是精确的 0.3。
# 正确做法：用极小的误差范围做比较（第 4 章比较运算符会再讲），或用 decimal 模块。
difference = (0.1 + 0.2) - 0.3
print("误差值：", difference)

# C++ 对比：
#     double a = 0.1 + 0.2;
#     std::cout << (a == 0.3);                       // 同样是 false
#     bool ok = std::abs(a - 0.3) < 1e-9;            // C++ 里也是这个套路
#     // 这不是语言缺陷，而是 IEEE-754 浮点表示的固有问题。

print("-" * 72)

# 【知识点 7】特殊值：无穷大与 NaN
# ------------------------------------------------------------------------------
positive_inf = float("inf")
negative_inf = float("-inf")
not_a_number = float("nan")

print("正无穷：", positive_inf)
print("负无穷：", negative_inf)
print("NaN：", not_a_number)
print("NaN 等于自己吗？", not_a_number == not_a_number)   # False

# NaN 的任何比较都返回 False，判断是否为 NaN 要用 x != x 的方式。
print("用 x != x 判断 NaN：", not_a_number != not_a_number)    # True

# C++ 对比：
#     double inf = std::numeric_limits<double>::infinity();
#     double nan = std::numeric_limits<double>::quiet_NaN();
#     bool b = (nan == nan);       // 同样是 false
#     bool is_nan = std::isnan(nan);
#     // Python 里没有 std::isnan 的等价内置函数，常用 math.isnan（第 13 章讲模块）。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 8】整数与浮点数的混合运算
# ------------------------------------------------------------------------------
print("1 + 2.0 =", 1 + 2.0, " 类型：", type(1 + 2.0))     # 3.0 float
print("3 * 1.5 =", 3 * 1.5)                                # 4.5
print("7 / 2 =", 7 / 2)                                    # 3.5  真除法（第 4 章详讲）
print("7 // 2 =", 7 // 2)                                  # 3    整除
print("int(3.99) =", int(3.99))                            # 3    向零截断（3.3 讲转换）

# C++ 对比：
#     int i = 1; double d = 2.0;
#     auto r = i + d;             // double 3.0（整型提升）
#     int q = 7 / 2;              // 3，整型相除直接截断
#     // Python 的 / 永远返回 float，想整除必须写 //，这是最大的差异之一。

print("=" * 72)
print("3.2.3 布尔型 bool")
print("=" * 72)

# ------------------------------------------------------------------------------
# 【知识点 9】布尔值只有两个：True / False
# ------------------------------------------------------------------------------
is_student = True
has_discount = False

print("is_student =", is_student)
print("has_discount =", has_discount)
print("类型：", type(is_student))

# 必须大写开头！true、false、TRUE 都不是 Python 的布尔字面量（会当变量名报错）。
# C++ 对比：
#     bool is_student = true;
#     bool has_discount = false;
#     // C++ 是全小写 true/false，Python 是首字母大写 True/False，极易写错。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 10】bool 是 int 的子类：True == 1，False == 0
# ------------------------------------------------------------------------------
print("True + True =", True + True)          # 2
print("True * 10 =", True * 10)              # 10
print("False + 5 =", False + 5)              # 5
print("True == 1 ?", True == 1)              # True
print("False == 0 ?", False == 0)            # True
print("True 是 int 的实例吗？", isinstance(True, int))   # True

# 这意味着布尔值可以直接参与算术运算，但通常不建议这样写（可读性差）。
# C++ 对比：
#     bool t = true;
#     int sum = t + t;            // 2（bool 会整型提升为 int）
#     bool eq = (t == 1);         // true，C++ 里同样成立
#     // 但 C++ 的 bool 不是 int 的子类，std::is_same_v<bool, int> 为 false；
#     // Python 里 isinstance(True, int) 是 True，这是语言设计上的继承关系。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 11】布尔值从哪里来
# ------------------------------------------------------------------------------
# 1) 直接写字面量 True / False
# 2) 比较运算的结果
# 3) 逻辑运算的结果（第 4 章）
# 4) bool() 强制转换（3.3 讲）
is_adult = 18 >= 18
is_pass = 59 > 60
print("18 >= 18 :", is_adult)
print("59 > 60  :", is_pass)

# C++ 对比：
#     bool is_adult = (18 >= 18);
#     // 行为一致，但 C++ 里很多人习惯用 int 0/1 代替 bool，Python 不推荐。

print("=" * 72)
print("3.2.4 字符串 str")
print("=" * 72)

# ------------------------------------------------------------------------------
# 【知识点 12】字符串的三种引号写法
# ------------------------------------------------------------------------------
single_quote = 'hello'
double_quote = "hello"
triple_quote = """可以跨多行
的字符串"""
print(single_quote)
print(double_quote)
print(triple_quote)

# 单引号和双引号完全等价，选哪个看内容里有没有引号：
quote_demo_1 = '他说："你好"'
quote_demo_2 = "他说：'你好'"
print(quote_demo_1)
print(quote_demo_2)

# 字符串不可变：不能像 C++ 那样通过下标修改某个字符（第 5 章详讲）
text = "abc"
# text[0] = "A"        # TypeError: 'str' object does not support item assignment

# C++ 对比：
#     std::string s = "hello";
#     s[0] = 'H';         // C++ 的 std::string 可变，这里能成功
#     // Python 的 str 不可变，任何「修改」都会生成新字符串。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 13】字符串长度与字符数
# ------------------------------------------------------------------------------
print("len('hello') =", len("hello"))        # 5
print("len('你好') =", len("你好"))           # 2（按字符数，不是字节数）
print("空字符串长度：", len(""))               # 0

# Python 3 的 str 是 Unicode 字符序列；字节序列是另一种类型 bytes。
# 编码/解码的细节在第 5 章 5.5 节讲，这里先看一眼两者的区别：
print("UTF-8 编码后的字节数：", len("你好".encode("utf-8")))    # 6
print("bytes 类型示例：", "abc".encode("utf-8"), type("abc".encode("utf-8")))

# C++ 对比：
#     std::string s = "你好";      // UTF-8 字节序列
#     s.size();                    // 6（字节数）
#     std::cout << s.size();       // C++ 的 size() 是字节数，Python 的 len() 是字符数
#     // Python 的 bytes 才对应 C++ 的 std::string。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 14】字符串拼接与重复（运算符细节在第 4、5 章）
# ------------------------------------------------------------------------------
first_name = "张"
last_name = "三"
full_name = first_name + last_name
print("拼接：", full_name)

line = "-" * 30
print(line)
print("重复：", "ab" * 3)

# C++ 对比：
#     std::string full = first_name + last_name;
#     std::string line(30, '-');          // 对应 Python 的 "-" * 30
#     // C++ 没有字符串乘法的运算符，只能用构造函数或手写循环。

print("=" * 72)
print("3.2.5 空值 None")
print("=" * 72)

# ------------------------------------------------------------------------------
# 【知识点 15】None 表示「没有值」
# ------------------------------------------------------------------------------
result = None
address = None

print("result =", result)
print("类型：", type(result))          # <class 'NoneType'>
print("是 None 吗？", result is None)   # True

# 判断空值要用 is None / is not None，不要用 == None。
print("用 == 判断：", result == None)      # True（但风格不好）
print("用 is not 判断：", result is not None)   # False

# None 是 NoneType 类型的唯一实例，全程序共享同一个对象。
another_none = None
print("两个 None 是同一对象吗？", result is another_none)   # True

# C++ 对比：
#     int* p = nullptr;                        // 空指针
#     std::optional<std::string> o;            // 没有值的 optional
#     if (!o.has_value()) { ... }
#     // Python 的 None 更像「所有类型都能用的空值」，
#     // 不需要指针、不需要 optional，任何变量都可以赋 None。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 16】None 与 0、""、False 不是一回事
# ------------------------------------------------------------------------------
print("None == 0 ?    ", None == 0)          # False
print("None == '' ?   ", None == "")         # False
print("None == False ?", None == False)      # False

# 它们在「真假判断」里都算假值（第 6 章），但作为数据本身互不相等。
# 典型场景：统计成绩时 0 分是「考了 0 分」，None 是「还没考」，
#          两者含义完全不同，不能混用。
score_absent = None
score_zero = 0
print("缺考成绩：", score_absent, " 考 0 分：", score_zero)

# C++ 对比：
#     int score_zero = 0;                       // 0 分
#     std::optional<int> score_absent;          // 没考（没有值）
#     // C++ 需要 optional/指针才能表达「没有值」，
#     // Python 所有类型都可以直接赋 None。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 17】None 常见用途
# ------------------------------------------------------------------------------
# 1) 占位：先声明一个变量，值稍后再确定
current_user = None
print("当前用户：", current_user)

# 2) 表示「函数没有返回值」——所有没有 return 的函数都返回 None（第 12 章）
# 3) 表示「可选参数没有传」（第 13 章）
# 4) 表示「查找失败 / 数据缺失」
missing_value = None
print("缺失值：", missing_value)

# C++ 对比：
#     void* nothing = nullptr;
#     std::optional<double> maybe_value;     // 未赋值即「没有值」
#     // C++ 需要显式用 optional 或指针表达缺失，Python 直接 None。

print("=" * 72)
print("本节小结")
print("=" * 72)
print("1. int 支持 0b/0o/0x 字面量、下划线分隔，是任意精度整数，没有 char 类型；")
print("2. float 等价 C++ 的 double，存在二进制精度误差，另有 inf 与 nan；")
print("3. bool 只有 True/False（大写开头），且是 int 的子类；")
print("4. str 是 Unicode 字符序列，不可变，len() 数的是字符不是字节；")
print("5. None 表示「没有值」，判断请用 is None。")
