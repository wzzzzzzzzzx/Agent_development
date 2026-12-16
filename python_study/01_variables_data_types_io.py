#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
================================================================================
第 1 章：变量、数据类型与输入输出
================================================================================
面向读者：有 C++ 基础、正在系统学习 Python 的同学。

本文件的组织方式：
    1) 先注释说明「这个知识点在 Python 里是什么行为」；
    2) 紧跟可直接运行的 Python 代码；
    3) 代码中用 "# C++ 对比:" 给出 C++ 的等价写法与关键差异。

运行方式：
    python3 01_variables_data_types_io.py

提示：
    文中标注 [交互] 的代码默认被注释/关闭，避免脚本阻塞；
    打开后即可在终端体验 input()。
================================================================================
"""

import sys
import math
import keyword


def section(text):
    """打印小节标题。

    这个辅助函数只服务于本文件的可读性，本身不是知识点。
    """
    print("\n" + "-" * 72)
    print("## " + text)
    print("-" * 72)


# ==============================================================================
# 1.1 输出入门：print()
# ==============================================================================
section("1.1 输出入门：print()")

print("hello world")

# 说明：
#   Python 的 print 是「内置函数」，不需要 include 任何头文件，
#   也不需要 main 函数、不需要分号结尾（分号可以写但不推荐）。
#
# C++ 对比：
#   #include <iostream>
#   int main() {
#       std::cout << "hello world" << std::endl;
#       return 0;
#   }


# ==============================================================================
# 1.2 变量的定义与动态类型
# ==============================================================================
section("1.2 变量的定义与动态类型")

# Python 的变量不需要声明类型，赋值即创建。变量本质是「名字 -> 对象」的绑定。
count = 10          # int
price = 3.14        # float
name = "Tom"        # str
flag = True        # bool

print(count, price, name, flag)

# 关键差异：同一个名字可以先后绑定到不同类型的对象（动态类型）
count = "现在 count 指向了一个字符串"   # 合法！
print(count)

# C++ 对比：
#   int count = 10;              // 静态类型，编译期确定
#   double price = 3.14;
#   std::string name = "Tom";
#   bool flag = true;
#   count = "abc";               // 编译错误：不能把 const char* 赋给 int
#
# 记忆点：
#   C++ 变量的类型在「变量」上；Python 变量的类型在「对象」上，
#   变量本身只是标签，随时可以改贴到别的对象上。


# ==============================================================================
# 1.3 变量命名规则与命名风格
# ==============================================================================
section("1.3 变量命名规则与命名风格")

# 硬性规则（违反会报 SyntaxError）：
#   1) 只能由字母、数字、下划线组成；
#   2) 不能以数字开头；
#   3) 区分大小写（Name 和 name 是两个变量）；
#   4) 不能使用 Python 关键字（如 if、for、class、None、True 等）。
student_name = "小明"      # 合法
_name2 = "下划线开头也合法"  # 合法
Name = "大写开头的另一个变量"
print(student_name, _name2, Name)

# Python 的关键字列表（相当于 C++ 的保留字）
print("关键字数量：", len(keyword.kwlist))
print(keyword.kwlist)

# 命名风格（PEP 8 官方建议）：
#   变量 / 函数：蛇形命名 snake_case   -> student_name, get_user_id
#   类：大驼峰 PascalCase             -> class StudentInfo
#   常量：全大写 + 下划线               -> MAX_SIZE, DEFAULT_TIMEOUT
#
# C++ 对比：
#   C++ 常见 camelCase / 匈牙利命名 -> studentName, iCount
#   C++ 关键字: int, class, return, const ...
#   注意 Python 没有 int/char 这类类型关键字，但多了 None/True/False/elif 等。

# 私有约定：名字前加单个下划线表示「内部使用」（不是强制访问控制）
_internal_value = 42
print(_internal_value)

# C++ 对比：C++ 用 private/protected 做编译期访问控制；
#          Python 靠「单下划线 = 请勿外部使用」/「双下划线触发名字改写」的约定。


# ==============================================================================
# 1.4 赋值：基本赋值、链式赋值、多重赋值、交换
# ==============================================================================
section("1.4 赋值：基本赋值、链式赋值、多重赋值、交换")

# (1) 基本赋值
a = 1

# (2) 链式赋值：多个名字绑定到同一个对象
x = y = z = 100
print(x, y, z)

# (3) 多重赋值（元组解包）：右侧先打包，再按位置逐个解包
p, q, r = 1, 2, 3
print(p, q, r)

# 利用 * 收集剩余元素（C++ 没有直接等价语法）
first, *middle, last = [1, 2, 3, 4, 5]
print(first, middle, last)   # 1 [2, 3, 4] 5

# (4) 交换两个变量：右侧先求值成元组，再解包回左侧
m, n = 1, 2
m, n = n, m
print("交换后:", m, n)

# C++ 对比：
#   int m = 1, n = 2;
#   int tmp = m; m = n; n = tmp;      // 需要临时变量
#   // 或 std::swap(m, n);
#   // 或 C++11 起：std::tie(m, n) = std::make_pair(n, m);
#
# C++ 对比（链式赋值）：
#   int x, y, z;
#   x = y = z = 100;                  // 形式相同，但 C++ 是「值拷贝」；
#                                     // Python 是多个名字指向同一个对象（引用语义）


# ==============================================================================
# 1.5 整数 int：任意精度
# ==============================================================================
section("1.5 整数 int：任意精度")

i = 42
print(i, type(i))

# Python 的 int 是「无上限」的任意精度整数，运算不会溢出（只受内存限制）
big = 10 ** 100
print("10 的 100 次方 =", big)
print("类型依然是:", type(big))

# C++ 对比：
#   int i = 42;                 // 通常 32 位
#   long long big = 1;
#   for (int k = 0; k < 100; ++k) big *= 10;   // 早已溢出（UB/回绕）
#   // C++ 需要 boost::multiprecision::cpp_int 之类的库才能做到任意精度

# 进制字面量（与 C++ 基本一致）
print(0b1010)        # 二进制 -> 10
print(0o17)          # 八进制 -> 15
print(0x1F)          # 十六进制 -> 31
print(1_000_000)     # 下划线分隔，纯可读性 -> 1000000

# C++ 对比：
#   int a = 0b1010;    // C++14 起支持二进制字面量
#   int b = 017;       // C++ 的八进制是前导 0，Python 用 0o 前缀，更不容易写错
#   int c = 0x1F;
#   int d = 1'000'000; // C++14 起用单引号分隔；Python 用下划线


# ==============================================================================
# 1.6 浮点数 float：IEEE-754 双精度
# ==============================================================================
section("1.6 浮点数 float：IEEE-754 双精度")

pi = 3.14159
sci = 1.5e3        # 1500.0  科学计数法
tiny = 1e-3        # 0.001
print(pi, sci, tiny, type(pi))

# Python 的 float 就是 C++ 的 double（64 位），没有单精度 float 类型
print("float 的精度范围与 C++ double 相同")

# 经典浮点误差（和 C++ 完全一样，因为都是 IEEE-754）
print(0.1 + 0.2)               # 0.30000000000000004
print(0.1 + 0.2 == 0.3)        # False
print(math.isclose(0.1 + 0.2, 0.3))   # True：推荐用 isclose 判断

# C++ 对比：
#   double a = 0.1 + 0.2;               // 同样是 0.30000000000000004
#   bool eq = (a == 0.3);               // false
#   bool ok = std::abs(a - 0.3) < 1e-9; // 惯用做法
#   // C++20 也可以 std::abs(a-0.3) <= std::numeric_limits<double>::epsilon() * k

# 特殊值：inf / nan（对应 C++ 的 INFINITY / NAN）
inf_v = float("inf")
nan_v = float("nan")
print(inf_v, nan_v)
print(nan_v == nan_v)          # False：NaN 不等于自身（与 C++ 一致）

# C++ 对比：
#   double inf_v = std::numeric_limits<double>::infinity();
#   double nan_v = std::numeric_limits<double>::quiet_NaN();
#   bool b = (nan_v == nan_v);         // false

# 注意：浮点数字面量即使是整数形式，也要带小数点或指数才算 float
print(type(3.0), type(3))
print(3.0 == 3)                # True：数值相等（int 与 float 可以比较）


# ==============================================================================
# 1.7 复数 complex
# ==============================================================================
section("1.7 复数 complex")

c = 3 + 4j          # 虚部用 j 或 J（C++ 用 i，且要 std::complex）
print(c, type(c))
print("实部:", c.real, "虚部:", c.imag)
print("模长:", abs(c))          # 5.0

# C++ 对比：
#   #include <complex>
#   std::complex<double> c(3, 4);
#   c.real(); c.imag(); std::abs(c);

# 复数与浮点数一样有精度误差
print(complex(1, 2) * complex(1, -2))   # (5+0j)


# ==============================================================================
# 1.8 布尔 bool
# ==============================================================================
section("1.8 布尔 bool")

t = True
f = False
print(t, f, type(t))

# Python 的 bool 是 int 的子类：True == 1，False == 0
print(True + True)             # 2
print(True * 10)               # 10
print(isinstance(True, int))   # True：这一点常让 C++ 程序员意外

# C++ 对比：
#   bool t = true, f = false;
#   int s = t + t;                 // 2（bool 会整型提升），行为恰好相同
#   // 但 C++ 中 bool 是独立类型，std::is_same_v<bool,int> == false
#
# 注意：Python 里 True/False 首字母必须大写，true/false 是未定义名字（NameError）；
#      C++ 是小写 true/false，别写混。

# bool 参与运算时按 1/0 处理，但参与 and/or 时按「真值」处理（见第 2 章）


# ==============================================================================
# 1.9 字符串 str 初识（详见第 3 章）
# ==============================================================================
section("1.9 字符串 str 初识")

s1 = 'single'
s2 = "double"
s3 = """三引号可以
跨多行"""
print(s1, s2)
print(s3)

# 重要差异：Python3 的 str 是「Unicode 字符序列」，不是字节序列
text = "你好"
print("字符数:", len(text))                  # 2（按字符计）
print("UTF-8 字节数:", len(text.encode("utf-8")))   # 6
print("类型:", type(text))

# C++ 对比：
#   std::string s = "你好";       // 这是 UTF-8 字节序列，s.size() 为 6
#   std::wstring ws = L"你好";    // 宽字符，按 wchar_t 计
#   // Python 的 str ≈ C++ 的 std::u32string（码点序列）语义 + 丰富的文本方法
#
# Python 的 bytes 类型才对应 C++ 的 std::string（原始字节）：
print(b"abc", type(b"abc"))


# ==============================================================================
# 1.10 空值 None
# ==============================================================================
section("1.10 空值 None")

result = None
print(result, type(result))        # None <class 'NoneType'>

# None 是 NoneType 的唯一实例，表示「没有值 / 空」，判断用 is
if result is None:
    print("result 是 None")

# C++ 对比：
#   指针空值：int* p = nullptr;
#   可选值：  std::optional<int> o; o.has_value() == false;
#   // Python 的 None 更像「所有类型都能赋的空值」，无需 null check 也能赋值
#
# 注意：
#   1) 判断空值请用 `is None`，不要用 `== None`（== 可被重载，is 不可）；
#   2) None 不等于 0、""、False（虽然它们在 if 里都是假值）。


# ==============================================================================
# 1.11 类型查询：type() 与 isinstance()
# ==============================================================================
section("1.11 类型查询：type() 与 isinstance()")

print(type(3))                  # <class 'int'>
print(type(3.0))                # <class 'float'>
print(type("s"))                # <class 'str'>
print(type(True))               # <class 'bool'>
print(type(None))               # <class 'NoneType'>
print(type([1, 2]))             # <class 'list'>

# type(x) is int 判断「精确类型」
print(type(3) is int)           # True
print(type(True) is int)        # False：bool 是子类但不等于 int

# isinstance(x, T) 判断「是否属于某类型或其子类」，更推荐
print(isinstance(3, int))       # True
print(isinstance(True, int))    # True（子类关系）
print(isinstance("abc", (int, str)))   # True：第二个参数可以是元组，等价于「或」

# C++ 对比：
#   typeid(3).name();                        // 运行时类型信息
#   std::is_same_v<decltype(x), int>         // 编译期精确判断（对应 type(x) is int）
#   dynamic_cast<Base*>(p) != nullptr        // 对应 isinstance 的「含继承」判断


# ==============================================================================
# 1.12 类型转换
# ==============================================================================
section("1.12 类型转换")

# (1) 字符串 -> 数字
print(int("42"))                # 42
print(int(" 42 "))              # 42：会自动去掉两端空白
print(float("3.14"))            # 3.14
print(int("FF", 16))            # 255：按指定进制解析（C++ 用 std::stoi(s, nullptr, 16)）
print(int("0x1F", 16))          # 31：允许带 0x 前缀
print(int("1010", 2))           # 10
print(int("-7"))                # -7

# (2) 数字 -> 字符串
print(str(123), type(str(123)))         # "123"
print(str(3.5), str(True), str(None))   # 3.5 True None

# (3) 浮点 -> 整数：向零截断（与 C++ static_cast 一致）
print(int(3.99), int(-3.99))    # 3 -3

# C++ 对比：
#   std::stoi("42");            // 也可以 std::stoi(s, nullptr, 16)
#   std::stod("3.14");
#   std::to_string(123);
#   static_cast<int>(3.99);     // 3，向零截断，行为一致
#
# 差异：C++ 的 std::stoi 遇到非法输入抛异常；Python 的 int() 抛 ValueError。
#      Python 没有「隐式」数值类型转换，也不存在 char->int 的隐式转换。

# (4) 转布尔：遵循「真值测试」规则（0、0.0、""、[]、{}、None 为 False）
print(bool(0), bool(1), bool(-1), bool(0.0), bool(""), bool("0"), bool(None))
# False True True False False True False
# 坑：bool("0") 是 True，因为非空字符串都是真！

# (5) 字符与码点
print(ord("A"), ord("中"))      # 65 20013
print(chr(65), chr(20013))      # A 中
# C++ 对比：
#   int code = 'A';             // 隐式转换得 65（仅限 ASCII）
#   char ch = static_cast<char>(65);
#   // 处理 Unicode 码点需 std::wstring / 手写 UTF-8 转换，Python 内置 ord/chr


# ==============================================================================
# 1.13 输入：input()
# ==============================================================================
section("1.13 输入：input()")


def demo_input():
    """演示 input()：从标准输入读取「一行文本」，返回值永远是 str。"""
    name = input("请输入你的名字：")
    print(f"你好，{name}！")

    # 想得到数字必须自己转换；不转换就参与加法会 TypeError
    age_text = input("请输入你的年龄：")
    age = int(age_text)                      # 可能抛 ValueError，生产代码需 try
    print(f"你的年龄是 {age}，明年的年龄是 {age + 1}")

    # 一行读入多个值：split() 按空白切分，map() 批量转换
    line = input("请输入两个整数（空格分隔）：")
    a, b = map(int, line.split())
    print(f"a + b = {a + b}")


# C++ 对比：
#   int age;
#   std::cin >> age;            // 按目标类型自动解析，读失败要判断流状态
#   std::string line;
#   std::getline(std::cin, line);
#   std::string name;
#   std::cin >> name;           // 遇到空白就停
#
# 关键差异：
#   1) Python 的 input() 永远返回 str，必须手动 int()/float() 转换；
#   2) C++ 的 cin >> 会跳过前导空白、按类型解析；input() 读整整一行；
#   3) 输入结束（EOF）时 Python 抛 EOFError，C++ 是流状态置位。

# [交互] 打开下面开关即可体验；脚本默认跳过以免阻塞
RUN_INPUT_DEMO = False
if RUN_INPUT_DEMO:
    try:
        demo_input()
    except EOFError:
        print("（没有收到输入，已跳过）")


# ==============================================================================
# 1.14 输出：print 的参数（sep / end / file / flush）
# ==============================================================================
section("1.14 输出：print 的参数")

# (1) 一次输出多个值，默认用空格分隔
print("Python", "is", "fun")

# (2) sep：分隔符
print("2026", "12", "15", sep="-")     # 2026-12-15
print("a", "b", "c", sep="")           # abc：等价于 C++ 连续 <<

# (3) end：结尾字符，默认是换行 "\n"
print("不会换行", end="")
print("——接着打印")
print("用竖线结尾", end="|\n")

# (4) file：输出到其他流（stderr）
print("这是一条错误提示", file=sys.stderr)

# (5) flush：立刻刷新缓冲区
print("立即刷新", flush=True)

# C++ 对比：
#   std::cout << "2026" << "-" << "12" << "-" << "15" << std::endl;
#   std::cout << "不会换行";                 // 默认不换行
#   std::cerr << "错误提示" << std::endl;     // 对应 file=sys.stderr
#   std::cout << std::flush;                 // 对应 flush=True
#   // endl 相当于 "\n" + flush；Python 的 print 默认只换行不强制 flush
#   // C++20 可用 std::format_to 拼接，或用 std::print（C++23）


# ==============================================================================
# 1.15 输出格式化三种方式（第 3 章会展开细讲）
# ==============================================================================
section("1.15 输出格式化三种方式")

name, age, score = "小明", 18, 92.567

# (1) f-string（Python 3.6+，最推荐，见字知义）
print(f"{name} 今年 {age} 岁，成绩 {score:.2f}")

# (2) str.format()
print("{} 今年 {} 岁，成绩 {:.2f}".format(name, age, score))

# (3) 旧式 % 格式化（风格与 C 的 printf 一致）
print("%s 今年 %d 岁，成绩 %.2f" % (name, age, score))

# C++ 对比：
#   printf("%s 今年 %d 岁，成绩 %.2f\n", name, age, score);   // 与 (3) 几乎一样
#   // C++20: std::format("{} 今年 {} 岁", name, age)         // 与 (2) 几乎一样
#   // 推荐：Python 用 f-string；C++20 用 std::format


# ==============================================================================
# 1.16 常量：Python 没有 const
# ==============================================================================
section("1.16 常量")

MAX_SIZE = 1024          # 全大写 = 约定俗成「请不要修改」
PI_APPROX = 3.14159
print(MAX_SIZE, PI_APPROX)

# Python 没有编译期的常量机制，赋值只是「约定」；修改不会报错
MAX_SIZE = 2048
print("改了也不会报错:", MAX_SIZE)

# C++ 对比：
#   const int MAX_SIZE = 1024;        // 编译期阻止修改
#   constexpr double PI = 3.14159;     // 编译期常量，可用于模板参数/数组长度
#
# 需要强约束时 Python 的替代方案：
#   1) 用命名约定 + 代码评审；
#   2) 用 enum.Enum / typing.Final（仅类型检查器提示）；
#   3) 用 frozenset/tuple 等不可变容器固化数据。


# ==============================================================================
# 1.17 删除变量：del
# ==============================================================================
section("1.17 删除变量：del")

temp = 99
print("删除前:", temp)
del temp          # 解除「名字 temp -> 对象 99」的绑定
try:
    print(temp)
except NameError as e:
    print("删除后访问报错:", e)

# C++ 对比：
#   int temp = 99;
#   // 没有「删除变量」的语法，变量随作用域结束而销毁
#   // delete 是释放 new 出来的堆内存（与 Python 的 del 语义完全不同）
#
# Python 的 del 还可以删容器元素/切片（对应 C++ 的 erase）：
nums = [1, 2, 3, 4, 5]
del nums[0]        # 删索引 0 -> [2, 3, 4, 5]
del nums[1:3]      # 删切片   -> [2, 5]
print(nums)
# C++ 对比：nums.erase(nums.begin());  nums.erase(nums.begin()+1, nums.begin()+3);


# ==============================================================================
# 1.18 变量是「名字绑定对象」：引用语义与 id()
# ==============================================================================
section("1.18 变量是「名字绑定对象」：引用语义与 id()")

# id(x) 返回对象的唯一标识（CPython 中近似于内存地址）
num_a = 10
print("id(num_a) =", id(num_a))

# 可变对象：两个名字指向同一个对象，通过任意名字修改都会互相影响
list_a = [1, 2, 3]
list_b = list_a            # 注意：这里是「绑定」，不是拷贝
list_b.append(4)
print("list_a =", list_a)  # [1, 2, 3, 4]  -> 被 list_b 影响
print("list_a is list_b:", list_a is list_b)   # True
print("id 相同:", id(list_a) == id(list_b))

# 需要独立副本时显式拷贝
list_c = list_a.copy()     # 浅拷贝（等价于 list_a[:] 或 list(list_a)）
list_c.append(5)
print("list_a 未受影响:", list_a)
print("list_a is list_c:", list_a is list_c)   # False

# 不可变对象：重新赋值只是「重新绑定名字」，原对象不变
x_num = 10
y_num = x_num
y_num += 1                 # int 不可变，这里创建了新对象 11 并让 y_num 指向它
print("x_num =", x_num, "y_num =", y_num)   # 10 11

# C++ 对比：
#   std::vector<int> a{1,2,3};
#   std::vector<int>& b = a;        // b 是引用：修改 a 会变（对应 Python 的 list_b = list_a）
#   std::vector<int> c = a;         // c 是深拷贝（对应 Python 的 a.copy() 的效果）
#   int x = 10; int y = x; y += 1;  // 值语义，x 不变（与 Python int 表现一致）
#
# 核心差异：
#   C++ 默认「值语义 + 显式 & 取引用」；Python 默认「引用语义（全体都是指针）」。
#   Python 赋值永远不复制对象，只复制「指向对象的引用」。

# 小整数缓存：CPython 会复用 -5~256 的小整数对象（实现细节，不要依赖）
small_1 = 100
small_2 = 100
print("小整数 is 结果:", small_1 is small_2)   # 通常 True（同一个缓存对象）
# 用运行时构造的方式（避免编译期常量折叠）观察「大整数是两个不同对象」
big_1 = int("10000000000")
big_2 = int("10000000000")
print("大整数 is 结果:", big_1 is big_2)       # False（运行时分别创建了两个对象）
print("但它们相等:", big_1 == big_2)           # True（数值相等）
# 结论：比较数值用 ==，比较「是不是同一个对象」才用 is（如 is None、is True）。


# ==============================================================================
# 1.19 变量作用域速览：局部 / 全局
# ==============================================================================
section("1.19 变量作用域速览")

GLOBAL_COUNTER = 0            # 模块级（全局）变量


def increase():
    """函数内部赋值会创建局部变量，除非显式声明 global。"""
    global GLOBAL_COUNTER     # 声明后赋值才是修改全局变量
    GLOBAL_COUNTER += 1
    local_value = 100         # 局部变量，函数外不可见
    return local_value


print("函数内局部值:", increase())
print("全局变量已被修改:", GLOBAL_COUNTER)

# C++ 对比：
#   int g = 0;
#   void increase() { g += 1; }          // C++ 里直接就能改全局变量
#   // Python 中「函数内赋值」默认创建局部名字，必须写 global 才能改全局
#   // 更推荐把状态作为参数/返回值传递，而不是用 global

# 注意：函数内「只读」访问全局变量不需要 global；只有「赋值」才需要


# ==============================================================================
# 1.20 类型注解：可选的「伪静态类型」
# ==============================================================================
section("1.20 类型注解（可选）")


def add_numbers(a: int, b: int) -> int:
    """类型注解只是提示，运行时不校验，也不会改变动态类型行为。"""
    return a + b


print(add_numbers(1, 2))
print(add_numbers("Py", "thon"))     # 不报错！注解不阻止任何调用

typed_count: int = 0
typed_name: str = "Tom"
print(typed_count, typed_name)

# C++ 对比：
#   int add(int a, int b) { return a + b; }
#   // C++ 的形参类型是强制约束，传错类型要么编译失败，要么发生隐式转换
#
# Python 注解的作用：
#   1) 给 IDE / mypy / pyright 做静态检查；
#   2) 便于阅读和自动补全；
#   3) 运行期仅存于 __annotations__，不参与任何检查。


# ==============================================================================
# 1.21 本章常见错误速查
# ==============================================================================
section("1.21 本章常见错误速查")

errors_demo = [
    ("NameError", "使用了未定义（或已 del）的变量", "print(undefined_name)"),
    ("TypeError", "类型不匹配，如 '1' + 1", "1 + '1'"),
    ("ValueError", "类型对但值非法，如 int('abc')", "int('abc')"),
    ("IndentationError", "缩进不一致（C++ 用 {} 分块，Python 用缩进）", "if True:\\n print(1)\\n  print(2)"),
]
for err_name, reason, sample in errors_demo:
    print(f"{err_name:18} {reason}")
    print(f"{'':18} 示例: {sample}")

# 逐个验证上面两类最容易踩的异常
try:
    1 + "1"
except TypeError as e:
    print("\n捕获 TypeError:", e)

try:
    int("abc")
except ValueError as e:
    print("捕获 ValueError:", e)

# C++ 对比：
#   1 + "1"            -> C++ 编译错误（类型不兼容）
#   std::stoi("abc")   -> 抛 std::invalid_argument（对应 ValueError）
#   Python 的缩进错误是语法错误，无法用 try 捕获（编译期就失败）


# ==============================================================================
# 本章小结
# ==============================================================================
section("本章小结")
print("""
1. Python 变量是「名字 -> 对象」的绑定，动态类型，无声明、无 const；
2. int 任意精度，float == C++ 的 double，bool 是 int 子类；
3. str 是 Unicode 字符序列，bytes 才是 C++ std::string 的等价物；
4. None 判空用 is None；
5. 类型转换是显式的：int()/float()/str()/bool()/ord()/chr()；
6. input() 永远返回 str，必须手动转换；
7. print 的 sep / end / file / flush 覆盖了 C++ 能力；
8. 赋值永远是引用绑定，需要独立副本必须显式 copy。
""")
