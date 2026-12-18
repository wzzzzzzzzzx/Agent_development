# -*- coding: utf-8 -*-
"""
================================================================================
第 15 章 异常处理与基础调试
15.1 错误与异常基础
================================================================================
本节包含：
    15.1.1 语法错误
    15.1.2 运行时异常
    15.1.3 逻辑错误

语法边界说明：
    本节的主角是「认识错误」，还不到「处理错误」。为了让一个文件既能展示崩溃现场
    又能顺利跑完，这里用 try/except 把错误「截住再看一眼」——这属于 15.3 节的语法，
    在本章范围内是允许的，但本节不对它做讲解。
    真正会终止程序的行一律注释掉，并在注释里写清异常全名与原因。
    「语法错误」无法直接写在文件里（文件本身就编译不过），所以用内置函数
    compile() 在运行期把一段错误源码「送进编译器」，观察它抛出的 SyntaxError。
    自定义异常类需要 class（第 16 章），本章一律只用内置异常。
================================================================================
"""

print("=" * 72)
print("15.1.1 语法错误")
print("=" * 72)

# ------------------------------------------------------------------------------
# 【知识点 1】SyntaxError 发生在「解析阶段」，此时一行代码都还没执行
# ------------------------------------------------------------------------------
# Python 跑一个文件分两步：
#     第 1 步 编译（parse）：把源码翻译成字节码；语法错误在这里就暴露；
#     第 2 步 执行：从上到下逐行跑。
# 语法错误属于第 1 步失败，所以「文件里第一行的 print 也不会输出」。
#
# 验证方法：用 compile() 手动做第 1 步，错误就会被抛出来（这样不会弄崩本文件）。
bad_source_1 = "value = (1 + 2\n"        # 括号没闭合

try:
    compile(bad_source_1, "<演示源码>", "exec")
except SyntaxError as e:
    print("异常类型：", type(e).__name__)          # SyntaxError
    print("异常信息：", e.msg)                      # '(' was never closed
    print("出错行号：", e.lineno)                   # 1
    print("出错列号：", e.offset)                   # 9

# 注意：e.msg 只有「一句话」，不含文件名/行号；
# 终端里看到的完整报错是「文件名 + 行 + 箭头 + 类型: msg」拼出来的，形状如下：
print('  File "<演示源码>", line 1')
print("    value = (1 + 2")
print("            ^")
print("  SyntaxError: '(' was never closed")

# C++ 对比：
#     int main() { int x = (1 + 2; }    // C++ 编译失败：expected ')'
#     // 两者都在「翻译阶段」失败，区别是：
#     //   C++ 由编译器在 g++/clang++ 阶段报错，产物（可执行文件）根本不会生成；
#     //   Python 由解释器在 import/启动时先做一次 parse，同样一行都不执行。
#     // 所以「语法错误 = 程序没启动」这件事，两种语言是一致的。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 2】IndentationError 是 SyntaxError 的子类：缩进也算语法
# ------------------------------------------------------------------------------
# Python 用缩进表示代码块，所以「该缩进没缩进」是语法错误，不是运行时错误。
bad_source_2 = "if True:\nprint(1)\n"     # if 后面没有缩进的语句块

try:
    compile(bad_source_2, "<演示源码>", "exec")
except SyntaxError as e:                  # 注意：这里写 SyntaxError 也能抓到
    print("异常类型：", type(e).__name__)          # IndentationError
    print("异常信息：", e.msg)
    # expected an indented block after 'if' statement on line 1
    print("出错行号：", e.lineno)                   # 2
    print("它算不算 SyntaxError？", isinstance(e, SyntaxError))   # True

# 结论：捕获时写 except SyntaxError 就能同时抓住 IndentationError / TabError，
#       因为继承关系是 IndentationError -> SyntaxError -> Exception。

