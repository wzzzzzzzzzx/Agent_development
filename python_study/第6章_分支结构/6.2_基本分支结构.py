# -*- coding: utf-8 -*-
"""
================================================================================
第 6 章 分支结构
6.2 基本分支结构
================================================================================
本节包含：
    6.2.1 if
    6.2.2 if-else
    6.2.3 if-elif-else

语法边界说明：
    只使用第 3~6.1 章已讲语法。本节重点区分「多条独立 if」与「if-elif-else」
    的执行差异，这是初学者最容易混淆的地方。
================================================================================
"""

print("=" * 72)
print("6.2.1 if")
print("=" * 72)

# ------------------------------------------------------------------------------
# 【知识点 1】if 的作用：条件为真才执行
# ------------------------------------------------------------------------------
# 语法：
#     if 条件:
#         条件为真时执行的代码块
#
# 条件为假时，整块跳过，程序继续往下走。
balance = 500
withdraw = 300

print("账户余额：", balance)
if withdraw <= balance:
    print("可以取款：", withdraw)
    balance = balance - withdraw
    print("取款后余额：", balance)

if withdraw > 10000:
    print("这句不会执行，因为条件为假")
print("程序继续往下执行")

# 单分支的特点：只有「做」和「不做」两种结果，没有「否则」。
# 适合「附加动作」：记录日志、给出提醒、做个额外检查。

# C++ 对比：
#     if (withdraw <= balance) {
#         balance -= withdraw;
#     }
#     // 完全对应。Python 省掉了括号，靠缩进界定块。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 2】if 的条件可以是任意能算出真假的表达式
# ------------------------------------------------------------------------------
score = 88
if score >= 60:
    print("及格")

if score >= 60 and score < 90:
    print("成绩处于良好区间")

if 60 <= score < 90:            # 链式比较，6.1.1 节讲过
    print("用链式比较写同一个条件")

# 条件也可以是方法调用的结果
file_name = "report.pdf"
if file_name.endswith(".pdf"):
    print("这是一个 PDF 文件")

# C++ 对比：
#     if (file_name.size() >= 4 &&
#         file_name.compare(file_name.size() - 4, 4, ".pdf") == 0) { ... }
#     // 或用 C++20 的 file_name.ends_with(".pdf")。
#     // Python 的字符串方法直接返回 bool，放进 if 里非常自然。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 3】单分支的常见用法：提前拦截
# ------------------------------------------------------------------------------
# 先处理「异常情况」，让后面的主流程可以放心执行。
user_name = "   "
if not user_name.strip():
    print("用户名不能为空")

# 只要用户名有效，就往下走（这里用第二个 if 模拟后续处理）
if user_name.strip():
    print("欢迎你，", user_name.strip())

# 这种「先拦截、再处理」的思路，在 6.3 节会展开成「守卫式判断」。

# C++ 对比：
#     if (trim(user_name).empty()) { std::cout << "用户名不能为空\n"; }
#     // 思路一致；C++ 里常用 early return，Python 在函数里同样可以（第 12 章）。

print("=" * 72)
print("6.2.2 if-else")
print("=" * 72)

# ------------------------------------------------------------------------------
# 【知识点 4】if-else：二选一，必执行其中一个分支
# ------------------------------------------------------------------------------
# 语法：
#     if 条件:
#         成立时执行
#     else:
#         不成立时执行
#
# 关键：else 后面不写条件，也不能写条件。
age = 20
if age >= 18:
    print("已成年")
else:
    print("未成年")

# else 块和 if 块是「互斥且穷尽」的：一定有且只有一个会执行。
# 即使 if 块里的代码很多行，只要缩进一致，都属于同一个块。
temperature = 35
if temperature >= 30:
    print("高温预警")
    print("建议减少户外活动")
    print("注意补水")
else:
    print("温度适宜")

# C++ 对比：
#     if (age >= 18) { std::cout << "已成年\n"; }
#     else           { std::cout << "未成年\n"; }
#     // 一一对应；注意 C++ 的 else if 与 Python 的 elif 区别在下一小节。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 5】if-else 的常见形态：二选一赋值
# ------------------------------------------------------------------------------
# 简单的二选一赋值，可以用 6.1.1 节的条件表达式写得更短。
score = 55
if score >= 60:
    result = "及格"
else:
    result = "不及格"
print("if-else 结果：", result)

