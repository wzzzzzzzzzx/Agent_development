# -*- coding: utf-8 -*-
"""
================================================================================
第 17 章 基础规范与良好习惯
17.4 基础测试意识
================================================================================
本节包含：
    17.4.1 正常输入测试
    17.4.2 边界情况测试
    17.4.3 错误输入测试
标题外的补充：手写 assert 小测试（完整示例，不用任何测试框架）

语法边界说明：
    本章是总结章，允许使用第 3~16 章的全部语法（函数、类、模块、异常、文件）。
    本节只用标准库内置能力：def、try/except、assert、列表/字典、round/len。
    不引入 pytest / unittest 等测试框架，也不使用装饰器与第三方库——
    本节的目标是让你「先有测试意识」，工具留到以后。
    注意：assert 语句在 python -O 模式下会被整体去掉，
    因此它只适合做「自测」，不能用来做「参数校验」。
================================================================================
"""

print("=" * 72)
print("17.4.1 正常输入测试")
print("=" * 72)

# ------------------------------------------------------------------------------
# 【知识点 1】被测函数：先用几个"典型值"手动试一遍
# ------------------------------------------------------------------------------
# 被测对象：把分数转成等级（>=90 A，>=80 B，>=60 C，其余 D）。
# 下面这个版本故意留了一个错误（> 写成 >= 的反面），17.4.2 会把它抓出来。


def score_level(score):
    """分数转等级：本版本把 >= 误写成 >，边界值会出错。"""
    if score > 90:
        return "A"
    if score > 80:
        return "B"
    if score > 60:
        return "C"
    return "D"


print("score_level(95) =", score_level(95))      # A
print("score_level(85) =", score_level(85))      # B
print("score_level(70) =", score_level(70))      # C
print("score_level(50) =", score_level(50))      # D
# 四个结果看上去都对——但这是「挑着试」，不是测试：
# 挑的都是区间中部的值，恰好绕开了所有边界。

# C++ 对比：
#     // C++ 里更常见的做法是写 main 里几行 cout 自查，或者直接看运行结果：
#     //   std::cout << score_level(95);   // 期望 A
#     // 差异：C++ 因为没有交互式环境，往往连"手动试一下"都懒得做；
#     //       Python 有 REPL，随手 print 很方便，但也更容易停在"看起来对"。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 2】把"手动试"换成"用例表 + 循环"：列表驱动的小测试
# ------------------------------------------------------------------------------
# 核心套路：**把「输入 -> 期望输出」写成数据**，再用一个循环统一跑。
# 好处：加用例只是加一行数据，不需要复制粘贴 print。
cases = [
    (95, "A"),      # 典型值：A 段中部
    (85, "B"),      # 典型值：B 段中部
    (70, "C"),      # 典型值：C 段中部
    (50, "D"),      # 典型值：D 段
]

failed = 0
for score, expected in cases:
    actual = score_level(score)
    if actual == expected:
        print("通过：score_level(", score, ") == ", expected, sep="")
    else:
        failed += 1
        print("失败：score_level(", score, ") 期望 ", expected, " 实际 ", actual, sep="")
print("用例数：", len(cases), " 失败数：", failed)
# 通过：score_level(95) == A
# 通过：score_level(85) == B
# 通过：score_level(70) == C
# 通过：score_level(50) == D
# 用例数： 4  失败数： 0

# 注意"失败"分支一定要真的能执行到——否则这条测试只是装饰。
# 可以故意写一个错期望值验证一下（下面这行取消注释就会打印"失败"）：
# cases_wrong = [(95, "B")]
# actual = score_level(95); print(actual == "B")     # False

# C++ 对比：
#     // C++ 里等价写法是「表驱动测试」：一个 struct 数组 + 一个 for 循环，
#     //   struct Case { int in; const char* out; };
#     //   for (auto& c : cases) EXPECT_STREQ(score_level(c.in), c.out);
#     // 差异：C++ 的 case 表要声明类型，Python 的元组列表随手就能写；
#     //       两者思路完全一致——把用例当数据，而不是当代码。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 3】一组用例要覆盖到什么程度
# ------------------------------------------------------------------------------
# 最低要求（做到这三条，已经比 90% 的练习代码强）：
#   1) 每个分支至少走到一次：A、B、C、D 各一个用例；
#   2) 每个分支的"边界值"各一个用例（17.4.2 专讲）；
#   3) 每个可能抛异常的地方，都有一个"故意传坏数据"的用例（17.4.3）。
#
# 不必追求"用例越多越好"：4 个典型值 + 4 个边界值 + 3 个错误输入，
# 就足以覆盖这个小函数。测试的价值在于"改代码后能立刻知道有没有弄坏"。
print("覆盖自检：A/B/C/D 四个分支都出现过吗？",
      sorted({score_level(s) for s in [95, 85, 70, 50]}))
