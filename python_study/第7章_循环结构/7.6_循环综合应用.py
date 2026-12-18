# -*- coding: utf-8 -*-
"""
================================================================================
第 7 章 循环结构
7.6 循环综合应用
================================================================================
本节包含：
    7.6.1 猜数字游戏
    7.6.2 简单账户重试逻辑
    7.6.3 批量数据处理入门

语法边界说明：
    综合运用第 3~7.5 章的全部知识（输入输出、格式化、分支、各类循环）。
    列表只作为「一串数据」整体使用，不做增删改查（第 9 章）。
    随机数需要 import（第 13 章），所以猜数字用「固定答案」，逻辑完全一样。
    7.6.1 与 7.6.2 需要键盘输入。
================================================================================
"""

print("=" * 72)
print("7.6.1 猜数字游戏")
print("=" * 72)

# ------------------------------------------------------------------------------
# 【案例 1】核心玩法：反复猜，直到猜中
# ------------------------------------------------------------------------------
# 需求：
#     1) 系统有一个 1~100 的答案
#     2) 玩家不断输入猜测，直到猜中
#     3) 每次提示「大了」或「小了」，并缩小提示范围
#     4) 统计猜了多少次
#
# 为什么用 while True：
#     猜中之前不知道要循环几次，属于「次数未知」，
#     退出条件写在循环体里（猜中 -> break），这是 while True 的典型场景。

target = 42                 # 真实项目中用 random.randint(1, 100)，属第 13 章
low = 1                     # 当前已知的最小可能值
high = 100                  # 当前已知的最大可能值
attempt = 0                 # 猜测次数

print("我想了一个 1~100 之间的整数，你来猜猜看！")

while True:
    attempt = attempt + 1
    guess_text = input(f"第 {attempt} 次猜测（范围 {low}~{high}）：").strip()

    # 输入校验：非数字、超出范围都跳过本轮（continue）
    if not guess_text.isdigit():
        print("  请输入一个整数，本轮不计入有效猜测")
        continue

    guess = int(guess_text)

    if guess < low or guess > high:
        print(f"  超出提示范围，请输入 {low}~{high} 之间的数")
        continue

    # 比较大小并更新范围
    if guess < target:
        low = guess + 1
        print("  小了")
    elif guess > target:
        high = guess - 1
        print("  大了")
    else:
        print("  猜对了！")
        break               # 猜中，退出循环

print(f"共猜了 {attempt} 次，答案是 {target}")

# 结构复盘：
#     while True      -> 次数未知
#     continue        -> 输入不合法时跳过本轮
#     break           -> 猜中即退出
#     low / high      -> 把「提示」变成「有用的信息」
#
# C++ 对比：
#     while (true) { std::cin >> guess; if (guess == target) break; }
#     // 逻辑完全一致；C++ 里读入失败要额外处理 cin 的失败状态，
#     // Python 用 isdigit() 先校验字符串更直接。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【案例 2】限制次数版：最多猜 5 次
# ------------------------------------------------------------------------------
# 把「无限次」改成「有限次」，可以去掉 while True，用计数器做条件。
target_2 = 66
max_try = 5
try_count = 0
success = False

print("第二轮：最多 5 次机会，答案在 1~100 之间")

while try_count < max_try:
    try_count = try_count + 1
    text = input(f"第 {try_count}/{max_try} 次：").strip()

    if not text.isdigit():
        print("  请输入整数（本次仍然消耗一次机会）")
        continue

    num = int(text)

    if num == target_2:
        success = True
        break
    elif num < target_2:
        print("  小了")
    else:
        print("  大了")

# 用标志变量 + if 判断结果（比 for-else 更直观，团队里也更通用）
if success:
    print(f"恭喜，{try_count} 次内猜中！")
else:
    print(f"机会用完，答案是 {target_2}")

# 对比两种「有限次」写法：
#     while 计数器 < 上限  + 标志变量  -> 适合还要在循环后做判断
#     for i in range(上限)            -> 更短，更适合「纯次数」循环
print("补充：也可以写成 for i in range(1, max_try + 1): ...")

# C++ 对比：
#     bool success = false;
#     for (int i = 1; i <= 5 && !success; ++i) { ... }
#     // C++ 可以这样写；Python 的 for 里不适合放复合条件，用 while 更自然。

print("=" * 72)
print("7.6.2 简单账户重试逻辑")
print("=" * 72)

# ------------------------------------------------------------------------------
# 【案例 3】三次机会登录：while + 计数器 + break + else
# ------------------------------------------------------------------------------
# 需求：
#     1) 最多尝试 3 次
#     2) 成功就立即结束（break）
#     3) 3 次都失败则锁定账号（for-else / while-else 的用武之地）
DB_USER = "admin"
DB_PWD = "py123456"
MAX_ATTEMPT = 3

attempt_no = 0
print(f"请登录（最多 {MAX_ATTEMPT} 次机会）")