# C++ 对比：
#     // C++ 用花括号划分代码块，缩进纯属排版，写成一整行也能编译：
#     if (true) { std::cout << 1; }
#     // Python 的缩进是语法的一部分，这是两门语言最直观的差异之一。
#     // C++ 里对应「花括号漏了」的编译错误，Python 里表现为 IndentationError。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 3】语法错误的报错信息三要素：类型 + 位置 + 一句话原因
# ------------------------------------------------------------------------------
# 读语法报错的正确顺序：
#     1) 最下面一行：异常类型 + 原因（SyntaxError: invalid syntax）
#     2) 上面的 File "...", line N：出错位置
#     3) 再上面一行和 ^：具体哪一列有问题（^ 指向的位置才是关键）
# 常见坑：Python 报的行号有时是「发现问题的行」，不是「真正写错的行」，
#         比如少了右括号时，报错点可能落在下一行的开头。
bad_source_3 = "x = \n"                   # 赋值号右边什么都没有

try:
    compile(bad_source_3, "<演示源码>", "exec")
except SyntaxError as e:
    print("异常信息：", e.msg)              # invalid syntax
    print("出错行号：", e.lineno)           # 1
    print("出错列号：", e.offset)           # 5（= x = 后面那个位置）

# 另一个经典：Python 3 的 print 必须带括号（Python 2 的写法已经不允许）
try:
    compile("print 'hi'\n", "<演示源码>", "exec")
except SyntaxError as e:
    print("异常信息：", e.msg)
    # Missing parentheses in call to 'print'. Did you mean print(...)?

# C++ 对比：
#     std::cout << x    // 少了分号：g++ 报 "expected ';' before ..."
#     // 两者都会给出「行号 + 列号 + 期望什么」，读法完全一样：
#     // 先看最后一行的原因，再回到行号看代码。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 4】语法错误 vs 运行时错误：一句话区分「没开始跑」和「跑到这儿才炸」
# ------------------------------------------------------------------------------
# 语法错误：整个文件都没法执行，包括出错行之前的 print。
#           下面这段源码如果真存成 .py 文件，运行结果是「什么都没有，直接报错」。
syntax_demo_source = 'print("A 行")\nprint("B 行")\nvalue = (1 + 2\n'
try:
    compile(syntax_demo_source, "<演示源码>", "exec")
except SyntaxError as e:
    print("语法错误版：一个 print 都没输出，只拿到", type(e).__name__, "->", e.msg)

# 运行时错误：前面的行照常执行，跑到出错那行才中断。
runtime_demo_source = (
    'print("A 行已输出")\n'
    'print("B 行已输出")\n'
    'result = 10 / 0\n'
    'print("C 行永远不会输出")\n'
)
try:
    exec(runtime_demo_source)
except ZeroDivisionError as e:
    print("运行时错误版：A、B 都输出了，C 没输出，异常是", type(e).__name__, "->", e)

# C++ 对比：
#     // C++ 同样区分：编译错误（编译器拒绝）vs 运行时错误（程序跑起来才炸）。
#     // 差异在于 C++ 的「运行时错误」默认不是异常，而是 UB / 信号：
#     //   int a = 1 / 0;      // 整数除零：UB，多数平台直接 SIGFPE 崩掉，没有 catch 机会
#     //   int b; b / 0;       // 同理，甚至编译器可能直接优化掉这段
#     // Python 把除零变成了普通异常，能被 try/except 接住，见 15.1.2。

print("=" * 72)
print("15.1.2 运行时异常")
print("=" * 72)

# ------------------------------------------------------------------------------
# 【知识点 5】ZeroDivisionError：除以零
# ------------------------------------------------------------------------------
# 错误写法（会崩，注释掉）：
#     average = 100 / 0
#     # ZeroDivisionError: division by zero
try:
    average = 100 / 0
except ZeroDivisionError as e:
    print("捕获到：", type(e).__name__, "->", e)     # ZeroDivisionError -> division by zero

# 规避写法：先判断除数，给出业务上说得通的结果
total, count = 100, 0
average = total / count if count != 0 else 0
print("规避写法（先判断）average =", average)        # 0

# 整数除法 // 和取模 % 同样会抛这个异常：
#     1 // 0        # ZeroDivisionError: integer division or modulo by zero
#     1 % 0         # 同上
print("注意：// 和 % 除零也抛 ZeroDivisionError（信息里带 integer division or modulo）")