# 覆盖自检：A/B/C/D 四个分支都出现过吗？ ['A', 'B', 'C', 'D']

# C++ 对比：
#     // C++ 有 gtest 的覆盖率报告（gcov/lcov），能用数据告诉你"哪行没跑到"；
#     // Python 也有 coverage.py，但本节不引入工具，先用"数分支"的土办法。
#     // 差异：C++ 的覆盖率统计是工程标配，Python 小脚本常常根本不测。

print("=" * 72)
print("17.4.2 边界情况测试")
print("=" * 72)

# ------------------------------------------------------------------------------
# 【知识点 4】边界值清单：最容易出错的永远是「等于」那一下
# ------------------------------------------------------------------------------
# 常见边界清单（写测试时逐条对照）：
#     数值：0、1、-1、最大值、最小值、刚好等于阈值
#     字符串：""、纯空格 "   "、单字符、"很长的字符串"
#     列表/字典：[]、只有一个元素、全是重复元素
#     其他：None、除数为 0、越界的下标
#
# 为什么边界最容易错？因为 `>` 和 `>=` 只差一个字符，而中部值永远发现不了。
print("score_level(90) =", score_level(90), " （期望 A）")
print("score_level(80) =", score_level(80), " （期望 B）")
print("score_level(60) =", score_level(60), " （期望 C）")
# score_level(90) = B  （期望 A）
# score_level(80) = C  （期望 B）
# score_level(60) = D  （期望 C）
# 三个边界值全错——典型值测试完全发现不了这三个 bug。

# C++ 对比：
#     // C++ 里同样的错误叫「off-by-one」，是面试与事故的常客：
#     //   for (int i = 0; i <= n; ++i)   // n 是长度时会多访问一个
#     // 差异：C++ 的越界可能直接崩溃（段错误）或产生未定义行为，
#     //       Python 的 list 越界会抛 IndexError，至少能立刻看到。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 5】用边界用例表把 bug 定位到具体分支
# ------------------------------------------------------------------------------
boundary_cases = [
    (100, "A"),     # 最大值
    (90, "A"),      # 恰好等于 A 的下限
    (89, "B"),      # 刚好差一分
    (80, "B"),
    (60, "C"),
    (59, "D"),      # 刚好不合格
    (0, "D"),       # 最小值
]

boundary_failed = 0
for score, expected in boundary_cases:
    actual = score_level(score)
    if actual != expected:
        boundary_failed += 1
        print("失败：分数", score, "期望", expected, "实际", actual)
print("边界用例数：", len(boundary_cases), " 失败数：", boundary_failed)
# 失败：分数 90 期望 A 实际 B
# 失败：分数 80 期望 B 实际 C
# 失败：分数 60 期望 C 实际 D
# 边界用例数： 7  失败数： 3

# 看，边界用例不只是"报错"，它还指出了规律：**每一档的判断都晚了一分**，
# 于是问题一眼就能定位到 `>` 应该写成 `>=`。

# C++ 对比：
#     // C++ 的断言失败通常只能给你"第几行断言挂了"，
#     // 要定位"为什么挂"仍然要自己看值；表驱动测试能打印输入/期望/实际，
#     // 这个习惯在两门语言里都值得养成。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 6】修复后重跑同一批用例：测试的价值是"可重复"
# ------------------------------------------------------------------------------
def score_level_fixed(score):
    """修正边界：>= 而不是 >。"""
    if score >= 90:
        return "A"
    if score >= 80:
        return "B"
    if score >= 60:
        return "C"
    return "D"


fixed_failed = 0
for score, expected in boundary_cases + cases:
    if score_level_fixed(score) != expected:
        fixed_failed += 1
        print("失败：分数", score, "期望", expected, "实际", score_level_fixed(score))
print("修复后用例数：", len(boundary_cases + cases), " 失败数：", fixed_failed)
# 修复后用例数： 11  失败数： 0

# 空列表、空字符串这类边界同样要单独测：
def average(scores):
    """空列表返回 0.0，避免 ZeroDivisionError。"""
    if len(scores) == 0:
        return 0.0
    return sum(scores) / len(scores)


print("average([]) =", average([]))               # 0.0
print("average([80]) =", average([80]))           # 80.0
print("average([60, 70, 80]) =", average([60, 70, 80]))   # 70.0

# 没有第 2 行的判断，average([]) 会直接抛 ZeroDivisionError——
# 这就是"边界用例"存在的意义：它专门去踩那些"正常数据永远踩不到"的地方。

