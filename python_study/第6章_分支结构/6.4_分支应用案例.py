# -*- coding: utf-8 -*-
"""
================================================================================
第 6 章 分支结构
6.4 分支应用案例
================================================================================
本节包含：
    6.4.1 成绩等级判断
    6.4.2 登录认证逻辑
    6.4.3 简单菜单选择程序

语法边界说明：
    只使用第 3~6.3 章已讲语法，不出现循环（第 7 章）、函数（第 12 章）。
    三个案例都会用到 input()，运行时需要依次输入内容。
    由于没有循环，菜单程序只能「执行一次」，反复选择要等第 7 章。
================================================================================
"""

print("=" * 72)
print("6.4.1 成绩等级判断")
print("=" * 72)

# ------------------------------------------------------------------------------
# 【案例 1】单科成绩 -> 等级 + 评语
# ------------------------------------------------------------------------------
# 完整流程：输入 -> 合法性校验 -> 分级 -> 输出建议
# 这里故意用「守卫式」先处理非法输入，再用 elif 链分级。
score_text = input("请输入成绩（0~100）：")

# 第一步：类型与范围校验（判空、纯数字、范围）
if not score_text.strip():
    print("输入为空，无法判断")
elif not score_text.strip().isdigit():
    print("输入的不是整数：", score_text.strip())
else:
    score = int(score_text.strip())
    print("成绩：", score)

    if score < 0 or score > 100:
        print("成绩必须在 0~100 之间")
    else:
        # 第二步：分级（顺序从高到低，命中即跳出）
        if score >= 90:
            grade = "A"
            comment = "优秀，继续保持"
        elif score >= 80:
            grade = "B"
            comment = "良好，还有提升空间"
        elif score >= 70:
            grade = "C"
            comment = "中等，注意补齐短板"
        elif score >= 60:
            grade = "D"
            comment = "及格，需要多练习"
        else:
            grade = "E"
            comment = "不及格，建议重学基础"

        print("等级：", grade)
        print("评语：", comment)

        # 第三步：附加提醒（独立 if，不影响主分级）
        if score >= 60 and score < 70:
            print("提醒：刚好及格，风险较高")
        if score == 100:
            print("提醒：满分！")
        if score < 60:
            print("提醒：请尽快找老师沟通")

# 关键点复盘：
#     1) 先校验再计算，避免 int("abc") 直接抛异常；
#     2) 分级用 elif 链，保证只输出一个等级；
#     3) 附加提醒用独立 if，允许多条同时出现。

# C++ 对比：
#     int score;
#     if (!(std::cin >> score)) { std::cout << "输入非法\n"; return 1; }
#     // C++ 用 cin 的失败状态判断输入合法性，Python 用字符串方法先校验；
#     // C++ 的 else if 链与 Python 的 elif 链结构完全相同。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【案例 2】多科目成绩：判断是否全部及格
# ------------------------------------------------------------------------------
# 没有列表和循环，就先手工处理三门课。
chinese = 78
math = 92
english = 55

print("三科成绩：语文", chinese, " 数学", math, " 英语", english)

# 用 and 组合判断「全部及格」
if chinese >= 60 and math >= 60 and english >= 60:
    print("全部及格")
else:
    print("存在不及格科目")

# 用 or 判断「至少一科不及格」
if chinese < 60 or math < 60 or english < 60:
    print("至少有一科不及格")

# 定位具体是哪一科（嵌套 + elif）
if chinese < 60:
    print("不及格科目：语文", chinese)
elif math < 60:
    print("不及格科目：数学", math)
elif english < 60:
    print("不及格科目：英语", english)
else:
    print("没有不及格科目")

# 注意：上面这段只能报出「第一门」不及格的科目，
#       要报出全部不及格科目，需要循环（第 7 章）+ 列表（第 9 章）。

# 总分与平均分（第 4 章算术运算）
total = chinese + math + english
average = total / 3
print("总分：", total, " 平均分：", round(average, 2))

if average >= 85:
    print("综合评价：优秀")
elif average >= 70:
    print("综合评价：良好")
elif average >= 60:
    print("综合评价：合格")
else:
    print("综合评价：不合格")

# C++ 对比：
#     // C++ 的 round 需要 <cmath>，且要小心「round 返回 double」；
#     // Python 的 round(x, 2) 直接可用，第 4 章已用过。

