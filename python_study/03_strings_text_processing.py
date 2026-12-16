#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
================================================================================
第 3 章：字符串与文本处理基础
================================================================================
面向读者：有 C++ 基础、正在系统学习 Python 的同学。

本章覆盖：
    创建方式 / 转义与原始字符串 / 索引切片 / 不可变性 / 拼接与重复 /
    大小写 / 去空白 / 查找统计 / 替换 / 拆分与合并 / 类型判断 /
    对齐填充 / 三种格式化 / 编码解码 / 遍历与小工具 / 常见坑

说明：
    代码中用 "# C++ 对比:" 给出 C++ 的等价写法与关键差异。
    运行：python3 03_strings_text_processing.py
================================================================================
"""


def section(text):
    """打印小节标题（辅助函数，不是知识点）。"""
    print("\n" + "-" * 72)
    print("## " + text)
    print("-" * 72)


# ==============================================================================
# 3.1 字符串的创建方式
# ==============================================================================
section("3.1 字符串的创建方式")

# 单引号与双引号完全等价，只影响「内部含引号时」的书写便利
s1 = 'hello'
s2 = "hello"
print(s1 == s2)                     # True
print('他说"你好"', "他说'你好'")     # 两种引号互不干扰时最省事

# 三引号：可以跨行，保留所有换行和缩进
s3 = """第一行
第二行
第三行"""
print(s3)

# 三引号也常用来写文档字符串（docstring），
# 放在函数/类/模块开头会被存进 __doc__
def greet():
    """返回问候语。"""
    return "hi"

print("greet.__doc__ =", greet.__doc__)

# 相邻字面量自动拼接（编译期完成，和 C++ 一样）
s4 = "Py" "thon"
print(s4)                            # Python

# C++ 对比：
#   std::string s1 = "hello";
#   std::string s3 = "第一行\n第二行";   // 多行要手写 \n 或用 raw string
#   std::string s4 = "Py" "thon";       // 相邻字面量拼接，行为相同
#   // Python 没有 char 类型，"a" 就是长度为 1 的 str


# ==============================================================================
# 3.2 转义字符与原始字符串
# ==============================================================================
section("3.2 转义字符与原始字符串")

print("换行符示例: 第一行\n第二行")
print("制表符:\tA\tB")
print("反斜杠: \\")                    # 要写两个反斜杠表示一个
print("双引号: \" 单引号: \'")
print("回车符转义: \r（会把光标移到行首）")
print("十六进制: \x41")                # A
print("Unicode: \u4e2d  \u6587")        # 中文
print("Unicode 名称: \N{BULLET}")       # •

# 原始字符串：r"" 内部反斜杠不转义（写正则、Windows 路径必备）
print(r"C:\new\table")                 # 原样输出 C:\new\table
print(r"\d+\.\d+")                     # 正则表达式写法更清晰
print(len(r"\n"), len("\n"))           # 2 1：原始字符串里是两个字符

# 注意：原始字符串不能以奇数个反斜杠结尾
# print(r"abc\")   # SyntaxError

# C++ 对比：
#   std::string a = "第一行\n第二行";      // 转义规则基本相同
#   std::string p = "C:\\new\\table";     // C++ 没有 r"" 前缀，必须双写
#   // C++11 有 raw string：R"(C:\new\table)"，思路与 Python 的 r"" 相同
#   // 但 Python 的 \u4e2d 是 Unicode 码点，C++ 的 \u 需配合 UTF-8/宽字符处理


# ==============================================================================
# 3.3 索引：正索引与负索引
# ==============================================================================
section("3.3 索引")

s = "Python"
#   索引:  0  1  2  3  4  5
#   负索引 -6 -5 -4 -3 -2 -1
print(s[0], s[1], s[5])        # P y n
print(s[-1], s[-2], s[-6])     # n o P

print("长度:", len(s))          # 6

# 索引越界会抛 IndexError（C++ 的 operator[] 越界是未定义行为，更危险）
try:
    print(s[100])
except IndexError as e:
    print("IndexError:", e)

# C++ 对比：
#   std::string s = "Python";
#   s[0];                    // 'P'（char）
#   s[s.size() - 1];         // 'n'  <-- C++ 没有负索引，要自己算
#   s.at(100);               // 抛 std::out_of_range（对应 IndexError）
#   // Python 的 s[-1] 取最后一个，是日常最常用的写法之一


# ==============================================================================
# 3.4 切片：[start:stop:step]
# ==============================================================================
section("3.4 切片")

s = "abcdefgh"
print(s[0:3])      # abc   左闭右开，不含 stop
print(s[:3])       # abc   省略 start 默认为 0
print(s[3:])       # defgh 省略 stop 默认为末尾
print(s[:])        # abcdefgh 完整副本
print(s[2:6])      # cdef
print(s[-3:])      # fgh   最后三个
print(s[:-2])      # abcdef 去掉最后两个
print(s[::2])      # aceg  步长 2
print(s[1::2])     # bdfh
print(s[::-1])     # hgfedcba 反转字符串（最常用技巧）
print(s[::-2])     # hfdb
print(s[6:2])      # 空串：start > stop 且步长为正时返回 ""
print(s[100:200])  # 空串：切片越界不报错！

print("切片越界不报错，返回:", repr(s[100:200]))

# 切片赋值只对「可变序列」有效，字符串不可变（见 3.5）

# C++ 对比：
#   std::string s = "abcdefgh";
#   s.substr(0, 3);             // "abc"  对应 s[0:3]（参数是 起点, 长度）
#   s.substr(3);                // 对应 s[3:]
#   std::string r(s.rbegin(), s.rend());   // 反转，对应 s[::-1]
#   // 关键差异：Python 是 [start:stop] 语义（stop 不含），
#   //          C++ 的 substr 是 (pos, count) 语义（第二个参数是长度），别记混。
#   // Python 还多出「负索引、负步长、越界安全」三大便利。


# ==============================================================================
# 3.5 字符串不可变性
# ==============================================================================
section("3.5 字符串不可变性")

s = "hello"
# s[0] = "H"        # TypeError: 'str' object does not support item assignment

# 想「修改」只能创建新字符串
s2 = "H" + s[1:]
print(s, "->", s2)                 # hello -> Hello

s3 = s.replace("l", "L")
print("replace 产生新对象:", s, s3)  # hello heLLo

# 所有 str 方法都返回新字符串，原字符串永远不变
print("id 相同吗:", id(s) == id(s3))   # False

# C++ 对比：
#   std::string s = "hello";
#   s[0] = 'H';                // C++ 可以直接改（可变），"Hello"
#   // Python 的 str 是「不可变对象」，类似 const std::string，
#   // 任何修改操作都会生成新对象（返回新串）。
#   // 好处：可安全作为 dict 的键（可哈希）、线程安全、可缓存；
#   // 代价：频繁拼接会有额外开销（见 3.6）。

# 需要「原地修改」的场景一般用 list 暂存，最后 join
chars = list("hello")
chars[0] = "H"
print("先转 list 再改:", "".join(chars))     # Hello


# ==============================================================================
# 3.6 拼接、重复与性能
# ==============================================================================
section("3.6 拼接、重复与性能")

print("a" + "b" + "c")          # 字符串相加（对应 C++ 的 operator+）
print("ab" * 3)                 # ababab  重复（C++ 需手写循环或 std::string(n, ch)）
print(3 * "-")                  # ---
print("-" * 20)                 # 分割线惯用法

# 相邻字面量 + 变量拼接
name = "Tom"
print("Hello, " + name)

# 隐式拼接只在「字面量之间」有效，字面量与变量之间不行
# print("Hello, " name)         # SyntaxError

# 性能提示：循环里 += 会反复创建新对象（O(n²)），大量拼接请用 join
parts = []
for i in range(5):
    parts.append(str(i))
print("join 结果:", "".join(parts))      # 01234
print("等价于:", "".join(str(i) for i in range(5)))   # 生成器写法

# 字符串乘法构造填充串
print("1" + "0" * 5)            # 100000

# C++ 对比：
#   std::string a = "a" + std::string("b");   // 注意字面量相加的问题
#   std::string rep(3, 'x');                  // "xxx"，对应 "x" * 3
#   std::string sep(20, '-');                 // 对应 "-" * 20
#   // C++ 的 += 是原地追加（摊销 O(1)），Python 的 str += 会新建对象，
#   // 所以 Python 推荐 "".join(list)，这是两种语言性能习惯的关键差别。


# ==============================================================================
# 3.7 长度、成员判断与比较
# ==============================================================================
section("3.7 长度、成员判断与比较")

s = "python"
print("len:", len(s))               # 6
print("'py' in s:", "py" in s)      # True   子串判断
print("'PY' in s:", "PY" in s)      # False  区分大小写
print("'z' not in s:", "z" not in s)  # True
print("空串永远在任意串中:", "" in s)  # True（数学上成立，注意这个细节）

# 比较：按 Unicode 码点逐字符比较（字典序）
print("apple < banana:", "apple" < "banana")   # True
print("Z < a:", "Z" < "a")                     # True（'Z'=90 < 'a'=97）
print("abc == abc:", "abc" == "abc")           # True
print("排序:", sorted("cba"))                   # ['a', 'b', 'c']

# C++ 对比：
#   std::string s = "python";
#   s.size();                          // 对应 len(s)
#   s.find("py") != std::string::npos;  // 对应 "py" in s
#   s < "zzz";                          // 字典序比较，行为一致
#   std::sort(v.begin(), v.end());      // 对应 sorted()


# ==============================================================================
# 3.8 大小写转换
# ==============================================================================
section("3.8 大小写转换")

s = "hello World"
print(s.upper())        # HELLO WORLD
print(s.lower())        # hello world
print(s.capitalize())   # Hello world   只有首字符大写，其余变小写
print(s.title())        # Hello World   每个单词首字母大写
print(s.swapcase())     # HELLO wORLD   大小写互换
print("straße".upper()) # STRASSE       ß 会变成两个字符 SS
print("ß".casefold())   # ss            更严格的「大小写折叠」，适合比较

# 大小写不敏感比较：正确姿势是 casefold（其次 lower）
print("ABC".lower() == "abc".lower())        # True
print("Straße".casefold() == "STRASSE".casefold())   # True

# C++ 对比：
#   std::toupper(c) / std::tolower(c)   // 只处理单个字符，要自己循环
#   std::transform(s.begin(), s.end(), s.begin(), ::toupper);
#   // Python 直接对整串操作，且支持 Unicode（C++ 的 ::toupper 只对 ASCII 可靠）


# ==============================================================================
# 3.9 去除空白与指定字符
# ==============================================================================
section("3.9 去除空白与指定字符")

s = "   hello   "
print(repr(s.strip()))       # 'hello'      两端去空白
print(repr(s.lstrip()))      # 'hello   '   去左边
print(repr(s.rstrip()))      # '   hello'   去右边

# 参数是「字符集合」，会从两端反复剥离这些字符（不是整段匹配！）
print("xxhixx".strip("x"))       # hi
print("--hi--".strip("-"))       # hi
print("xyhixy".strip("xy"))      # hi（x、y 都算在集合里）

# 空白包括空格、\t、\n、\r、\f、\v
print(repr(" \t\n hello \r\n ".strip()))   # 'hello'

# C++ 对比：
#   // C++ 没有现成的 strip，需要自己写：
#   size_t b = s.find_first_not_of(" \t\n");
#   size_t e = s.find_last_not_of(" \t\n");
#   s = s.substr(b, e - b + 1);
#   // 或用 C++20 的 std::erase_if / ranges 手动清理
#   // Python 的 strip(set) 语义 = C++ 的 find_first_not_of(set)


# ==============================================================================
# 3.10 查找与统计
# ==============================================================================
section("3.10 查找与统计")

s = "hello world, hello python"
print(s.find("hello"))          # 0    首次出现位置，找不到返回 -1
print(s.find("hello", 1))       # 13   从下标 1 开始找
print(s.rfind("hello"))         # 13   从右往左找
print(s.find("java"))           # -1   找不到返回 -1（不抛异常）
print(s.count("hello"))         # 2
print(s.count("l"))             # 5
print(s.count("o", 0, 8))       # 2    可指定区间

# index 与 find 的区别：找不到时抛 ValueError
print(s.index("world"))         # 6
try:
    s.index("java")
except ValueError as e:
    print("ValueError:", e)

# 重叠子串不重复计数
print("aaaa".count("aa"))       # 2（不是 3）

# C++ 对比：
#   std::string s = "...";
#   s.find("hello");                    // 找不到返回 std::string::npos
#   s.rfind("hello");
#   std::count(s.begin(), s.end(), 'l');
#   // C++ 统一返回 npos（size_t 的 -1），Python 的 find 返回 -1（int），
#   // 且 Python 额外提供 index（找不到抛异常）这一对，按需选择。


# ==============================================================================
# 3.11 替换
# ==============================================================================
section("3.11 替换")

s = "hello"
print(s.replace("l", "L"))        # heLLo   全部替换
print(s.replace("l", "L", 1))     # heLlo   只替换 1 次（第三参数是最多替换次数）
print(s.replace("z", "Z"))        # hello   找不到就原样返回
print("a-b-c".replace("-", ""))    # abc     删除字符：替换为空串

# 连续替换（因为返回新串，可以链式调用）
print("  A,B  ".strip().replace(",", "-"))   # A-B

# C++ 对比：
#   // C++ 没有 replace_all，需要手写循环：
#   size_t pos = 0;
#   while ((pos = s.find("l", pos)) != std::string::npos) {
#       s.replace(pos, 1, "L"); pos += 1;
#   }
#   // 注意 C++ 的 s.replace(pos, len, str) 是「按位置替换」，
#   // Python 的 replace(old, new, count) 是「按内容替换」，同名不同义。


# ==============================================================================
# 3.12 拆分与合并
# ==============================================================================
section("3.12 拆分与合并")

# split：按分隔符拆分（结果不含分隔符，与 C++ 不同）
print("a,b,c".split(","))          # ['a', 'b', 'c']
print("a,b,c".split(",", 1))       # ['a', 'b,c']   最多切 1 次
print("a,b,c".rsplit(",", 1))      # ['a,b', 'c']   从右往左切

# 不带参数：按任意空白切分，并且会丢弃空串（最常用的「分词」写法）
print("  a   b\tc\n".split())      # ['a', 'b', 'c']
print("".split())                  # []  空串切出空列表
print("a,".split(","))             # ['a', '']  带参数时会保留空串

# splitlines：按行切分，自动处理 \n / \r\n / \r
print("a\nb\r\nc".splitlines())    # ['a', 'b', 'c']
print("a\nb\n".splitlines())       # ['a', 'b']（末尾换行不产生空元素）
print("a\nb\n".split("\n"))        # ['a', 'b', '']（对比：split 会留空串）

# join：split 的逆操作，用指定字符连接序列中的字符串
print("-".join(["a", "b", "c"]))   # a-b-c
print("".join(["a", "b", "c"]))    # abc
print(", ".join(["x"]))            # x
print("\n".join(["行1", "行2"]))    # 换行连接，常用来重建文本

# 坑：join 的元素必须全是 str，否则 TypeError
try:
    "-".join([1, 2, 3])
except TypeError as e:
    print("TypeError:", e)
print("-".join(str(x) for x in [1, 2, 3]))    # 1-2-3（先转换）

# C++ 对比：
#   // C++ 没有内置 split，常见写法：
#   std::stringstream ss("a,b,c"); std::string tok;
#   while (std::getline(ss, tok, ',')) v.push_back(tok);
#   // 合并也需要手写循环，或用 C++20 ranges::views::join
#   // Python 的 split / join 是最常用的文本处理组合，务必熟练。


# ==============================================================================
# 3.13 类型判断（isXxx 系列）
# ==============================================================================
section("3.13 类型判断")

print("123".isdigit())       # True   全部是数字字符
print("１２３".isdigit())      # True   全角数字也算
print("-123".isdigit())      # False  负号不是数字
print("1.5".isdigit())       # False  小数点不算
print("abc".isalpha())       # True   全是字母
print("abc1".isalnum())      # True   字母或数字
print("  \t\n".isspace())    # True   全是空白
print("abc".islower())       # True   有字母且全小写
print("123".islower())       # False  没有「大小写」概念时返回 False
print("ABC".isupper())       # True
print("Hello World".istitle())   # True   每个单词首字母大写
print("hello World".istitle())   # False
print("abc_1".isidentifier())    # True   合法标识符
print("1abc".isidentifier())     # False

# 判断能否转成整数：不要用 isdigit 判断一切，用 try 更稳
def is_int(text):
    try:
        int(text)
        return True
    except ValueError:
        return False

print("判断整数:", is_int("123"), is_int(" 123 "), is_int("12a"))  # True True False

# C++ 对比：
#   std::isdigit(c) / std::isalpha(c) / std::isspace(c)   // 单个字符 + <cctype>
#   // Python 是整串判断的方法，且支持 Unicode；
#   // C++ 的 std::isdigit 传非 ASCII 字符是未定义行为，需先转 unsigned char。


# ==============================================================================
# 3.14 对齐、填充与宽度
# ==============================================================================
section("3.14 对齐、填充与宽度")

print("[" + "hi".center(6) + "]")        # [  hi  ]
print("[" + "hi".center(6, "-") + "]")   # [--hi--]
print("[" + "hi".ljust(6, ".") + "]")    # [hi....]
print("[" + "hi".rjust(6, ".") + "]")    # [....hi]

# zfill：用 0 补齐到指定宽度（会正确处理符号）
print("42".zfill(5))        # 00042
print("-42".zfill(5))       # -0042
print("3.14".zfill(6))      # 003.14

# expandtabs：把 \t 展开成空格
print(repr("a\tb".expandtabs(4)))    # 'a   b'

# 表格对齐小例子
rows = [("name", "age"), ("Tom", "18"), ("Jerry", "7")]
for a, b in rows:
    print(f"{a:<8}{b:>5}")           # 左对齐 8 宽 + 右对齐 5 宽

# C++ 对比：
#   #include <iomanip>
#   std::cout << std::setw(6) << std::left << "hi";     // 左对齐
#   std::cout << std::setfill('0') << std::setw(5) << 42;  // 00042
#   // C++ 用「流状态」控制格式，作用会持续到下次修改；
#   // Python 是「每个字符串单独设置」，不会污染后续输出，更不易出错。


# ==============================================================================
# 3.15 f-string 格式化详解（推荐首选）
# ==============================================================================
section("3.15 f-string 格式化详解")

name, age, score = "小明", 18, 92.567
print(f"{name} 今年 {age} 岁，成绩 {score}")     # 直接嵌入变量
print(f"{2 + 3 * 4}")                            # 14  可以写任意表达式
print(f"{'abc'.upper()}")                        # ABC 可以调用方法

# 格式说明符完整结构： {值:[填充][对齐][符号][#][0][宽度][,][.精度][类型]}
print(f"{score:.2f}")        # 92.57   保留 2 位小数
print(f"{score:10.3f}|")     # "    92.567|" 宽度 10，右对齐
print(f"{score:<12.2f}|")    # "92.57       |" 左对齐
print(f"{score:^12.2f}|")    # "   92.57    |" 居中
print(f"{score:*>10.2f}")    # *****92.57    自定义填充字符
print(f"{score:+08.2f}")     # +0092.57     带符号 + 补零
print(f"{42:08.2f}")         # 00042.00

# 整数、进制、千分位、百分比
print(f"{1234567:,}")        # 1,234,567  千分位
print(f"{1234567:_}")        # 1_234_567  下划线分组
print(f"{255:b} {255:o} {255:x} {255:X}")   # 11111111 377 ff FF
print(f"{255:#b} {255:#o} {255:#x}")        # 0b11111111 0o377 0xff
print(f"{65:c}")             # A  按码点转字符
print(f"{0.256:.1%}")        # 25.6%  百分比格式
print(f"{0.256:.2%}")        # 25.60%
print(f"{12345:e}")          # 1.234500e+04  科学计数法

# 字符串的精度 = 截断长度（有用的冷知识）
print(f"{'abcdef':.3}")      # abc
print(f"{'hi':>6}|")         # "    hi|"

# !r / !s / !a：控制用 repr / str / ascii 转换
print(f"{'abc'!r}")          # 'abc'
print(f"{name!r}")           # '小明'
print(f"{'中文'!a}")          # '\u4e2d\u6587'

# = 调试语法（Python 3.8+）：同时打印表达式和值
x = 10
print(f"{x = }")             # x = 10
print(f"{x * 2 = }")         # x * 2 = 20

# 嵌套格式说明符（宽度/精度也可以来自变量）
w, p = 10, 2
print(f"{score:{w}.{p}f}")   #     92.57

# 注意：Python 3.12 之前，f-string 的表达式内部不能出现反斜杠
# print(f"{'\n'}")   # 3.12 之前是 SyntaxError

# C++ 对比：
#   // C++20 std::format 与 f-string 极为相似：
#   std::format("{:.2f}", score);            // 对应 f"{score:.2f}"
#   std::format("{:>6}", "hi");              // 对应 f"{'hi':>6}"
#   // C 风格 printf 对应下面的 % 格式化，但类型必须手动匹配，易错。
#   // Python 的 f-string 会在运行时自动调用 str()/__format__，无需关心类型。


# ==============================================================================
# 3.16 另外两种格式化：format() 与 % 运算符
# ==============================================================================
section("3.16 format() 与 % 格式化")

# (1) str.format()：功能与 f-string 相同，格式串和值分开传
print("{} 今年 {} 岁".format("小明", 18))
print("{1} 和 {0}".format("A", "B"))          # B 和 A   按位置索引
print("{name} 今年 {age} 岁".format(name="小明", age=18))   # 按关键字
print("{0[0]}".format(["x", "y"]))             # x  按索引取值
print("{:*^10}".format("hi"))                  # ****hi****

# (2) % 格式化：C 语言风格，适合从 C/C++ 迁移的代码
print("%s 今年 %d 岁，成绩 %.2f" % ("小明", 18, 92.567))
print("%05.2f" % 3.14159)        # 03.14
print("%x %X %o" % (255, 255, 255))   # ff FF 377
print("%r" % "abc")              # 'abc'  （调用 repr）
print("%-10s|" % "hi")           # "hi        |"
print("%d%%" % 50)               # 50%

# 三种方式的取舍：
#   f-string  -> 默认首选，可读性最好、性能最好（3.6+）
#   format()  -> 需要复用模板字符串时（模板和值分离）
#   %         -> 只在维护老代码/和 C 风格对齐时使用

# C++ 对比：
#   printf("%s 今年 %d 岁，成绩 %.2f\n", name, age, score);   // 对应 (2)
#   // 注意 printf 需要类型严格匹配，Python 的 %s 会自动 str()，
#   // 所以 Python 的 % 格式化「宽松但也会报类型错」（如 %d 传字符串会 TypeError）。


# ==============================================================================
# 3.17 编码与解码：str 与 bytes
# ==============================================================================
section("3.17 编码与解码：str 与 bytes")

text = "中文"
print("str 长度（字符数）:", len(text))            # 2
data = text.encode("utf-8")                       # str -> bytes
print("bytes:", data)                             # b'\xe4\xb8\xad\xe6\x96\x87'
print("bytes 长度（字节数）:", len(data))          # 6

back = data.decode("utf-8")                       # bytes -> str
print("解码回来:", back, back == text)             # 中文 True

# ASCII 只覆盖 0-127，中文编码会失败
print("abc".encode("ascii"))                      # b'abc'
try:
    text.encode("ascii")
except UnicodeEncodeError as e:
    print("UnicodeEncodeError:", e)

# 错误处理策略：ignore / replace / xmlcharrefreplace
print(text.encode("ascii", errors="ignore"))       # b''
print(text.encode("ascii", errors="replace"))      # b'??'
print(text.encode("gbk"))                          # b'\xd6\xd0\xce\xc4'

# 常见编码
print("abc".encode("utf-8"), "abc".encode("utf-16"))
print("utf-8 一个汉字通常 3 字节，gbk 通常 2 字节")

# 字节串与字符串不能直接拼接/比较（C++ 里没有这个区分）
try:
    "a" + b"b"
except TypeError as e:
    print("TypeError:", e)
print("a" == b"a")            # False，类型不同

# ord / chr：字符与 Unicode 码点互转
print(ord("A"), ord("中"), chr(65), chr(20013))   # 65 20013 A 中
print(hex(ord("中")))                             # 0x4e2d

# C++ 对比：
#   std::string s = "中文";        // 这就是 UTF-8 字节串，等价于 Python 的 bytes
#   s.size()                      // 6（字节数），Python 的 len(str) 是 2（字符数）
#   // C++ 处理 Unicode 通常需要第三方库（ICU）或手写 UTF-8 编解码；
#   // Python 内置 str/bytes 分离 + encode/decode，是文本处理的核心模型：
#   //   理解要点：str 是「文本」，bytes 是「字节」，
#   //   文件/网络进出边界必须 encode/decode，中间层用 str。


# ==============================================================================
# 3.18 遍历字符串与常用小工具
# ==============================================================================
section("3.18 遍历与常用小工具")

s = "abc"
# (1) 直接遍历字符（C++ 遍历 std::string 拿到的是 char，Python 拿到的是 1 长字符串）
for ch in s:
    print(ch, end=" ")
print()

# (2) 需要下标时用 enumerate（比 range(len(s)) 更 Pythonic）
for i, ch in enumerate("abc"):
    print(f"{i}:{ch}", end=" ")
print()

# (3) 反向遍历
for ch in reversed("abc"):
    print(ch, end=" ")
print()

# (4) zip 并行遍历两个字符串
for a, b in zip("abc", "123"):
    print(a + b, end=" ")
print()

# (5) all / any 配合生成器做判断
print("全是字母:", all(c.isalpha() for c in "abc"))    # True
print("含数字:", any(c.isdigit() for c in "ab1"))      # True

# (6) 反转、统计、max/min
print("反转:", "abc"[::-1], "".join(reversed("abc")))   # cba cba
print("最长字符:", max("hello"))                        # o
print("字符频次:", {c: "hello".count(c) for c in set("hello")})

# (7) 用 maketrans + translate 做字符映射/删除（比多次 replace 高效）
table = str.maketrans("abc", "xyz")
print("映射:", "aabbcc".translate(table))              # xxyyzz
del_table = str.maketrans("", "", "aeiou")
print("删除元音:", "hello world".translate(del_table))  # hll wrld

# C++ 对比：
#   for (char c : s) { ... }                 // 对应 (1)
#   for (size_t i = 0; i < s.size(); ++i)    // 对应 (2) 的 range(len)
#   std::reverse(s.begin(), s.end());        // 对应 s[::-1]
#   // C++ 无内置 translate，需手写查表替换

# C++ 里 range-based for + 索引可用 std::views::enumerate（C++23），
# 之前通常手写下标；Python 的 enumerate / zip 是最常用的两个内建工具。


# ==============================================================================
# 3.19 多行文本与文本块处理实战
# ==============================================================================
section("3.19 多行文本处理实战")

raw = """
  姓名: 张三
  年龄: 20
  城市: 北京
