# -*- coding: utf-8 -*-
"""
================================================================================
第 15 章 异常处理与基础调试
15.2 常见异常类型
================================================================================
本节包含：
    15.2.1 NameError
    15.2.2 TypeError
    15.2.3 ValueError
    15.2.4 IndexError 与 KeyError

语法边界说明：
    本节是「认脸」——认识五类最常见的异常长什么样、怎么区分、怎么绕开。
    错误写法一律注释保留（注里写清完整异常名），同一句代码再放进 try/except 跑一遍，
    把真实报错打印出来做对照。try/except 的语法细节在 15.3 节，本节只当工具用。
    自定义异常类需要 class（第 16 章），本节不涉及。
================================================================================
"""

import math

print("=" * 72)
print("15.2.1 NameError")
print("=" * 72)

# ------------------------------------------------------------------------------
# 【知识点 1】用了不存在的名字：NameError
# ------------------------------------------------------------------------------
# 错误写法（会崩，注释掉）：print(total)     -> NameError: name 'total' is not defined
# 原因：total 从来没被赋值过，执行到这一行时这个名字不存在。
try:
    print(total)
except NameError as e:
    print("NameError ->", e)               # name 'total' is not defined

# 正确写法：先定义再使用。注意顺序——即使下面有 total = 0，上面那行依然找不到它。
total = 0
print("先定义后使用：total =", total)       # 0

# C++ 对比：
#     std::cout << total;    // 编译错误：'total' was not declared in this scope
#     int total = 0;
#     // 关键差异：C++ 的「名字不存在」编译期就报错，压根打不出可执行文件；
#     // Python 是动态语言，名字运行时才解析，于是变成运行时 NameError。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 2】拼写错误：最常见、也最容易看漏
# ------------------------------------------------------------------------------
size = 10
# 错误写法（会崩，注释掉）：print(szie)     -> NameError: name 'szie' is not defined
try:
    print(szie)
except NameError as e:
    print("NameError ->", e)               # name 'szie' is not defined
print("正确拼写：size =", size)              # 10

# 更隐蔽的坑：赋值语句拼错「不报错」，只会悄悄多出一个新变量。
#     count = 0
#     cont = count + 1      # 本意 count += 1，结果只多了个 cont；print(count) 仍是 0
print("坑：赋值拼错不报 NameError，而是创建新变量 -> 变成安静的逻辑错误")

# C++ 对比：
#     int size = 10;  std::cout << szie;      // 编译错误：'szie' was not declared
#     int count = 0;  int cont = count + 1;   // 合法，只是多了个没用到的变量
#     // 「拼错变成新变量」两种语言都有，最多靠编译器警告提醒。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 3】作用域误用：函数里的局部变量，外面拿不到
# ------------------------------------------------------------------------------
def calc_area():
    inner = 42                # 只在函数内部存在
    return inner


print("函数返回：", calc_area())              # 42
# 错误写法（会崩，注释掉）：print(inner)     -> NameError: name 'inner' is not defined
try:
    print(inner)
except NameError as e:
    print("NameError ->", e)               # name 'inner' is not defined
print("正确写法：用 return 把结果拿出来 ->", calc_area())      # 42

# 变体：「函数里先读后赋值」触发 NameError 的子类 UnboundLocalError
limit = 100


def bad_read():
    # 错误写法（会崩，注释掉）：
    #     print(limit)     # 想读全局
    #     limit = 200      # 这一行让 limit 变成本地变量，于是上一行读不到它
    #     # UnboundLocalError: cannot access local variable 'limit'
    #     #                    where it is not associated with a value
    limit = 200           # 只保留赋值才不会崩
    return limit


print("bad_read() =", bad_read(), " 全局 limit 仍是：", limit)   # 200 全局 limit 仍是： 100

# 补充：del 之后再用也是 NameError；UnboundLocalError 的父类就是 NameError，
#       所以 except NameError 能一并抓住它。