# C++ 对比：
#     int a = 100 / 0;              // UB：不是异常，是「未定义行为」，可能 SIGFPE 直接杀进程
#     double b = 100.0 / 0.0;       // IEEE 754：得到 inf，不报错
#     // Python 的整数/浮点除零统一抛 ZeroDivisionError，可捕获。
#     // 这是「Python 用异常表达错误、C++ 用 UB 或 IEEE 特殊值」的典型对照。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 6】IndexError：序列下标越界
# ------------------------------------------------------------------------------
nums = [10, 20, 30]
print("列表：", nums, "长度：", len(nums))         # [10, 20, 30] 长度： 3

# 错误写法（会崩，注释掉）：
#     print(nums[3])
#     # IndexError: list index out of range
try:
    print(nums[3])
except IndexError as e:
    print("捕获到：", type(e).__name__, "->", e)     # IndexError -> list index out of range

# 规避写法 1：先判断下标范围
index = 3
if 0 <= index < len(nums):
    print("安全访问：", nums[index])
else:
    print("下标", index, "越界，忽略")

# 规避写法 2（第 12 章函数 + 默认值）：取不到就给默认值
def safe_get(data, i, default=None):
    return data[i] if 0 <= i < len(data) else default
print("safe_get(nums, 3) =", safe_get(nums, 3))     # None
print("safe_get(nums, 1) =", safe_get(nums, 1))     # 20

# 负下标是合法的（Python 特色）：-1 表示最后一个
print("nums[-1] =", nums[-1])                       # 30
print("越界的负下标 -4 也是 IndexError（注释掉）：nums[-4]")

# C++ 对比：
#     std::vector<int> v{10, 20, 30};
#     v[3];        // UB！不检查边界，可能读到垃圾值，也可能看起来「正常」
#     v.at(3);     // 抛 std::out_of_range，这是 C++ 里唯一带检查的版本
#     // 关键差异：C++ 的 operator[] 越界是 UB（不报错），Python 一定抛 IndexError。
#     // 所以 Python 的「崩溃」其实是「被检查出来了」，比 C++ 静默读脏数据安全。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 7】KeyError：字典里没有这个键
# ------------------------------------------------------------------------------
student = {"name": "小明", "age": 18}
print("字典：", student)

# 错误写法（会崩，注释掉）：
#     print(student["score"])
#     # KeyError: 'score'
try:
    print(student["score"])
except KeyError as e:
    print("捕获到：", type(e).__name__, "->", e)     # KeyError -> 'score'
    print("注意 KeyError 打印时自带引号：", repr(e))

# 规避写法 1：先判断 in（4.5 节）
if "score" in student:
    print("有 score：", student["score"])
else:
    print("没有 score 键，按 0 处理")

# 规避写法 2：get 带默认值（10.5 节）
print("get('score', 0) =", student.get("score", 0))   # 0
print("get('name', '未知') =", student.get("name", "未知"))   # 小明

# 规避写法 3：setdefault 顺手写入默认值（会真的修改字典）
print("setdefault('score', 0) =", student.setdefault("score", 0))   # 0
print("字典现在是：", student)      # {'name': '小明', 'age': 18, 'score': 0}

# C++ 对比：
#     std::map<std::string, int> m{{"age", 18}};
#     m["score"];              // 不报错！operator[] 会「插入一个默认值 0」并返回引用
#     m.at("score");           // 抛 std::out_of_range，这才是「安全查询」
#     m.find("score") == m.end()   // C++ 的惯用写法：先找，再取值
#     // 差异：C++ 的 map[key] 是「读不到就创建」，Python 的 dict[key] 是「读不到就抛」。
#     // 所以 Python 更接近 C++ 的 at()；要模拟 map[key] 的行为用 setdefault / defaultdict。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 8】异常对象与类型：异常也是对象（这是 Python 与 C++ 最大不同之一）
# ------------------------------------------------------------------------------
# 一个异常实例上能问出的东西：
try:
    value = int("abc")
except ValueError as e:
    print("type(e)          :", type(e))                 # <class 'ValueError'>
    print("type(e).__name__:", type(e).__name__)         # ValueError
    print("str(e)           :", str(e))                  # invalid literal for int() with base 10: 'abc'
    print("repr(e)          :", repr(e))                 # ValueError("invalid literal ...")
    print("e.args           :", e.args)                  # ('invalid literal ...',)
    print("e.args[0]        :", e.args[0])               # 与 str(e) 相同（单参数时）
    err = e                  # 想留到块外继续用，就先赋给别的变量