"""
print("原始文本:", repr(raw))

lines = [line.strip() for line in raw.strip().splitlines() if line.strip()]
print("清洗后的行:", lines)

info = {}
for line in lines:
    if ":" in line:
        key, value = line.split(":", 1)      # 只切第一个冒号
        info[key.strip()] = value.strip()
print("解析结果:", info)

# 重组文本
output = "\n".join(f"{k}={v}" for k, v in info.items())
print(output)

# 用 textwrap 处理缩进/折行
import textwrap
print(textwrap.dedent("""
       第一段
       第二段
"""))
print(textwrap.fill("a very long sentence will be wrapped into several lines", width=20))

# C++ 对比：
#   std::getline 逐行读 + 手写 trim + 手写 split，才能达到上面的效果；
#   Python 用 splitlines / split / join / strip 组合几行就完成，
#   这是 Python 文本处理最常见的「清洗 → 解析 → 重组」三步范式。


# ==============================================================================
# 3.20 本章常见坑汇总
# ==============================================================================
section("3.20 常见坑汇总")

print("""
坑 1：切片是左闭右开、C++ 的 substr 第二参数是长度
    s[0:3] 得 3 个字符；C++ 的 s.substr(0, 3) 也是 3 个字符，
    但 s[1:3] 只有 2 个字符，而 s.substr(1, 3) 是 3 个字符。别照抄。