# C++ 对比：
#     int calcArea() { int inner = 42; return inner; }
#     std::cout << inner;   // 编译错误：inner 未声明（作用域编译期就确定）
#     void badRead(){ std::cout << limit; int limit = 200; }   // 编译错误：使用未声明变量
#     // Python 的这类错误「运行到那一行才报」，藏在没走到的分支里就永远发现不了。

print("=" * 72)
print("15.2.2 TypeError")
print("=" * 72)

# ------------------------------------------------------------------------------
# 【知识点 4】类型不匹配：字符串 + 数字
# ------------------------------------------------------------------------------
# 错误写法（会崩，注释掉）：
#     "年龄：" + 18      -> TypeError: can only concatenate str (not "int") to str
try:
    msg = "年龄：" + 18
except TypeError as e:
    print("TypeError ->", e)        # can only concatenate str (not "int") to str

age = 18
print("str() 转换：", "年龄：" + str(age))       # 年龄：18
print("f-string  ：", f"年龄：{age}")            # 年龄：18

# C++ 对比：
#     std::string s = "年龄：" + 18;                   // 编译错误：no matching operator+
#     std::string t = "年龄：" + std::to_string(18);   // 显式转换，等同 str()
#     // C++ 的坑：std::string("abc") + 1 合法（指针加法），不报错、直接跑飞；
#     // Python 宁抛 TypeError 也不隐式转换。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 5】参数个数不对：少传或多传
# ------------------------------------------------------------------------------
def make_card(name, age):
    return f"{name}（{age} 岁）"


print("正常调用：", make_card("小明", 18))        # 小明（18 岁）
# 错误写法（会崩，注释掉）：
#     make_card("小明")
#     # TypeError: make_card() missing 1 required positional argument: 'age'
try:
    make_card("小明")
except TypeError as e:
    print("少传参数 ->", e)
# 错误写法（会崩，注释掉）：
#     make_card("小明", 18, "男")
#     # TypeError: make_card() takes 2 positional arguments but 3 were given
try:
    make_card("小明", 18, "男")
except TypeError as e:
    print("多传参数 ->", e)


# 规避：给可选参数默认值（第 13 章）
def make_card_v2(name, age, gender="未知"):
    return f"{name}（{age} 岁，{gender}）"


print("带默认值：", make_card_v2("小红", 20))        # 小红（20 岁，未知）

# C++ 对比：
#     std::string makeCard(std::string name, int age);
#     makeCard("小明");             // 编译错误：too few arguments
#     makeCard("小明", 18, "男");   // 编译错误：too many arguments
#     // C++ 编译期拦住，Python 在「调用发生那一刻」才报错，
#     // 所以写错的调用可能藏在一个跑不到的分支里长期不被发现。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 6】不可调用：'xxx' object is not callable
# ------------------------------------------------------------------------------
def double(x):
    return x * 2


print("函数调用：", double(5))       # 10
double = 100                         # 同名变量把函数「盖掉了」
# 错误写法（会崩，注释掉）：double(5)    -> TypeError: 'int' object is not callable
try:
    double(5)
except TypeError as e:
    print("被覆盖后 ->", e)          # 'int' object is not callable
print("规避：别用函数名或内置名（list、str、sum…）当变量名")
# 同族报错：len(123) / None + 1 / 列表用字符串下标，报的都是 TypeError

# C++ 对比：
#     int double(int x){ return x*2; }   int double = 100;   // 编译错误：redefinition
#     // C++ 里函数名和变量名不能在同一作用域重名，编译期就拦住；
#     // Python 的名字只是「指向对象的标签」，重新赋值就把标签挪走了，
#     // 于是运行时才发现「这个对象根本不能调用」。

print("=" * 72)
print("15.2.3 ValueError")
print("=" * 72)