# C++ 对比：
#     // C++ 里空 vector 求平均同样会除以 0（浮点得到 inf/nan，整数直接崩），
#     // 所以函数开头也要判断 empty()：
#     //   if (v.empty()) return 0.0;
#     // 差异：C++ 的 integer division by zero 是未定义行为，比 Python 更凶险。

print("=" * 72)
print("17.4.3 错误输入测试")
print("=" * 72)

# ------------------------------------------------------------------------------
# 【知识点 7】错误输入要测的是「抛出什么异常」，而不是「返回什么」
# ------------------------------------------------------------------------------
# 对坏输入，函数的正确行为通常是 raise 一个明确的异常（第 15 章）。
# 测法固定三句：调用 -> 捕获期望的异常 -> 断言类型/信息。


def expect_error(func, args, expect):
    """小工具：确认 func(*args) 会抛出 expect 类型的异常。"""
    try:
        func(*args)
    except expect as error:
        return "OK  " + type(error).__name__ + "：" + str(error)
    except Exception as error:
        # 这里故意用宽泛捕获：测试工具需要"把非预期的异常也变成结果"
        return "错误  期望 " + expect.__name__ + "，实际 " + type(error).__name__
    return "错误  期望 " + expect.__name__ + "，但什么都没抛出"


def parse_score(text):
    """把文本转成分数：类型不对抛 TypeError，格式不对抛 ValueError。"""
    if not isinstance(text, str):
        raise TypeError("分数必须是字符串，实际是 " + type(text).__name__)
    text = text.strip()
    if not text.isdigit():
        raise ValueError("分数必须是纯数字，实际收到：" + repr(text))
    return int(text)


print(expect_error(parse_score, ("88",), ValueError))     # 错误  期望 ValueError，但什么都没抛出
print(expect_error(parse_score, ("缺考",), ValueError))    # OK  ValueError：分数必须是纯数字…
print(expect_error(parse_score, (88,), TypeError))        # OK  TypeError：分数必须是字符串…

# C++ 对比：
#     // C++ 里对应写法是 try { f(); FAIL(); } catch (const std::invalid_argument&) { SUCCEED(); }
#     // 也就是"期望它抛、没抛就失败"。
#     // 差异：C++ 的异常类型体系靠继承区分，Python 内置异常分得更细
#     //       （ValueError / TypeError / KeyError / IndexError…），表达力更强。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 8】三类错误输入：类型错、格式错、越界
# ------------------------------------------------------------------------------
def get_score(scores, index):
    """按学号取分数：下标越界时抛 IndexError，并带上合法范围。"""
    if index < 0 or index >= len(scores):
        raise IndexError("学号 " + str(index) + " 超出范围，应在 0~"
                         + str(len(scores) - 1) + " 之间")
    return scores[index]


scores = [88, 59, 92]

error_cases = [
    ("类型错：分数传了数字", parse_score, (88,), TypeError),
    ("类型错：分数传了 None", parse_score, (None,), TypeError),
    ("格式错：分数带汉字", parse_score, ("缺考",), ValueError),
    ("格式错：分数为空串", parse_score, ("",), ValueError),
    ("越界：下标太大", get_score, (scores, 3), IndexError),
    ("越界：下标为负", get_score, (scores, -1), IndexError),
]

for label, func, args, expect in error_cases:
    print(label, "->", expect_error(func, args, expect))
# 类型错：分数传了数字 -> OK  TypeError：分数必须是字符串，实际是 int
# 类型错：分数传了 None -> OK  TypeError：分数必须是字符串，实际是 NoneType
# 格式错：分数带汉字 -> OK  ValueError：分数必须是纯数字，实际收到：'缺考'
# 格式错：分数为空串 -> OK  ValueError：分数必须是纯数字，实际收到：''
# 越界：下标太大 -> OK  IndexError：学号 3 超出范围，应在 0~2 之间
# 越界：下标为负 -> OK  IndexError：学号 -1 超出范围，应在 0~2 之间

print("正常输入也顺手验证一个：", get_score(scores, 0))      # 88

# C++ 对比：
#     // C++ 里"越界"默认是未定义行为（std::vector::operator[] 不检查），
#     // 想拿到异常必须用 at()：
#     //   v.at(3);   // 抛 std::out_of_range
#     // 差异：Python 的 list 下标天然检查并抛 IndexError，
#     //       但"抛不抛"和"抛什么"仍然要靠测试固定下来。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 9】错误信息的测试：断言"说了什么"，别只断言"抛了"
# ------------------------------------------------------------------------------
# 异常信息是给人和日志看的，所以它也值得被测试固定住——
# 否则某天有人改了提示文字，线上排查手册就会失效。
try:
    get_score(scores, 5)