print("=" * 72)
print("6.4.2 登录认证逻辑")
print("=" * 72)

# ------------------------------------------------------------------------------
# 【案例 3】基础登录：用户名 + 密码
# ------------------------------------------------------------------------------
# 模拟数据库里存的一条账号（真实项目当然不会明文存密码）
DB_USER = "admin"
DB_PASSWORD = "py123456"

input_user = input("请输入用户名：")
input_password = input("请输入密码：")

# 第一步：清洗输入（用户可能多打空格，5.6 节学过 strip）
user = input_user.strip()
password = input_password.strip()
print("收到的用户名：", repr(user))
print("收到的密码长度：", len(password))       # 不要打印明文密码

# 第二步：守卫式校验，一层层挡掉问题
if not user:
    print("用户名不能为空")
elif not password:
    print("密码不能为空")
elif user != DB_USER:
    # 安全提示：真实系统通常不区分「用户名错」和「密码错」，以免被枚举账号
    print("用户名不存在")
elif password != DB_PASSWORD:
    print("密码错误")
else:
    print("登录成功，欢迎你，", user)
    print("上次登录时间：2026-12-15 21:40")

# C++ 对比：
#     std::string user, password;
#     std::getline(std::cin, user);
#     std::getline(std::cin, password);
#     if (user.empty()) { ... } else if (password.empty()) { ... }
#     // C++ 的 getline 会把行尾的 '\r' 也读进来（Windows 文件场景），
#     // Python 的 input() 已经去掉了换行符，通常只需 strip() 处理多余空格。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【案例 4】带「账号状态」的认证
# ------------------------------------------------------------------------------
# 加入更多维度：账号是否被锁定、是否为管理员、密码是否过期。
account = "teacher01"
stored_pwd = "Teach@2026"
is_locked = False
is_admin = True
pwd_expired = False

login_user = input("请输入账号：").strip()
login_pwd = input("请输入密码：").strip()

if is_locked:
    print("账号已被锁定，请联系管理员")
elif login_user != account:
    print("账号不存在")
elif login_pwd != stored_pwd:
    print("密码错误")
elif pwd_expired:
    print("密码已过期，请先修改密码")
else:
    print("认证通过")
    if is_admin:
        print("身份：管理员，可访问全部功能")
    else:
        print("身份：普通用户，仅可访问基础功能")

# 这段代码的价值在于「顺序」：
#     锁定检查放在最前面——无论密码对不对，锁定账号都不能登录；
#     身份判断放在最后——只有前面全部通过才有必要判断。
# 顺序错误会带来安全问题（例如先校验密码，会给攻击者「密码正确」的信号）。

# C++ 对比：
#     // C++ 里同样习惯用连续 if + return 实现守卫式；
#     // 逻辑顺序的重要性与语言无关，属于「认证设计」的通用知识。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【案例 5】不做循环的「三次机会」简化版
# ------------------------------------------------------------------------------
# 真正的三次机会要循环，这里用「连续三次判断」模拟，帮助理解循环的必要性。
# 注意：本段只演示结构，实际运行会连续要求输入三次密码。
fake_user = input("（模拟重试）账号：").strip()
try_1 = input("第 1 次密码：").strip()
try_2 = input("第 2 次密码：").strip()
try_3 = input("第 3 次密码：").strip()

if try_1 == stored_pwd:
    print("第 1 次就登录成功")
elif try_2 == stored_pwd:
    print("第 2 次登录成功")
elif try_3 == stored_pwd:
    print("第 3 次登录成功")
else:
    print("三次都失败，账号已锁定")

# 看到问题了吗？
#     1) 代码重复了三遍，想改成 5 次就要再抄两遍；
#     2) 无法「提前结束」——即使第 1 次成功，后面两次输入仍会被要求。
# 这正是第 7 章要引入循环（while + break）的原因。

# C++ 对比：
#     // C++ 同样会用循环处理重试：
#     for (int i = 0; i < 3; ++i) { ... if (ok) break; }
#     // 语言无关，重复逻辑就该交给循环。

print("=" * 72)
print("6.4.3 简单菜单选择程序")
print("=" * 72)

