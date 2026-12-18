# -*- coding: utf-8 -*-
"""
================================================================================
第 4 章 运算符与表达式
4.6 表达式综合应用
================================================================================
本节包含：
    4.6.1 数值表达式
    4.6.2 逻辑判断表达式
    4.6.3 输入、计算、输出综合实现

运行提示：
    4.6.3 中有几处 input()，运行后会等待输入，按提示输入并回车即可。
    若在编辑器里运行没有任何反应，说明程序正在等待你输入。

语法边界说明：
    只使用第 3、4 章已讲语法，不出现分支、循环、函数、列表字典等后续内容。
    本节只「计算并输出结果」，真正的分支判断留给第 6 章。
================================================================================
"""

print("=" * 72)
print("4.6.1 数值表达式")
print("=" * 72)

# ------------------------------------------------------------------------------
# 【知识点 1】把公式翻译成 Python 表达式
# ------------------------------------------------------------------------------
# 写复杂表达式的三个步骤：
#     (1) 先写出数学公式；
#     (2) 把符号逐个换成 Python 运算符（× 变 *，÷ 变 /，^ 变 **）；
#     (3) 用括号把「整体」圈起来，避免优先级错误。

# 例 1：圆面积 S = π r²
radius = 3.0
pi = 3.14159
area = pi * radius ** 2
print(f"半径 {radius} 的圆面积：{area:.4f}")

# 例 2：圆柱体积 V = π r² h
height = 10.0
volume = pi * radius ** 2 * height
print(f"圆柱体积：{volume:.4f}")

# 例 3：两点间距离 d = √((x²-x¹)² + (y²-y¹)²)
x1, y1 = 0.0, 0.0
x2, y2 = 3.0, 4.0
dx = x2 - x1
dy = y2 - y1
distance = (dx ** 2 + dy ** 2) ** 0.5        # 平方再开 0.5 次方
print(f"两点距离：{distance}")

# C++ 对比：
#     double area = M_PI * std::pow(radius, 2);
#     double distance = std::sqrt(std::pow(dx, 2) + std::pow(dy, 2));
#     // C++ 需要 <cmath> 的 pow/sqrt；
#     // Python 用 ** 就能算幂和开方，无需导入模块。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 2】把「数学写法」翻译成「程序写法」时的陷阱
# ------------------------------------------------------------------------------
# 陷阱 1：C++ 的整数除法习惯
#     公式：(a + b) / 2 求平均
a, b = 7, 8
print("Python 平均：", (a + b) / 2)            # 7.5（正确）

# C++ 对比：
#     int a = 7, b = 8;
#     (a + b) / 2;        // 7（整数除法，丢小数）
#     // C++ 必须写 (a + b) / 2.0
#     // Python 的 / 是真除法，反而不用改，这就是两者习惯差异。

# 陷阱 2：幂运算的符号不是 ^
side = 5
print("正方形面积（正确）：", side ** 2)        # 25
print("用 ^ 的错误结果：", side ^ 2)            # 7（这是位异或！）

# 陷阱 3：负号与幂的优先级
print("-3 ** 2 =", -3 ** 2)                    # -9，等价 -(3**2)
print("(-3) ** 2 =", (-3) ** 2)                # 9
print("想要什么就加括号，永远不亏")

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 3】金融与生活计算
# ------------------------------------------------------------------------------
# 复利：本息 = 本金 × (1 + 年利率) ^ 年数
principal = 50000.0
annual_rate = 0.035
years = 3
final_amount = principal * (1 + annual_rate) ** years
interest = final_amount - principal
print(f"本金 {principal:.2f} 元，存 {years} 年，年利率 {annual_rate:.1%}")
print(f"到期本息 {final_amount:.2f} 元，利息 {interest:.2f} 元")

# BMI：体重(kg) / 身高(m)²
weight_kg = 68.5
height_m = 1.75
bmi = weight_kg / height_m ** 2
print(f"BMI = {bmi:.2f}")

# 房贷月供（等额本息）：
#     月供 = 本金 × 月利率 × (1+月利率)^期数 / ((1+月利率)^期数 - 1)
loan = 1000000.0
monthly_rate = 0.0049
months = 360
factor = (1 + monthly_rate) ** months
monthly_payment = loan * monthly_rate * factor / (factor - 1)
print(f"贷款 {loan:.0f} 元，{months} 期，月供约 {monthly_payment:.2f} 元")

# C++ 对比：
#     double final = principal * std::pow(1 + rate, years);
#     // 公式结构与 Python 完全一致，只是幂函数换成 std::pow。