# 等价的条件表达式写法
result_2 = "及格" if score >= 60 else "不及格"
print("条件表达式结果：", result_2)

# 选择建议：
#     只有「一句赋值」            -> 用条件表达式，更紧凑
#     分支里要做多件事、要打印日志 -> 用 if-else，更清楚

# C++ 对比：
#     std::string result = (score >= 60) ? "及格" : "不及格";
#     // 两种写法 C++ 都有，取舍标准也一样。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 6】else 不能单独使用，也不能带条件
# ------------------------------------------------------------------------------
# 错误写法（放在注释里，避免中断程序）：
#     else:                          # SyntaxError: invalid syntax
#         print("没有对应的 if")
#
#     if score > 60:
#         print("a")
#     else score > 30:               # SyntaxError
#         print("b")
#
# 想带条件的「否则如果」，要用 elif（下一小节）。
print("else 必须紧跟在 if（或 elif）之后，且不能带条件")

# C++ 对比：
#     // C++ 里单独的 else 同样是语法错误，但 else if (cond) 是合法写法，
#     // 这就是 Python 用 elif 而 C++ 用 else if 的差别根源。

print("=" * 72)
print("6.2.3 if-elif-else")
print("=" * 72)

# ------------------------------------------------------------------------------
# 【知识点 7】if-elif-else：多分支，命中即跳出
# ------------------------------------------------------------------------------
# 语法：
#     if 条件1:
#         ...
#     elif 条件2:
#         ...
#     elif 条件3:
#         ...
#     else:
#         ...
#
# 执行规则（非常重要）：
#     从上往下依次判断，**一旦某个条件成立，执行它的块，然后整条链结束**，
#     后面的 elif 和 else 都不会再被检查。
score = 78
if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
elif score >= 70:
    grade = "C"
elif score >= 60:
    grade = "D"
else:
    grade = "E"
print("score =", score, " 等级 =", grade)      # 78 -> C

# 换成 95 再走一遍
score = 95
if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
elif score >= 70:
    grade = "C"
elif score >= 60:
    grade = "D"
else:
    grade = "E"
print("score =", score, " 等级 =", grade)      # 95 -> A

# C++ 对比：
#     if (score >= 90)      grade = "A";
#     else if (score >= 80) grade = "B";
#     else if (score >= 70) grade = "C";
#     else if (score >= 60) grade = "D";
#     else                  grade = "E";
#     // 完全等价，C++ 用 else if，Python 用 elif。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 8】elif 的顺序决定正确性
# ------------------------------------------------------------------------------
# 错误示范：把「小范围」放在前面，大范围永远轮不到。
score = 95
if score >= 60:
    bad_grade = "D"
elif score >= 70:
    bad_grade = "C"
elif score >= 80:
    bad_grade = "B"
elif score >= 90:
    bad_grade = "A"
else:
    bad_grade = "E"
print("错误顺序的结果：", bad_grade)      # 95 却得到 D，因为 95 >= 60 先成立

# 正确顺序：范围要「从严到宽」或「从大到小」排列，保证先匹配更精确的条件。
if score >= 90:
    good_grade = "A"
elif score >= 80:
    good_grade = "B"
elif score >= 70:
    good_grade = "C"
elif score >= 60:
    good_grade = "D"
else:
    good_grade = "E"
print("正确顺序的结果：", good_grade)     # A

# C++ 对比：
#     同样的错误在 C++ 里一模一样（else if 也是从上到下短路判断），
#     这是「分支顺序」的通用规律，不是 Python 特有。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 9】多个独立 if 与 if-elif-else 的区别（重点）
# ------------------------------------------------------------------------------
# 需求：根据分数给出评语。
# 写法 A：三个独立 if —— 每个都会判断，可能输出多条
score = 85
print("写法 A（独立 if）：")
if score >= 60:
    print("  及格")
if score >= 80:
    print("  良好")
if score >= 90:
    print("  优秀")
print("  -> 85 分同时命中了「及格」和「良好」")

# 写法 B：if-elif-else —— 只输出一条
print("写法 B（elif 链）：")
if score >= 90:
    print("  优秀")
elif score >= 80:
    print("  良好")
elif score >= 60:
    print("  及格")
else:
    print("  不及格")
print("  -> 只输出最精确的那一条")

# 结论：
#     需要「所有满足的都做」   -> 用多个独立 if
#     需要「只做最匹配的一个」 -> 用 if-elif-else