except IndexError as error:
    message = str(error)
    print("异常信息：", message)
    print("信息里包含合法范围吗？", "0~2" in message)      # True

# 更实用的写法：只断言关键信息，不比对整句（否则改个标点就挂）
try:
    parse_score("缺考")
except ValueError as error:
    print("包含「分数必须是纯数字」吗？", "分数必须是纯数字" in str(error))    # True

# C++ 对比：
#     // C++ 里 e.what() 返回 const char*，测试信息通常用 strstr 或 std::string 查找：
#     //   EXPECT_NE(std::string(e.what()).find("范围"), std::string::npos);
#     // 差异：C++ 的 what() 内容是"实现自由"，标准不保证措辞；
#     //       Python 的异常信息就是普通 str，可以直接用 in 断言。

print("=" * 72)
print("手写 assert 小测试（不使用任何测试框架）")
print("=" * 72)

# ------------------------------------------------------------------------------
# 【知识点 10】用 assert 把上面所有用例收进一个可重复执行的函数
# ------------------------------------------------------------------------------
# assert 的语义：assert 条件, 提示信息 —— 条件为假就抛 AssertionError。
# 它比 print 好用的地方在于：**失败会中断并给出信息**，成功则一片安静。
# 注意：python -O 会移除所有 assert，所以它只用于自测，不用于参数校验。


def check_equal(case_name, actual, expected):
    """一条断言：把"哪个用例、期望什么、实际什么"都写进报错信息。"""
    assert actual == expected, (case_name + "：期望 " + repr(expected)
                                + "，实际 " + repr(actual))


def run_all_tests():
    """把 17.4.1~17.4.3 的用例汇总成一个可重复执行的测试函数。"""
    passed = 0

    # 第一组：正常输入（典型值）
    for score, expected in cases:
        check_equal("正常 " + str(score), score_level_fixed(score), expected)
        passed += 1

    # 第二组：边界输入
    for score, expected in boundary_cases:
        check_equal("边界 " + str(score), score_level_fixed(score), expected)
        passed += 1

    # 第三组：带返回值的辅助函数边界
    check_equal("空列表平均分", average([]), 0.0)
    check_equal("单元素平均分", average([80]), 80.0)
    passed += 2

    # 第四组：错误输入（期望抛异常）
    for label, func, args, expect in error_cases:
        try:
            func(*args)
        except expect:
            passed += 1
        else:
            assert False, label + "：期望抛 " + expect.__name__ + "，但没有抛"
    return passed


print("开始执行手写测试……")
total = run_all_tests()
print("全部通过，断言数：", total)
# 开始执行手写测试……
# 全部通过，断言数： 19

# 一条失败的断言长什么样？故意制造一次，然后捕获它：
try:
    check_equal("故意失败的用例", 1 + 1, 3)
except AssertionError as error:
    print("捕获到 AssertionError：", error)
# 捕获到 AssertionError： 故意失败的用例：期望 3，实际 2

# 手写 assert 测试的四条约定：
#   1) 一支 check_equal 统一格式，报错信息必须含"用例名 + 期望 + 实际"；
#   2) 用例数据与断言代码分离（cases / boundary_cases / error_cases）；
#   3) 测试函数不 print 每个通过项，只统计数量，失败才说话；
#   4) 每次改完被测试代码，重新跑一遍——这才是测试的真正价值。

# C++ 对比：
#     // C++ 的 assert 来自 <cassert>，同样受 NDEBUG 控制，
#     // 工程里更常用 gtest 的 EXPECT_EQ(actual, expected)，它不会中断整个测试。
#     // 差异：C++ 的 assert 一句失败就 abort；Python 的 assert 会抛异常，
#     //       可以用 try/except 接住继续跑——这在"手写小测试"时很方便。

print("=" * 72)
print("本节小结")
print("=" * 72)
print("1. 「挑几个值 print 一下」不是测试：典型值会系统性地绕开所有边界；")
print("2. 测试的基本形态是「用例表 + 循环」：把输入与期望输出写成数据，再加用例只加一行；")
print("3. 覆盖到位的最低标准：每个分支一次、每个边界一次、每个异常一次；")
print("4. 边界最容易错：0、负数、最大/最小值、空字符串、空列表、刚好等于阈值；")
print("5. 边界用例不仅报错，还能暴露规律（每个判断都晚一分 -> 问题在 > 与 >= 之间）；")
print("6. 错误输入测的是「抛什么异常」：先调用、再 except 期望类型、最后断言信息关键字；")
print("7. 异常信息也值得断言，但只比对关键字，别比对整句，否则改标点就挂；")
print("8. 手写 assert 就够用：统一 check_equal、数据与断言分离、只统计数量，失败才说话。")
