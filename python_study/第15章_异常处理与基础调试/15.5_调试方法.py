# -*- coding: utf-8 -*-
"""
================================================================================
第 15 章 异常处理与基础调试
15.5 调试方法
================================================================================
本节包含：
    15.5.1 打印调试
    15.5.2 断点调试
    15.5.3 Traceback 阅读

语法边界说明：
    本节只讲「怎么找 bug」，不引入新语法：用到的 print、f-string、函数、递归调用
    都是前面章节学过的内容，外加标准库 traceback（第 13 章的标准库入门已涉及模块概念）。
    breakpoint() 会真的暂停程序并等待键盘输入，因此本节所有 breakpoint() 调用都注释掉，
    pdb 的交互命令只写在注释里演示。
    自定义异常类需要 class（第 16 章），本节不涉及。
================================================================================
"""

import traceback

print("=" * 72)
print("15.5.1 打印调试")
print("=" * 72)

# ------------------------------------------------------------------------------
# 【知识点 1】print 变量与类型：最原始、也最常用的调试手段
# ------------------------------------------------------------------------------
# 规则：打印时「值和类型」一起打。很多 bug 是类型问题（str 和 int、None 混进来）。
def add_tax(price, rate):
    print("  [debug] price =", price, " type =", type(price).__name__)
    print("  [debug] rate  =", rate, " type =", type(rate).__name__)
    return price * (1 + rate)


print("调用 add_tax(100, 0.13)：")
print("  结果 =", add_tax(100, 0.13))          # 112.99999999999999（浮点误差，不是 bug）

# 上一次「看起来莫名其妙」的失败，打印后就一清二楚了：
print("调用 add_tax(100, '0.13')：")
try:
    add_tax(100, "0.13")
except TypeError as e:
    print("  报错：", e)
    # 从 debug 行能立刻看出 rate 是 str，问题在「调用方传错类型」

# 调试完记得删掉（或用下面的 {var=} 写法更省事）：
#     临时 print 忘记删 -> 正式输出里混入调试信息，是很常见的「事故」。

# C++ 对比：
#     std::cout << "price = " << price << " rate = " << rate << std::endl;
#     // 传统 C++ 还有个坑：类型打印「不告诉你类型」，
#     //   int x = 'A'; std::cout << x;  // 打印 65，看不出是 char 转来的
#     // Python 的 type(x).__name__ 能一眼看出，这是动态语言调试时的必备手段。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 2】f-string 的 {var=} 调试语法：自动输出「名字 = 值」
# ------------------------------------------------------------------------------
# Python 3.8+ 的特性：f"{表达式=}" 会把「表达式源码 + 结果」一起打印出来。
price, count, rate = 100, 3, 0.13
print(f"{price=} {count=} {rate=}")                 # price=100 count=3 rate=0.13
print(f"{price * count=}")                          # price * count=300
print(f"{price * count * (1 - rate)=}")             # price * count * (1 - rate)=261.0

# 对比一下旧写法（名字要手写两次，容易改错）：
print("旧写法：price =", price, " count =", count)
# {var=} 的好处：想临时看某个变量，直接把它塞进 f-string，不用改 print 结构。
print(f"{type(price).__name__=}")                   # type(price).__name__='int'

# 常见用法：在长表达式里「打断点」式打印
total = price * count
print(f"调试点 1：{total=}")                        # 调试点 1：total=300
total = total * (1 - rate)
print(f"调试点 2：{total=}")                        # 调试点 2：total=261.0

# C++ 对比：
#     // C++ 没有等价语法，只能手写两遍：
#     std::cout << "total = " << total << "\n";
#     // C++20 的 std::format 支持 "{}={}" 但名字仍需手写；
#     // Python 的 {var=} 是「源码即输出」，写错了不会出现「名字和值不一致」。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 3】在关键分支的前后打印：入口、出口、每个分支
# ------------------------------------------------------------------------------
# 一个函数只需要三处打印：进入时（参数）、分支时（走了哪条）、返回时（结果）。
def grade(score):
    print(f"  [enter] grade({score=})")
    if score >= 90:
        print("  [branch] A 分支")
        result = "A"
    elif score >= 60:
        print("  [branch] B 分支")
        result = "B"
    else:
        print("  [branch] C 分支")
        result = "C"
    print(f"  [exit] {result=}")
    return result