坑 2：字符串不可变，s[0] = 'x' 直接 TypeError
    需要修改先转 list 再 join，或用 replace / 切片拼接。

坑 3：split(",") 会保留空串，split() 不会
    "a,".split(",") -> ['a', '']；而 " a ".split() -> ['a']。

坑 4：join 只能接字符串序列
    ",".join([1,2]) 会 TypeError，需要先 map(str, ...)。

坑 5：find 返回 -1，index 抛 ValueError
    用 find 时记得判断 -1，别直接把结果当下标用（s[-1] 是最后一个字符，
    这是极其隐蔽的 bug）。

坑 6：.strip("xy") 是「字符集合」不是「前缀」
    "xyhixy".strip("xy") 得 'hi'，不是 'hixy'。

坑 7：str 与 bytes 不能混用
    "a" + b"b" 报 TypeError；文件/网络边界要显式 encode/decode。

坑 8：len(str) 是字符数，不是字节数
    len("中文") == 2，但 UTF-8 下占 6 字节。C++ 的 s.size() 是字节数。

坑 9：f-string 里别写反斜杠（3.12 之前）
    f"{'\\n'}" 会语法错误，提前把值赋给变量再用。
""")

# 逐个验证几个隐蔽坑
s = "abcdef"
print("坑 5 验证:", s.find("z"), "直接当下标会拿到:", s[s.find("z")])   # -1 f
print("坑 6 验证:", "xyhixy".strip("xy"))                               # hi
print("坑 3 验证:", "a,".split(","), "  a ".split())                    # ['a', ''] ['a']
print("坑 8 验证:", len("中文"), len("中文".encode("utf-8")))            # 2 6


# ==============================================================================
# 本章小结
# ==============================================================================
section("本章小结")
print("""
1. 单双三引号等价，三引号可跨行；r"" 是原始字符串（正则/路径必备）；
2. 索引支持负数，切片 [start:stop:step] 左闭右开、越界安全、可反序；
3. str 不可变，任何「修改」都是生成新对象；
4. 大量拼接用 "".join(list)，不要在循环里 +=；
5. 常用方法：strip / split / join / replace / find / count / startswith / endswith；
6. isXxx 系列是整串判断，isdigit 不认识负号和小数点；
7. 对齐填充用 ljust / rjust / center / zfill，或直接用格式化；
8. f-string 是首选格式化方式，格式说明符与 C++20 std::format 几乎一致；
9. str 是文本（字符），bytes 是字节，encode/decode 是两者桥梁；
10. 文本处理范式：splitlines -> strip -> split -> 处理 -> join。
""")