# ------------------------------------------------------------------------------
# 【知识点 7】类型对、值不对：int("abc")
# ------------------------------------------------------------------------------
# 区分口诀：TypeError = 类型不对（没资格做这件事）
#           ValueError = 类型对、值非法（有资格，但内容不行）
# 错误写法（会崩，注释掉）：
#     int("abc")    -> ValueError: invalid literal for int() with base 10: 'abc'
try:
    n = int("abc")
except ValueError as e:
    print("ValueError ->", e)       # invalid literal for int() with base 10: 'abc'
# 对照：换成 None，就成了类型错
try:
    int(None)
except TypeError as e:
    print("int(None) 是类型错 ->", e)
    # int() argument must be a string, a bytes-like object or a real number, not 'NoneType'
print("对比：int(None) -> TypeError（None 这个类型它不接受）")
print("      int('abc') -> ValueError（字符串它接受，但 'abc' 不是数字）")

# 规避写法 1：先判断再转换
text = "abc"
print("先判断：", "是整数文本" if text.strip().lstrip("-").isdigit() else "不是整数文本")
# 规避写法 2：用 try/except 包住（15.3 节的做法，最通用）
try:
    n = int(" 42 ")              # int 会自动忽略首尾空白
    print("转换成功：", n)          # 42
except ValueError:
    n = 0
    print("转换失败，按 0 处理")
try:
    int("3.5")                    # 3.14 的提示语
except ValueError as e:
    print("int('3.5') ->", e)       # invalid literal for int() with base 10: '3.5'

# C++ 对比：
#     int n = std::stoi("abc");    // 抛 std::invalid_argument —— 就是 Python 的 ValueError
#     int m = std::stoi("3.5");    // 返回 3！C++ 静默截断，不报错
#     // 差异：stoi 只解析前缀，int() 要求整串都是数字，所以 int("3.5") 反而报错。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 8】解包数量不符：too many / not enough values to unpack
# ------------------------------------------------------------------------------
# 错误写法（会崩，注释掉）：
#     a, b = [1, 2, 3]   -> ValueError: too many values to unpack (expected 2, got 3)
try:
    a, b = [1, 2, 3]
except ValueError as e:
    print("变量少数据多 ->", e)      # too many values to unpack (expected 2, got 3)
# 错误写法（会崩，注释掉）：
#     a, b, c = [1, 2]   -> ValueError: not enough values to unpack (expected 3, got 2)
try:
    a, b, c = [1, 2]
except ValueError as e:
    print("变量多数据少 ->", e)      # not enough values to unpack (expected 3, got 2)

# 规避 1：数量对齐
a, b, c = [1, 2, 3]
print("数量对齐：", a, b, c)                          # 1 2 3
# 规避 2：用 * 收集剩余（第 9 章）
first, *rest = [1, 2, 3, 4]
print("星号收集：first =", first, " rest =", rest)      # first = 1  rest = [2, 3, 4]
# 规避 3：先检查长度再解包
data = [1, 2]
if len(data) == 3:
    a, b, c = data
else:
    print("长度不对（期望 3，实际 %d），不解包" % len(data))

# 易混：字符串解包同样触发这个 ValueError（str 也是可迭代对象）
#     x, y = "abc"       -> ValueError: too many values to unpack (expected 2, got 3)
print("注意：x, y = 'abc' 也是同一个 ValueError")

# C++ 对比：
#     auto [a, b] = std::pair{1, 2};    // C++17 结构化绑定只支持定长结构
#     // std::vector 长度不定、不能结构化绑定，所以 C++ 没有「解包数量不符」这类错误；
#     // Python 允许对任意可迭代对象解包，于是多出一类 ValueError。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 9】其他常见 ValueError：数学定义域、查找失败、float 解析
# ------------------------------------------------------------------------------
# 错误写法（会崩，注释掉）：math.sqrt(-1)     -> ValueError（3.14 的提示语见下方输出）
try:
    math.sqrt(-1)
except ValueError as e:
    print("sqrt(-1) ->", e)        # expected a nonnegative input, got -1.0