print("调用 grade(85)：")
print("  返回：", grade(85))
# 从 [enter]/[branch]/[exit] 三行就能还原「函数里到底发生了什么」。

# 分支打印的价值：能看到「你以为会走 A，实际走了 B」这类问题。
print("调用 grade(59)：")
grade(59)

# C++ 对比：
#     // 做法完全相同；C++ 项目里更常见的是日志宏：
#     #define LOG(x) std::cerr << __FILE__ << ":" << __LINE__ << " " << x << "\n"
#     // Python 里更常用 f-string 直接拼，或者用 logging（15.6.3 节）。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 4】定位「哪一步开始不对」：逐段打印，找第一个错误值
# ------------------------------------------------------------------------------
# 核心方法：不猜原因，只看数据。从输入开始，一步步打印中间结果，
#           第一个「和你预期不一致」的地方就是 bug 的位置。
def total_price(price, count, discount):
    # 本意：price * count * (1 - discount)
    return price * count - discount        # 这里写错了（应该是乘法）


print("带调试的版本：")
def total_price_debug(price, count, discount):
    print(f"  step1 输入：{price=} {count=} {discount=}")
    subtotal = price * count
    print(f"  step2 小计：{subtotal=}")                  # 预期 300
    discount_amount = subtotal * discount
    print(f"  step3 折扣额：{discount_amount=}")        # 预期 39.0
    final = subtotal - discount_amount
    print(f"  step4 应付：{final=}")                    # 预期 261.0
    return final


expect = 100 * 3 * (1 - 0.13)
print("期望值：", expect)                                # 261.0
print("错误版结果：", total_price(100, 3, 0.13))         # 299.87（明显不对）
print("调试版结果：", total_price_debug(100, 3, 0.13))   # 261.0

# 对比两个版本的行为，就能确定「错误版少算了乘法」。
# 二分法加速：如果中间有 10 步，先打印第 5 步——对就查后半段，错就查前半段。
print("技巧：步骤多时用二分法，只打印中间那一步，缩小一半范围")

# C++ 对比：
#     // 同样是「逐段 cerr 打印」；C++ 开发者还会用调试器 watch 表达式，
#     // 但本质方法一样：观察第一个偏离预期的中间值。语言无关的通用技巧。

print("=" * 72)
print("15.5.2 断点调试")
print("=" * 72)

# ------------------------------------------------------------------------------
# 【知识点 5】breakpoint()：让程序停在你指定的那一行
# ------------------------------------------------------------------------------
# breakpoint() 是 Python 3.7+ 的内置函数，执行到它时程序会「暂停」并进入 pdb 交互，
# 你可以查看当时的变量、单步执行、继续运行。
#
# 注意：它会阻塞程序等待键盘输入，所以在教学/自动化脚本里必须注释掉。
def calculate(values):
    total = 0
    for v in values:
        # breakpoint()        # 取消注释：程序会停在这里等你输入命令
        total += v
    return total


print("calculate([1, 2, 3]) =", calculate([1, 2, 3]))     # 6
print("上面这行能跑通，是因为 breakpoint() 被注释掉了（否则会一直等输入）")

# 临时插入 breakpoint() 的典型场景：
#     1) 不知道为什么走到了这个分支 -> 在这里停一下，看看变量；
#     2) 想单步观察循环第 3 轮的状态 -> 停在循环里，用 p 命令看；
#     3) 报错信息看不出原因 -> 停在报错前一行，逐句执行。