# 注意一个 Python 特有的坑：as 后面的名字在 except 块结束时会自动被删除，
# 块外再用 e 会 NameError：name 'e' is not defined（想让异常对象活久一点，如上赋值）
# 类型判断：用 isinstance，不要写 type(err) == ValueError（那样抓不到子类）
print("是 ValueError 吗：", isinstance(err, ValueError))   # True
print("是 Exception 吗 ：", isinstance(err, Exception))    # True

# 继承链（MRO）：异常类是有层级的，捕获父类就抓住所有子类
print("ValueError 的继承链：", [c.__name__ for c in type(err).__mro__])
# ['ValueError', 'Exception', 'BaseException', 'object']

try:
    x = 1 / 0
except ZeroDivisionError as e2:
    print("ZeroDivisionError 的继承链：", [c.__name__ for c in type(e2).__mro__])
    # ['ZeroDivisionError', 'ArithmeticError', 'Exception', 'BaseException', 'object']

# 关键：ZeroDivisionError 的父类是 ArithmeticError，
#       所以 except ArithmeticError 也能抓到它——「捕获父类 = 捕获所有子类」。

# C++ 对比：
#     try { throw std::out_of_range("bad"); }
#     catch (const std::exception& e) { std::cout << e.what(); }
#     // 相似：都是类层级 + 按父类捕获。
#     // 差异：
#     //   1) C++ 的异常对象可以是任意类型（int、指针），Python 必须是 BaseException 的子类实例；
#     //   2) C++ 用 catch(const T&) 按「静态类型」匹配，Python 用 as e 拿到对象后是动态类型；
#     //   3) C++ 的 e.what() 是固定字符串，Python 的 e.args 是元组，可以有多个参数；
#     //   4) Python 的异常类能直接被 print，C++ 的 std::exception 不能。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 9】异常会沿着调用链向上「冒泡」，直到有人接住
# ------------------------------------------------------------------------------
# 三层函数：最里层出错，中间层不处理，最外层处理。
def level_3():
    print("  level_3 开始")
    return 1 / 0            # 这里出事
    print("  level_3 不会执行到这里")   # 不会执行


def level_2():
    print("  level_2 开始")
    return level_3()        # 不处理，直接向上传
    print("  level_2 不会执行到这里")


def level_1():
    print("  level_1 开始")
    return level_2()


print("调用 level_1()：")
try:
    level_1()
except ZeroDivisionError as e:
    print("最外层接住了：", type(e).__name__, "->", e)

# 观察点：三个函数的「后续代码」全都没执行，控制权直接跳到 except。
# 这个「一层层退栈找 except」的过程，C++ 里叫栈展开（stack unwinding）。

# C++ 对比：
#     int level_3() { return 1 / 0; }        // 整数除零是 UB，不是异常，栈展开不会发生
#     // 换成 throw 才等价：
#     void level_3() { throw std::runtime_error("division by zero"); }
#     void level_2() { level_3(); }
#     void level_1() { level_2(); }
#     try { level_1(); } catch (const std::exception& e) { ... }
#     // 同样是「逐层退栈 + 析构局部对象」。Python 这边没有析构，
#     // 靠 with 语句（14.4 节）保证资源释放，见 15.3.2 的 finally。

print("=" * 72)
print("15.1.3 逻辑错误")
print("=" * 72)

# ------------------------------------------------------------------------------
# 【知识点 10】逻辑错误：语法对、跑得通、结果是错的
# ------------------------------------------------------------------------------
# 需求：求平均值。
def average_buggy(nums):
    """错误版：求和之后忘了除以个数。"""
    return sum(nums)                 # 少了一步 / len(nums)


def average_right(nums):
    """正确版。"""
    return sum(nums) / len(nums)


scores = [80, 90, 100]
print("数据：", scores)
print("错误版结果：", average_buggy(scores))      # 270
print("正确版结果：", average_right(scores))      # 90.0
print("错误版有没有报错？没有，它「顺利」返回了 270")

# 关键认知：程序不会为逻辑错误报警。
#     它不抛异常、不打印警告，只是安静地给你一个错误答案——这比崩溃更危险。