# C++ 对比：
#     // C++ 的独立 if 与 else if 行为完全相同，同样要注意这两者的区别。
#     // 实际项目里最常见的 bug 就是「该用 else if 却写了 if」。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 10】else 可以省略，但要想清楚「兜底」
# ------------------------------------------------------------------------------
# 省略 else：条件都不满足时什么也不做。
code = 404
if code == 200:
    status = "成功"
elif code == 404:
    status = "未找到"
print("status =", status)          # 未找到

# 如果可能出现「都没命中」的情况，建议保留 else 兜底，
# 否则变量可能没有被赋值，后面使用会 NameError。
code = 500
if code == 200:
    status_2 = "成功"
elif code == 404:
    status_2 = "未找到"
# print(status_2)                  # NameError: name 'status_2' is not defined
print("code = 500 时两个条件都不成立，status_2 没有被赋值")

# 加上 else 兜底就安全了
if code == 200:
    status_3 = "成功"
elif code == 404:
    status_3 = "未找到"
else:
    status_3 = "其他错误"
print("加上兜底后：", status_3)

# C++ 对比：
#     // C++ 里变量未初始化是「未定义行为」，可能读到垃圾值且不报错，更难查；
#     // Python 直接抛 NameError，至少能立刻发现。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 11】常见错误与坑
# ------------------------------------------------------------------------------
# 坑 1：elif 写成 else if
# if score > 90:
#     print("A")
# else if score > 80:        # SyntaxError: invalid syntax
#     print("B")
print("坑 1：Python 没有 else if，要用 elif")

# 坑 2：elif 后面又写了 else 的条件
# elif score > 60: 是正确的；else score > 60: 是错误的
print("坑 2：else 表示「以上都不成立」，不能再带条件")

# 坑 3：分支块缩进不一致
# if score > 60:
#     print("a")
#   print("b")               # IndentationError
print("坑 3：同一分支内的语句必须缩进一致")

# 坑 4：以为 elif 的条件会被「重复检查」
score = 85
if score >= 60:
    print("坑 4：第一个条件成立后，后面的 elif 根本不会被求值")
    # 即使这里把 score 改成 100，也不会影响这条 if-elif 链的判断
    score = 100
elif score >= 90:
    print("坑 4：这一行不会执行")

# C++ 对比：
#     坑 1、2 在 C++ 里分别是 else if 与语法错误，写法不同但概念一致；
#     坑 4 在 C++ 里同样成立，属于「短路求值」的通用规律。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 12】综合练习：一次完整的等级评定
# ------------------------------------------------------------------------------
# 把 if-elif-else 用在「一个输入、一个结果」的典型场景。
student = "李雷"
score = 66
attendance = 0.95

# 先算综合条件，再分支（条件写在 if 里也可以，但分开写更好读）
full_score = score + (5 if attendance >= 0.9 else 0)
print("学生：", student, " 原始分：", score, " 出勤率：", attendance)
print("加分后：", full_score)

if full_score >= 95:
    level = "卓越"
    advice = "可以尝试更有挑战的任务"
elif full_score >= 85:
    level = "优秀"
    advice = "保持当前状态"
elif full_score >= 70:
    level = "良好"
    advice = "注意补齐薄弱环节"
elif full_score >= 60:
    level = "合格"
    advice = "需要加强练习"
else:
    level = "不合格"
    advice = "建议重新学习基础部分"

print("评定等级：", level)
print("学习建议：", advice)

# C++ 对比：
#     // C++ 需要先声明 std::string level, advice; 再在分支里赋值，
#     // 且编译器可能警告「变量可能未初始化」；
#     // Python 只要保证所有分支都赋值即可，写法更宽松。

print("=" * 72)
print("本节小结")
print("=" * 72)
print("1. if 是单分支：条件为真才执行，适合「附加动作」与「提前拦截」；")
print("2. if-else 是二选一：两个分支互斥且必执行一个，else 不能带条件；")
print("3. if-elif-else 是多选一：从上往下判断，命中即跳出整条链；")
print("4. elif 的顺序决定正确性，范围条件要从「精确」到「宽泛」排列；")
print("5. 多个独立 if 会全部判断，if-elif 只执行第一个命中的分支；")
print("6. else 省略时要确认「都没命中」也能接受，否则变量可能未赋值（NameError）；")
print("7. Python 用 elif，没有 else if；分支块缩进必须一致。")