# C++ 对比：
#     gdb ./a.out
#     (gdb) break main.cpp:12       # 在文件第 12 行下断点
#     (gdb) run
#     (gdb) print total             # 看变量
#     (gdb) next                    # 单步
#     // Python 的 breakpoint() 相当于「在源码里写死的断点」，
#     // 好处是不用记 gdb 命令，坏处是改代码才能加断点（IDE 断点则两全，见知识点 7）。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 6】pdb 常用命令：只在注释里演示（不要真的进入交互）
# ------------------------------------------------------------------------------
# 进入 pdb 后（命令行会变成 (Pdb)），常用命令：
#     l        list：显示当前行周围的源码
#     n        next：执行下一行（不进入函数内部）
#     s        step：执行下一行（遇到函数调用会进入函数内部）
#     c        continue：继续运行，直到下一个断点或结束
#     p 表达式  print：打印表达式的值，例如 p total、p len(values)
#     pp 表达式        美化打印（适合字典/列表）
#     q        quit：退出调试并终止程序
#     b 行号   break：在指定行再加一个断点
#     w        where：显示当前调用栈（哪一层函数调到这里）
#     up/down  ：在调用栈帧之间切换
#
# 一次典型的调试会话（纯文字演示，不要照抄执行）：
#     > calculate([1, 2, 3])          # 程序停在 breakpoint() 那一行
#     (Pdb) p v                       # -> 1
#     (Pdb) n                         # 执行 total += v
#     (Pdb) p total                   # -> 1
#     (Pdb) c                         # 继续跑完
#
# 记忆要点：n 是「下一步」，s 是「钻进去」，c 是「放它走」，q 是「不看了」。
print("pdb 命令：l 看源码 / n 下一步 / s 钻进函数 / c 继续 / p 打印 / q 退出")

# C++ 对比：
#     // gdb 的对位命令：list / next / step / continue / print / quit
#     // 名字几乎一样，因为它们都源自同一套调试器传统。
#     // 差异：gdb 需要编译时加 -g，Python 因为有字节码行号表，天然就能对应到源码行。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 7】IDE 断点与条件断点：不用改代码的调试方式
# ------------------------------------------------------------------------------
# 编辑器里点行号左边的空白处就能加断点，运行时程序会停在那里（不需要 breakpoint()）。
# VS Code 的常用功能（PyCharm 类似）：
#     1) 红色圆点断点：点行号左侧；
#     2) 条件断点：右键断点 -> 编辑条件，填 v == 3 或 i > 100，只有条件成立才停；
#     3) 日志断点（logpoint）：不暂停，只打印一条消息，等价于「不用改代码的 print」；
#     4) 变量面板 / 监视（watch）：实时看变量值；
#     5) 调试控制栏：继续、单步跳过（F10）、单步进入（F11）、跳出。
#
# 条件断点的价值：循环 10000 次，你只想知道第 9000 次发生了什么——
#                 没有条件断点就只能加 if + print 再跑一遍。
print("IDE 断点：行号左侧点击；右键可设条件断点（如 v == 3）或日志断点")
print("好处：不用改代码、不用记得删调试语句")

# C++ 对比：
#     // gdb: break main.cpp:12 if i == 9000     // 条件断点
#     // IDE 里对应「右键 -> 条件」。
#     // Python 的「日志断点」是 VS Code 特有便利，C++ 里得靠 printf 或者 tracepoint。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 8】打印调试 vs 断点调试：怎么选
# ------------------------------------------------------------------------------
# 打印调试适合：
#     - 问题发生在「很久之后」或「偶发」，需要留下历史轨迹；
#     - 程序是批处理/后台任务，没有交互环境；
#     - 只想快速确认「有没有走到这里」。
# 断点调试适合：
#     - 需要反复观察多个变量的中间状态；
#     - 想沿着调用链钻进钻出；
#     - 条件难复现但可以精确设置（第 9000 次循环）。
print("选择原则：需要「历史轨迹」用打印，需要「反复观察」用断点")
print("补充：生产环境两个都别用，用日志（15.6.3 节）")