# C++ 对比：
#     int averageBuggy(const std::vector<int>& v) {
#         int s = 0; for (int x : v) s += x; return s;   // 同样「编译通过、结果错」
#     }
#     // 逻辑错误与语言无关，编译器/解释器都管不了，只能靠测试发现。
#     // C++ 的 -Wall -Wextra、Python 的静态检查工具，也只能抓「可疑」，抓不到「业务错」。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 11】逻辑错误只能靠「测试 + 调试」发现（15.5 节展开）
# ------------------------------------------------------------------------------
# 手段 1：拿已知答案对照（手算 / 另一份实现）
print("对照法：错误版", average_buggy(scores), "vs 手算 90.0")

# 手段 2：测边界值——空列表会让正确版也炸（这是另一个议题，见 15.4 的 assert）
#     average_right([])      # ZeroDivisionError: division by zero
# 说明「平均值」这个函数其实需要两个约束：非空、元素是数字。
print("边界：空列表时正确版也会 ZeroDivisionError，属于输入没校验（15.4 节）")

# 手段 3：顺着数据流打印中间结果（15.5.1 节会用 f-string 的 {var=} 语法）
def average_debug(nums):
    total = sum(nums)
    print("    [debug] total =", total, " len =", len(nums))
    return total / len(nums) if nums else 0
print("带调试输出的正确版：", average_debug(scores))    # 90.0

# 手段 4：用断言把「我以为必然成立」的条件写下来（15.4.3 节）
#     assert 0 < average_buggy(scores) <= 100, "平均分应该在 0~100 之间"
#     # AssertionError: 平均分应该在 0~100 之间
# 这正是逻辑错误被「主动」发现的方式：把预期写成可以自动验证的条件。

# C++ 对比：
#     assert(0 < avg && avg <= 100 && "平均分越界");
#     // C++ 的 assert 来自 <cassert>，Python 的 assert 是语句而不是宏；
#     // 两者都在 Release / -O 下被去掉，所以都不能用来校验用户输入。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 12】三类错误一张对照表
# ------------------------------------------------------------------------------
# 三类错误速查：
#     语法错误 SyntaxError —— 阶段：解析（文件启动前）；能跑吗：不能，一行都不执行
#                             发现者：解释器；怎么修：看行号 + ^ 指的位置
#     运行时错误 Exception —— 阶段：执行到该行；能跑吗：跑到那行为止，前面的结果都在
#                             发现者：解释器抛异常，没人捕获就打印 traceback 并退出
#                             怎么修：判断前置条件，或用 try/except（15.3 节）
#     逻辑错误             —— 阶段：任何阶段都可能；能跑吗：能，从头跑到尾
#                             发现者：只有人（测试、对照、断言）；怎么修：调试（15.5 节）

print("对比演示：同一句「求平均」的三种坏法")
print("  1) 语法错：print(平均 值)          -> 整份文件不启动")
print("  2) 运行时错：sum([])/len([])      -> ZeroDivisionError，能捕获")
print("  3) 逻辑错：sum(nums)              -> 返回 270，静悄悄错")

# C++ 对比：
#     // 用 C++ 的话说：
#     //   语法错误   -> 编译不过，没有可执行文件；
#     //   运行时错误 -> 抛异常 / UB / 返回错误码，取决于你怎么写；
#     //   逻辑错误   -> 编译过、跑得通、答案错，只能靠单测。
#     // 三者的分界线与 Python 完全一致。

print("=" * 72)
print("本节小结")
print("=" * 72)
print("1. 语法错误（SyntaxError）发生在解析阶段，整份文件一行都不会执行；")
print("2. IndentationError 是 SyntaxError 的子类，缩进在 Python 里是语法而非排版；")
print("3. 运行时异常发生在「执行到该行」时，之前的语句已经生效，异常会沿调用链向上冒泡；")
print("4. 常见运行时异常：ZeroDivisionError / IndexError / KeyError / TypeError / ValueError；")
print("5. Python 的异常都是对象，能用 as e 拿到，观察 type(e)、str(e)、repr(e)、e.args；")
print("6. 异常有继承链（如 ZeroDivisionError -> ArithmeticError -> Exception），捕获父类即捕获子类；")
print("7. C++ 的越界 operator[] 是 UB（不报错），Python 一定抛 IndexError；")
print("8. 逻辑错误语法和运行都正常，只是结果错，只能靠测试、对照、断言与调试发现。")