# ------------------------------------------------------------------------------
# 【案例 6】文本菜单 + 分支分发
# ------------------------------------------------------------------------------
# 结构：先打印菜单 -> 读取选择 -> 用 if-elif-else 分发到不同功能
print("=" * 30)
print("      简易银行系统")
print("=" * 30)
print("  1. 查询余额")
print("  2. 存款")
print("  3. 取款")
print("  4. 退出")
print("=" * 30)

choice = input("请输入选项编号（1-4）：").strip()
print("你的选择：", repr(choice))

# 第一步：校验输入是数字
if not choice.isdigit():
    print("请输入数字编号")
else:
    # 第二步：转成整数再分发（必须先转，字符串 "1" 与数字 1 不同）
    code = int(choice)

    # 模拟账户数据
    balance = 1000

    if code == 1:
        print("【查询余额】当前余额：", balance, " 元")
    elif code == 2:
        amount_text = input("请输入存款金额：").strip()
        if not amount_text.isdigit():
            print("金额必须是正整数")
        else:
            amount = int(amount_text)
            print("存款成功，当前余额：", balance + amount, " 元")
    elif code == 3:
        amount_text = input("请输入取款金额：").strip()
        if not amount_text.isdigit():
            print("金额必须是正整数")
        else:
            amount = int(amount_text)
            if amount > balance:
                print("余额不足，当前余额：", balance, " 元")
            elif amount <= 0:
                print("取款金额必须大于 0")
            else:
                print("取款成功，当前余额：", balance - amount, " 元")
    elif code == 4:
        print("已退出，欢迎下次使用")
    else:
        print("无效选项，请输入 1~4")

# 关键点：
#     1) 菜单打印与分发逻辑分开，用户看得懂、代码也好改；
#     2) 先用 isdigit() 挡住非数字，再 int()，避免 ValueError；
#     3) 子功能里还能继续嵌套分支（如取款要判断余额）。
#     4) 只能执行一次 —— 想回到菜单，需要第 7 章的 while 循环。

# C++ 对比：
#     // C++ 里菜单常配 switch：
#     switch (code) {
#         case 1: ... break;
#         case 2: ... break;
#         default: std::cout << "无效选项";
#     }
#     // Python 3.10 之前没有 switch，全部用 if-elif 实现；
#     // 3.10+ 的 match 更像「模式匹配」，不是 switch 的直接替代。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【案例 7】案例中的常见错误与坑
# ------------------------------------------------------------------------------
# 坑 1：忘了 int() 转换，字符串和数字比较永远不相等
code_str = "2"
print("坑 1：'2' == 2 ?", code_str == 2)        # False

# 坑 2：isdigit() 对负数、小数都返回 False
print("坑 2：'-5'.isdigit() =", "-5".isdigit(), " '5.0'.isdigit() =", "5.0".isdigit())

# 坑 3：分层判断时把「互斥条件」写成独立 if
level_score = 85
if level_score >= 60:
    print("坑 3：及格")
if level_score >= 80:
    print("坑 3：良好")
print("      -> 85 分两条都打印了，需要时请改用 elif 链")

# 坑 4：在分支里给变量赋值，却漏掉某个分支
status = ""
if level_score >= 90:
    status = "A"
elif level_score >= 80:
    status = "B"
print("坑 4：status =", status, "（85 分命中 B；若改成 65 分，两个条件都不成立，")
print("      status 会保持初始的空字符串，这就是漏写 else 的隐患）")

# C++ 对比：
#     坑 1 在 C++ 里是编译错误（类型不匹配），Python 只是静默返回 False，
#     所以 Python 更需要靠 isdigit() 这类显式校验来兜住问题。

print("=" * 72)
print("本节小结")
print("=" * 72)
print("1. 成绩分级：先校验输入 -> 再 elif 分级 -> 最后独立 if 加提醒，三层结构清晰；")
print("2. 多科目判断：全部及格用 and，任一不及格用 or，定位具体科目靠嵌套；")
print("3. 登录认证：守卫式顺序最关键——先查锁定，再查账号，最后查密码；")
print("4. 重复的「多次机会」代码暴露出无循环的局限，第 7 章用 while 重写；")
print("5. 菜单程序 = 打印菜单 + 校验输入 + if-elif 分发，子功能内部可继续嵌套；")
print("6. 所有 input() 都是字符串，比较前要 strip()，算术前要 int()，并用 isdigit() 兜底。")