# 错误写法（会崩，注释掉）：
#     letters.remove("z")    -> ValueError: list.remove(x): x not in list
#     float("1.2.3")         -> ValueError: could not convert string to float: '1.2.3'
letters = ["a", "b"]
print("规避：先用 in 判断存在性 ->", "z" in letters)      # False
try:
    float("1.2.3")
except ValueError as e:
    print("float('1.2.3') ->", e)

# C++ 对比：
#     std::sqrt(-1.0);     // 返回 NaN，不报错（可能置 errno）
#     std::find(...)       // 找不到返回 end()，不抛异常
#     // C++ 标准库倾向「返回特殊值/迭代器」，Python 倾向「抛异常」，
#     // 所以这类 ValueError 对应 C++ 里「必须自己判返回值」的代码。

print("=" * 72)
print("15.2.4 IndexError 与 KeyError")
print("=" * 72)

# ------------------------------------------------------------------------------
# 【知识点 10】IndexError：用「序号」取，序号越界
# ------------------------------------------------------------------------------
nums = [10, 20, 30]
word = "abc"
pair = (1, 2)
print("列表：", nums, " 字符串：", word, " 元组：", pair)
# 错误写法（会崩，注释掉）：
#     nums[3]   -> IndexError: list index out of range
#     word[5]   -> IndexError: string index out of range
#     pair[2]   -> IndexError: tuple index out of range
try:
    nums[3]
except IndexError as e:
    print("nums[3] -> IndexError:", e)      # list index out of range
# 字符串、元组同理：word[5] -> string index out of range；pair[2] -> tuple index out of range

# 规避 1：用 len 界定范围
i = 3
print("安全范围：0 <= i < len(nums) ->", nums[i] if 0 <= i < len(nums) else "越界，跳过")
# 规避 2：遍历就用 for / enumerate，不手写下标（第 7 章）
print("for 遍历：", [x * 2 for x in nums])                      # [20, 40, 60]
print("enumerate：", [f"{k}:{v}" for k, v in enumerate(nums)])   # ['0:10', '1:20', '2:30']

# 重要例外：切片越界「不报错」（返回空或截断结果），容易让人误以为下标也安全
print("切片越界 nums[10:20] =", nums[10:20])     # []
print("切片越界 nums[1:100] =", nums[1:100])     # [20, 30]
print("但单下标越界一定报错：nums[10] -> IndexError")

# C++ 对比：
#     std::vector<int> v{10, 20, 30};
#     v[3];        // UB：不检查边界，可能读到垃圾值且「不报错」
#     v.at(3);     // 抛 std::out_of_range —— 带检查的版本（详见知识点 13）

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 11】KeyError：用「键」取，键不存在
# ------------------------------------------------------------------------------
student = {"name": "小明", "age": 18}
print("字典：", student)
# 错误写法（会崩，注释掉）：student["score"]     -> KeyError: 'score'
try:
    student["score"]
except KeyError as e:
    print("KeyError ->", e)                  # 'score'
    print("repr(e) =", repr(e))              # KeyError('score')
    print("取键名 e.args[0] =", e.args[0])    # score
# 特点：print(e) 带引号（str(KeyError) 用的是键的 repr）；键可以是任意可哈希类型。
# 错误写法（会崩，注释掉）：student[0]     -> KeyError: 0    （不是 IndexError！）
try:
    student[0]
except KeyError as e:
    print("student[0] -> KeyError:", e)      # 0

# 规避 1：in 判断（4.5 节）；规避 2：get 带默认值（10.5 节）
print("'score' in student ?", "score" in student)      # False
print("get('score', 0) =", student.get("score", 0))    # 0
# 规避 3：try/except 兜底
try:
    score = student["score"]
except KeyError:
    score = -1
print("try/except 兜底 score =", score)                 # -1