while attempt_no < MAX_ATTEMPT:
    attempt_no = attempt_no + 1
    user = input(f"[{attempt_no}/{MAX_ATTEMPT}] 用户名：").strip()
    pwd = input(f"[{attempt_no}/{MAX_ATTEMPT}] 密码：").strip()

    # 守卫式校验：先挡掉空输入
    if not user or not pwd:
        print("  用户名和密码都不能为空，本次尝试无效")
        continue

    if user == DB_USER and pwd == DB_PWD:
        print("  登录成功，欢迎回来，", user)
        break
    else:
        remain = MAX_ATTEMPT - attempt_no
        print(f"  用户名或密码错误，还剩 {remain} 次机会")

else:
    # 注意：这个 else 属于 while，只有「循环没被 break」时才执行
    print("三次机会已用完，账号已锁定，请联系管理员")

print("登录流程结束")

# 关键点：
#     1) while-else 在这里正好表达「全部尝试都失败」；
#     2) 用 continue 处理空输入，但要注意它也消耗了一次机会
#        （如果希望空输入不计数，应在 attempt_no + 1 之前判断，
#          这是需求层面的取舍，实现时要和产品确认）；
#     3) 真实系统不会提示「用户名错」还是「密码错」，以免被枚举账号。

# C++ 对比：
#     // C++ 没有 while-else，只能这样写：
#     bool ok = false;
#     for (int i = 0; i < 3 && !ok; ++i) { ... ok = ...; }
#     if (!ok) { /* 锁定账号 */ }
#     // Python 的 else 少一个标志变量，但可读性有争议。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【案例 4】带菜单的反复操作：while True + 退出选项
# ------------------------------------------------------------------------------
# 这是最实用的「循环 + 分支」组合：程序一直运行，直到用户选择退出。
balance = 1000
running = True

print("=== 模拟 ATM（输入 4 退出）===")

while running:
    print("-" * 32)
    print("1. 查余额   2. 存款   3. 取款   4. 退出")
    print("-" * 32)
    choice = input("请选择：").strip()

    if choice == "1":
        print("  当前余额：", balance, "元")
    elif choice == "2":
        amount_text = input("  存款金额：").strip()
        if not amount_text.isdigit():
            print("  金额必须是正整数")
            continue                # 回到菜单，不退出程序
        balance = balance + int(amount_text)
        print("  存款成功，余额：", balance, "元")
    elif choice == "3":
        amount_text = input("  取款金额：").strip()
        if not amount_text.isdigit():
            print("  金额必须是正整数")
            continue
        amount = int(amount_text)
        if amount > balance:
            print("  余额不足，当前余额：", balance, "元")
        else:
            balance = balance - amount
            print("  取款成功，余额：", balance, "元")
    elif choice == "4":
        print("  再见！")
        running = False             # 用标志位退出（也可以直接 break）
    else:
        print("  无效选项，请输入 1~4")

print("程序已退出，最终余额：", balance, "元")

# 为什么用标志位而不是 break？
#     因为 if-elif 链结束后可能还有「收尾代码」（比如打印余额），
#     标志位让本轮收尾代码仍能执行，break 会直接跳过。

# C++ 对比：
#     while (running) { switch (choice) { ... case 4: running = false; } }
#     // 结构一致；C++ 的 switch 需要 break 防止穿透，Python 的 if-elif 无此问题。

print("=" * 72)
print("7.6.3 批量数据处理入门")
print("=" * 72)

# ------------------------------------------------------------------------------
# 【案例 5】遍历一批成绩：统计 + 分级 + 报表
# ------------------------------------------------------------------------------
# 这里用两个「平行列表」存姓名和成绩，通过下标一一对应。
# （真实项目会用字典或列表套字典，分别在第 9、10 章。）
names = ["张三", "李四", "王五", "赵六", "钱七"]
scores = [88, 59, 95, 72, 61]

total = 0
pass_count = 0
fail_count = 0
highest = scores[0]
lowest = scores[0]
highest_name = names[0]
lowest_name = names[0]

print(f"{'姓名':<8}{'成绩':>6}{'等级':>6}")
print("-" * 24)

for i in range(len(names)):
    name = names[i]
    score = scores[i]

    # 分级（6.2 节的 elif 链）
    if score >= 90:
        level = "A"
    elif score >= 80:
        level = "B"
    elif score >= 70:
        level = "C"
    elif score >= 60:
        level = "D"
    else:
        level = "E"

    print(f"{name:<8}{score:>6}{level:>6}")

    # 统计（7.1 节的计数与累加）
    total = total + score
    if score >= 60:
        pass_count = pass_count + 1
    else:
        fail_count = fail_count + 1

    # 最值（遍历 + 比较）
    if score > highest:
        highest = score
        highest_name = name
    if score < lowest:
        lowest = score
        lowest_name = name

print("-" * 24)
print("总分：", total, " 平均分：", round(total / len(scores), 2))
print("及格人数：", pass_count, " 不及格人数：", fail_count)
print("最高分：", highest, "（", highest_name, "）")
print("最低分：", lowest, "（", lowest_name, "）")
print("及格率：", f"{pass_count / len(scores):.1%}")

# 这段代码是本章的集大成：
#     range(len(...))  索引遍历
#     嵌套 if-elif      分级
#     计数 / 累加 / 最值  三种循环模式
#     f-string          表格对齐