print("=" * 72)
print("4.6.2 逻辑判断表达式")
print("=" * 72)

# ------------------------------------------------------------------------------
# 【知识点 4】把业务规则翻译成布尔表达式
# ------------------------------------------------------------------------------
# 规则：会员（is_member）且订单金额 >= 100，或者持有优惠券（has_coupon），可享折扣。
is_member = True
order_amount = 128.0
has_coupon = False
can_discount = (is_member and order_amount >= 100) or has_coupon
print("订单金额：", order_amount)
print("可以打折：", can_discount)                    # True

# 规则：18 <= 年龄 <= 60 且 没有不良记录，可以贷款
age = 30
has_bad_record = False
can_loan = (18 <= age <= 60) and (not has_bad_record)
print("可以贷款：", can_loan)                        # True

# C++ 对比：
#     bool can_discount = (is_member && order_amount >= 100) || has_coupon;
#     bool can_loan = (18 <= age && age <= 60) && !has_bad_record;
#     // 第二行 C++ 必须拆成两个比较，Python 可以直接写区间。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 5】用中间变量把复杂条件拆开（强烈推荐）
# ------------------------------------------------------------------------------
# 一个长表达式即使逻辑正确，也难读、难改、难排查。
# 拆成有名字的中间变量，让代码自己解释自己。
username = "admin"
password = "123456"
captcha_input = "8F2C"
captcha_expected = "8F2C"
login_attempts = 2
max_attempts = 3
account_locked = False

username_ok = username != ""
password_ok = len(password) >= 6
captcha_ok = captcha_input == captcha_expected
attempts_left = max_attempts - login_attempts > 0

can_login = username_ok and password_ok and captcha_ok and attempts_left and (not account_locked)

print("用户名合法：", username_ok)
print("密码长度合法：", password_ok)
print("验证码正确：", captcha_ok)
print("还有尝试次数：", attempts_left)
print("账号未锁定：", not account_locked)
print("最终能否登录：", can_login)

# C++ 对比：
#     bool can_login = username_ok && password_ok && captcha_ok
#                   && attempts_left && !account_locked;
#     // 拆中间变量的做法与 C++ 完全一致，属于通用的可读性技巧。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 6】常见业务判断表达式模板
# ------------------------------------------------------------------------------
score = 82
print("成绩等级判断条件（结果会在第 6 章用 if 变成分支）：")
print("  优秀（>=90）：", score >= 90)
print("  良好（80~89）：", 80 <= score < 90)
print("  及格（60~79）：", 60 <= score < 80)
print("  不及格（<60）：", score < 60)

price = 59.9
print("是否包邮（满 99 或会员）：", price >= 99 or is_member)

year = 2024
is_leap = (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)
print(f"{year} 年是闰年吗：{is_leap}")

# C++ 对比：
#     bool is_leap = (year % 4 == 0 && year % 100 != 0) || (year % 400 == 0);
#     // 闰年判断是两门语言里都经典的「运算符 + 优先级」练习。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 7】真值判断与显式比较的选择
# ------------------------------------------------------------------------------
# 对于本身就是布尔值的变量，直接写变量名即可，不必 == True / == False。
is_vip = True
print("显式写法 is_vip == True：", is_vip == True)
print("简洁写法 is_vip        ：", is_vip)
print("取反写法 not is_vip     ：", not is_vip)

# 但对于「非布尔」的值，判断前要清楚它的真值规则：
count = 0
print("count 为 0 时的真值：", bool(count))       # False
nickname = ""
print("空昵称的真值：", bool(nickname))           # False

# C++ 对比：
#     if (is_vip) { }             // 直接判断，和 Python 一致
#     // C++ 里 int count = 0; if (count) 也是 false，规则一致；
#     // 但 std::string 必须写 !nickname.empty()。

print("=" * 72)
print("4.6.3 输入、计算、输出综合实现")
print("=" * 72)

# ------------------------------------------------------------------------------
# 【知识点 8】完整套路：输入 -> 转换 -> 计算 -> 输出
# ------------------------------------------------------------------------------
# 这是所有交互式程序的最小骨架，后面第 6、7 章只是往里面加分支和循环。
#
# 步骤 1：输入（input 返回 str）
product_name = input("请输入商品名称：")
unit_price_text = input("请输入单价（元）：")
quantity_text = input("请输入数量：")
discount_text = input("请输入折扣（例如 0.9 表示 9 折，无折扣输入 1）：")

# 步骤 2：转换（注意都要显式转换）
unit_price = float(unit_price_text)
quantity = int(quantity_text)
discount = float(discount_text)