# C++ 对比：
#     std::map<std::string,int> m{{"age", 18}};
#     m["score"];      // 不抛！插入 0 并返回引用 —— C++ 最常见的坑
#     m.at("score");   // 抛 std::out_of_range，才等于 Python 的 student["score"]
#     // 记忆：Python 的 dict[key] 相当于 C++ 的 at()，不是 operator[]。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 12】怎么区分：位置错了还是钥匙错了
# ------------------------------------------------------------------------------
# 一句话：序列靠「位置」取 -> 越界 IndexError；映射靠「名字」取 -> 缺键 KeyError。
print("区分口诀：位置错了找 IndexError，钥匙错了找 KeyError")
print("  list / tuple / str 用 0,1,2… 取 -> 越界 IndexError")
print("  dict 用键取                      -> 缺键 KeyError（写成 d[0] 也是 KeyError）")


# 不确定会抛哪个时，用元组一次捕获两种（15.3.3 节详讲）
def safe_lookup(container, key):
    try:
        return container[key]
    except (IndexError, KeyError) as e:
        return f"取不到：{type(e).__name__}: {e}"


print(safe_lookup(nums, 5))              # 取不到：IndexError: list index out of range
print(safe_lookup(student, "score"))     # 取不到：KeyError: 'score'
print(safe_lookup(nums, 1))              # 20

# C++ 对比：
#     v.at(5);            // std::out_of_range
#     m.at("score");      // std::out_of_range —— C++ 里两者是同一个异常类型
#     // Python 拆成两个类型：好处是一眼看出「位置错还是键错」，
#     // 坏处是写 except 可能漏一个，所以常用元组一起捕获。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 13】为什么 C++ 的越界不报错，而 Python 一定抛异常
# ------------------------------------------------------------------------------
# C++ 的取向：不为「你没要求的检查」付出代价。
#     v[3]    只做「指针 + 偏移」，无边界判断 -> 越界是未定义行为（UB）
#     v.at(3) 显式要求检查，才抛异常 -> 有额外开销
# UB 的三种典型表现：
#     1) 读到相邻内存垃圾值，程序「看起来正常」；
#     2) SIGSEGV 直接崩，没有 catch 的机会；3) 被编译器「假设不会越界」优化掉。
# Python 的取向：宁可慢，也要给出确定的错误——每次下标访问都做边界检查。
# 实用结论：C++ 的越界 bug 可能潜伏很久（靠 ASan / .at() 才发现）；
#           Python 的越界通常立刻 IndexError，反而更容易定位。
print("结论：C++ 的 operator[] 越界是 UB（可能悄悄错），Python 的 [] 越界必抛 IndexError")
print("注意：Python 的例外是「切片越界不报错」，别因此以为下标也安全")

# C++ 对比：
#     int a[3] = {1, 2, 3};
#     int x = a[3];      // UB：甚至可能被编译器优化成任意值
#     // Python 等价写法立刻给出确定答案：a[3] -> IndexError: list index out of range

print("=" * 72)
print("本节小结")
print("=" * 72)
print("1. NameError：名字不存在（未定义 / 拼错 / 作用域外 / del 后使用），C++ 里同类问题编译期就报错；")
print("2. TypeError：类型不匹配、参数个数不对、对象不可调用，本质都是「没资格做这件事」；")
print("3. ValueError：类型对但值非法，如 int('abc')、解包数量不符、sqrt 负数、float 解析失败；")
print("4. IndexError：序列下标越界；KeyError：字典缺键；C++ 里两者都归为 std::out_of_range；")
print("5. 区分口诀：位置错了 IndexError，钥匙错了 KeyError；")
print("6. C++ 的 operator[] 越界是 UB（不报错），Python 的 [] 越界必抛异常，这是安全检查的代价；")
print("7. 例外：Python 切片越界不报错（返回空或截断结果），不要因此以为下标也安全；")
print("8. 规避手段：先定义再使用、显式转类型、给默认值、用 get / in / len 预判，必要时 try/except。")