# C++ 对比：
#     // C++ 里如果姓名和成绩分开存，同样要按下标对应；
#     // 更常见的做法是 struct Student { string name; int score; };
#     // 然后 vector<Student>，遍历时 s.name / s.score——
#     // 这对应 Python 第 10 章的「列表套字典」。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【案例 6】用 while 处理「不定长数据」
# ------------------------------------------------------------------------------
# 场景：用户不断录入金额，输入 0 结束，最后求总和、最大值、平均值。
# 这是「批量数据」的最朴素形态——数据条数事先不知道。
print("请输入金额（输入 0 结束）：")

amount_total = 0
amount_count = 0
amount_max = 0

while True:
    text = input("金额：").strip()
    if not text.isdigit():
        print("  请输入非负整数")
        continue

    amount = int(text)
    if amount == 0:
        print("  录入结束")
        break

    amount_total = amount_total + amount
    amount_count = amount_count + 1
    if amount > amount_max:
        amount_max = amount

print("录入笔数：", amount_count)
print("总金额：", amount_total)
print("最大单笔：", amount_max)
if amount_count > 0:
    print("平均每笔：", round(amount_total / amount_count, 2))
else:
    print("没有录入任何数据，无法计算平均值")

# 关键点：
#     1) 用 0 作为「哨兵值」终止（也可以用 "q"）；
#     2) 平均值前必须判断 count > 0，否则除零会抛 ZeroDivisionError；
#     3) amount_max 的初值取 0 是因为金额非负，若数据可能为负必须换个策略。

# C++ 对比：
#     // C++ 里同样的哨兵循环；注意整数除以 0 是未定义行为（可能崩溃），
#     // Python 会抛 ZeroDivisionError，至少能定位。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【案例 7】批量处理的常见错误与坑
# ------------------------------------------------------------------------------
# 坑 1：均值前不检查条数
# total_x = 0; count_x = 0
# print(total_x / count_x)      # ZeroDivisionError: division by zero
print("坑 1：求平均前必须确认条数 > 0")

# 坑 2：把「最大值的初值」写成 0，遇到全负数就错了
negative_scores = [-5, -20, -8]
max_wrong = 0
max_right = negative_scores[0]
for s in negative_scores:
    if s > max_wrong:
        max_wrong = s
    if s > max_right:
        max_right = s
print("坑 2：初值取 0 ->", max_wrong, "，初值取第一个元素 ->", max_right)

# 坑 3：平行列表长度不一致，索引越界
names_short = ["甲", "乙"]
scores_long = [90, 80, 70]
# for i in range(len(scores_long)):
#     print(names_short[i])     # IndexError（第三次循环时越界）
print("坑 3：平行列表必须保证长度一致，遍历用较短的那个的长度")

# 坑 4：统计变量初始化在循环内部
wrong_total = 0
for i in range(1, 4):
    wrong_total = 0                 # 每轮都清零
    wrong_total = wrong_total + i
print("坑 4：初始化写在循环内，结果只剩最后一轮：", wrong_total)

# C++ 对比：
#     坑 2 在 C++ 里同样存在（INT_MIN 才是安全初值）；
#     坑 3 在 C++ 里是越界访问（未定义行为），Python 抛 IndexError 更容易发现。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【案例 8】初始化与收尾：一个完整的程序骨架
# ------------------------------------------------------------------------------
# 把本章所有套路整理成一个可复用的结构：
#
#     # 1. 初始化
#     total = 0
#     count = 0
#     max_value = None
#     running = True
#
#     # 2. 循环（for 已知次数 / while 未知次数）
#     while running:
#         # 2.1 取数据（input / 遍历）
#         # 2.2 校验（isdigit / 范围判断，不合法就 continue）
#         # 2.3 处理（累加 / 计数 / 比较）
#         # 2.4 判断退出（break 或 running = False）
#         pass
#
#     # 3. 收尾（输出统计结果，注意除零与空数据）
#     print(total, count)
print("代码骨架（见上方注释）：初始化 -> 循环（取数/校验/处理/退出）-> 收尾")

# 有了这个骨架，绝大多数「批量处理 / 交互式」需求都能套进去。

# C++ 对比：
#     // C++ 的程序骨架完全一样，只是把 pass 换成空语句，
#     // 把 total / count 等变量提前声明。

print("=" * 72)
print("本节小结")
print("=" * 72)
print("1. 猜数字：while True + continue 校验 + break 猜中退出，是「次数未知」的标准写法；")
print("2. 限制次数用计数器做条件，结果判断用标志变量，比 for-else 更通用；")
print("3. 登录重试：while + 计数器 + break，while-else 正好表达「全部失败」；")
print("4. 菜单程序：while + running 标志位，让「收尾代码」仍能执行；")
print("5. 批量处理：索引遍历平行列表，循环内做分级、计数、累加、找最值；")
print("6. 不定长数据用哨兵值终止（0 或 q），求均值前必须判断条数大于 0；")
print("7. 通用骨架：初始化 -> 循环（取数/校验/处理/退出）-> 收尾，套用即可。")