# 步骤 3：计算（用中间变量表达每一步，便于检查）
subtotal = unit_price * quantity
discounted = subtotal * discount
tax = discounted * 0.13
total = discounted + tax

# 步骤 4：输出（f-string 控制格式）
print("-" * 44)
print(f"商品名称：{product_name}")
print(f"单价：{unit_price:.2f} 元 × 数量：{quantity}")
print(f"小计：{subtotal:.2f} 元")
print(f"折扣：{discount:.0%}，折后：{discounted:.2f} 元")
print(f"税额（13%）：{tax:.2f} 元")
print(f"应付总额：{total:.2f} 元")
print("-" * 44)

# C++ 对比：
#     std::string name; double price; int qty; double discount;
#     std::cin >> name >> price >> qty >> discount;
#     double subtotal = price * qty;
#     printf("应付总额：%.2f 元\n", subtotal * discount * 1.13);
#     // C++ 的 cin 自带类型解析，Python 必须自己转换；
#     // C++ 通常直接写一行公式，Python 更鼓励拆中间变量便于调试。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 9】第二个综合例子：时间换算 + 逻辑判断
# ------------------------------------------------------------------------------
# 输入秒数，换算成「天 时 分 秒」，并判断是否超过一天。
total_seconds_text = input("请输入一个秒数：")
total_seconds = int(total_seconds_text)

days = total_seconds // 86400
remain_after_days = total_seconds % 86400
hours = remain_after_days // 3600
remain_after_hours = remain_after_days % 3600
minutes = remain_after_hours // 60
seconds = remain_after_hours % 60

print(f"{total_seconds} 秒 = {days} 天 {hours} 小时 {minutes} 分 {seconds} 秒")
print("是否超过一天：", total_seconds > 86400)
print("是否正好整数天：", total_seconds % 86400 == 0)

# C++ 对比：
#     int days = total / 86400;
#     int hours = total % 86400 / 3600;
#     // C++ 的 % 与 / 对正数结果相同；
#     // 但如果输入负数，Python 的 // 和 % 会按 floor 计算，结果与 C++ 不同（见 4.1 节）。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 10】第三个综合例子：成绩统计（只用表达式）
# ------------------------------------------------------------------------------
chinese_text = input("语文成绩：")
math_text = input("数学成绩：")
english_text = input("英语成绩：")

chinese = float(chinese_text)
math = float(math_text)
english = float(english_text)

sum_score = chinese + math + english
average_score = sum_score / 3

print(f"总分：{sum_score:.1f}，平均分：{average_score:.2f}")
print("三科是否都及格：", chinese >= 60 and math >= 60 and english >= 60)
print("平均分是否达到 85：", average_score >= 85)
# 用比较表达式判断「谁最高」，不需要分支也能得出结论
print("数学是最高分吗：", math >= chinese and math >= english)
print("语文严格高于其他两科吗：", chinese > math and chinese > english)

# C++ 对比：
#     double highest = std::max(chinese, std::max(math, english));
#     bool math_is_top = (math >= chinese && math >= english);
#     // 求最大值 C++ 用 std::max；Python 用内置 max(a, b, c)（第 11 章会讲），
#     // 本节只做「是否最高」的判断，因此不需要求最大值函数。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 11】表达式书写的三条规范
# ------------------------------------------------------------------------------
# 1) 宁可多写中间变量，也不要写「一行超长公式」
# 2) 涉及优先级不确定的地方，一律加括号
# 3) 同一行里不要混用过多运算符，拆成几步

# 反例（能跑，但难读）：
bad_value = 100 * 1.13 * 0.9 - 20 + 5 * 2
print("反例结果：", bad_value)

# 正例（清晰）：
base = 100
with_tax = base * 1.13
with_discount = with_tax * 0.9
after_coupon = with_discount - 20
bonus = 5 * 2
final = after_coupon + bonus
print("正例结果：", final)

# C++ 对比：
#     // 可读性规范与语言无关，C++ 项目里同样要求「一行只做一件事」。

print("=" * 72)
print("本节小结")
print("=" * 72)
print("1. 数值表达式先写公式，再换运算符，最后用括号兜底；")
print("2. 幂用 **（不是 ^），负号与幂混用时必须加括号；")
print("3. 逻辑表达式把业务规则翻译成布尔代数，复杂条件要拆中间变量；")
print("4. 交互程序固定四步：输入 -> 转换 -> 计算 -> 格式化输出；")
print("5. 表达式宁可多拆几行，也不要写一行超长公式。")