# C++ 对比：
#     // 结论完全一致：printf 调试适合长流程留痕，gdb 适合交互式排查；
#     // 生产环境用日志库（spdlog 等）。这是跨语言的通用工程经验。

print("=" * 72)
print("15.5.3 Traceback 阅读")
print("=" * 72)

# ------------------------------------------------------------------------------
# 【知识点 9】traceback 的结构：从下往上读
# ------------------------------------------------------------------------------
# 未捕获异常时，Python 打印的整段内容叫 traceback（栈回溯），结构是：
#     Traceback (most recent call last):     <- 固定开头
#       File "文件", line 行号, in 函数名      <- 一帧（一层调用）
#         源码那一行
#       File "文件", line 行号, in 函数名      <- 下一帧……
#     ZeroDivisionError: division by zero     <- 最后一行：异常类型 + 信息
#
# 读法与直觉相反：**最下面才是「出错的地方」，最上面是「程序入口」**。
def level_three(x):
    return 10 / x                        # 真正的出错行


def level_two(x):
    return level_three(x)


def level_one(x):
    return level_two(x)


try:
    level_one(0)
except ZeroDivisionError:
    text = traceback.format_exc()        # 把 traceback 变成字符串，方便观察
    print("捕获到的 traceback（共 %d 行）：" % len(text.strip().splitlines()))
    print(text)

# 观察点：
#     1) 最上面 File ... in <module>：脚本入口那一层；
#     2) 中间三层 level_one -> level_two -> level_three：调用链；
#     3) 最下面 ZeroDivisionError: division by zero：真正的错误。

# C++ 对比：
#     // C++ 崩溃时的 backtrace 顺序恰好相反：最上面（#0）是出错的位置！
#     //   #0  0x... in levelThree(x=0) at main.cpp:12
#     //   #1  0x... in levelTwo(x=0) at main.cpp:15
#     // Python 的「Last call last」意思是「最近一次调用在最后」，
#     // 所以两者方向相反，别按 C++ 的习惯从上往下读 Python 的 traceback。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 10】最后一行的价值：异常类型告诉「哪一类问题」，信息告诉「具体哪个值」
# ------------------------------------------------------------------------------
# 最后一行格式：异常类型: 信息
#     类型   -> 决定「往哪个方向查」（KeyError 查键、TypeError 查类型、IndexError 查下标）
#     信息   -> 常常直接告诉你「哪个值」出了问题
print("最后一行的典型样子：")
try:
    int("abc")
except ValueError as e:
    print("  ValueError: ", e)          # invalid literal for int() with base 10: 'abc'
try:
    {"a": 1}["b"]
except KeyError as e:
    print("  KeyError:   ", e)          # 'b'
try:
    [1, 2][5]
except IndexError as e:
    print("  IndexError: ", e)          # list index out of range
try:
    "a" + 1
except TypeError as e:
    print("  TypeError:  ", e)          # can only concatenate str (not "int") to str

# 读最后一行时问自己两个问题：
#     1) 这个类型是「谁的问题」？（我传错了？数据脏？还是库的用法不对？）
#     2) 信息里说的是哪个值/哪个键/哪个下标？

# C++ 对比：
#     // C++ 未捕获异常时通常只打印：terminate called after throwing an instance of
#     //   'std::out_of_range'  what():  vector::_M_range_check: __n (which is 5) ...
#     // 或者干脆什么都不打印（UB / 段错误）。所以 Python 的错误信息通常更完整，
#     // 但也更长，需要「只读最后一行 + 关键帧」的技巧。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 11】中间的调用链：定位「是哪个文件、哪一行、哪一层」搞错了
# ------------------------------------------------------------------------------
# 中间的每一帧都给出：文件名、行号、函数名、那一行的源码。
# 定位技巧：
#     1) 先找「第一帧属于你自己代码的」——库内部的行通常不是你的问题；
#     2) 再从下往上找「最后一帧属于你自己代码的」——通常就是出错点；
#     3) 两个位置之间的差，往往就是「我传了什么错参数进去」。
try:
    level_one(0)
except ZeroDivisionError as e:
    # 用 extract_tb 把调用链拆成结构化数据，逐帧打印（比看长文本更清楚）
    frames = traceback.extract_tb(e.__traceback__)
    print("调用链共 %d 帧（从入口到出错点）：" % len(frames))
    for i, frame in enumerate(frames):
        short = frame.filename.split("/")[-1]        # 只留文件名，路径太长
        print(f"  第 {i} 帧：{short}:{frame.lineno} in {frame.name}()  -> {frame.line}")

# 输出能看到：module -> level_one -> level_two -> level_three，
# 最后一个就是真正的出错行（return 10 / x）。

# C++ 对比：
#     // C++ 里等价物是 backtrace_symbols / __cxa_demangle 或调试器的 bt 命令；
#     // 但 C++ 的函数名会被 name mangling（_Z10levelOnei），需要 demangle 才可读。
#     // Python 直接给出可读函数名和源码行，这是解释型语言的便利。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 12】三种常见误读
# ------------------------------------------------------------------------------
# 误读 1：只看最后一行就动手改。
#     最后一行说 KeyError: 'score'，但真正的问题是「上游返回的数据少了字段」，
#     只盯着那一行加 get()，只是把 bug 藏起来。
print("误读 1：只看最后一行 -> 容易治标不治本，要顺着调用链看数据从哪来")
#
# 误读 2：被「库里的帧」带跑。
#     看到报错在第三方库里就以为「是库的 bug」，实际上多半是自己传了非法参数。
#     判断方法：看紧挨着库帧上面那一帧——通常就是你的调用代码。
print("误读 2：报错在库里 -> 先看上一帧你传了什么参数")
#
# 误读 3：忽略「During handling of the above exception, another exception occurred」。
#     这段文字表示「在处理上一个异常时又出错了」，上面那段 traceback 才是原始原因；
#     真正的根因往往在**更上面**那一段。
print("误读 3：看到两段 traceback -> 上面那段才是根因（异常链）")

# 演示误读 3 的形状（用 raise ... from 制造原因链，15.4.1 学过）：
try:
    try:
        int("x")
    except ValueError as e:
        raise RuntimeError("读取配置失败") from e
except RuntimeError:
    chain = traceback.format_exc()
    # format_exc 会把两段 traceback 拼在一起，中间有分隔说明
    print("原因链的 traceback 里包含两段，中间那行说明是：")
    for line in chain.splitlines():
        if "direct cause" in line:
            print("  " + line.strip())

# C++ 对比：
#     // C++ 的嵌套异常用 std::nested_exception / rethrow_if_nested 展开，
#     // 默认打印时同样会丢失上下文（只显示最外层类型）。
#     // 两门语言都提醒同一件事：看到「处理中又抛」时，先找原始原因。

print("=" * 72)
print("本节小结")
print("=" * 72)
print("1. 打印调试的第一步是「打值和类型」，类型不对是大量 bug 的根源；")
print("2. f-string 的 {var=} 语法自动输出「名字 = 值」，比手写 print 更不容易出错；")
print("3. 函数里三处打印最有价值：进入时打参数、分支处打走了哪条、返回前打结果；")
print("4. 定位「哪一步开始不对」：逐段打印中间值，找第一个偏离预期的位置，步骤多用二分法；")
print("5. breakpoint() 会阻塞程序，所以教学示例必须注释；pdb 常用命令：l/n/s/c/p/q，n 下一步、s 钻进函数；")
print("6. IDE 断点不用改代码，条件断点适合「第 9000 次循环」这类场景，日志断点等价于不改代码的 print；")
print("7. traceback 从下往上读：最下面是出错点，最上面是程序入口（C++ 的 backtrace 方向相反）；")
print("8. 最后一行的「类型 + 信息」决定排查方向，中间的帧定位文件行号；别只看最后一行、别被库里的帧带跑。")
