# -*- coding: utf-8 -*-
"""
================================================================================
第 17 章 基础规范与良好习惯
17.1 可读性优先原则
================================================================================
本节包含：
    17.1.1 命名规范
    17.1.2 缩进、空格与空行
    17.1.3 表达式书写清晰化

语法边界说明：
    本章是总结章，允许使用第 3~16 章的全部语法（函数、类、模块、异常、文件）。
    但本节讲的不是「新语法」，而是「写法约定」：
        · PEP 8 是风格建议，不是语法强制，违反它代码照样能跑，只是难读；
        · 本节反例都是能正常运行的真实代码，运行结果会打印出来对比；
          只在注释里出现的错误写法一律标注「不运行」。
    本节不使用测试框架、不使用装饰器（@classmethod / @staticmethod 除外）、
    不引入任何第三方库。
================================================================================
"""

print("=" * 72)
print("17.1.1 命名规范")
print("=" * 72)

# ------------------------------------------------------------------------------
# 【知识点 1】变量与函数：小写字母 + 下划线（snake_case）
# ------------------------------------------------------------------------------
# PEP 8 对命名的总表：
#     变量 / 函数 / 模块名 -> snake_case（全小写，下划线连接）
#     类名                 -> PascalCase（大驼峰，见知识点 2）
#     常量                 -> UPPER_CASE（全大写，见知识点 2）
#
# 反例（只写在注释里，不运行）：
#     userName = "张三"     # 驼峰：C++ / Java 习惯，Python 里一眼就"外来"
#     iAge = 30             # 匈牙利命名：动态类型语言里前缀毫无意义
#     a = 100               # 单字母：作用域一大就彻底失去含义
user_name = "张三"
user_age = 30
unit_price = 100.0
order_count = 3


def calc_total_price(price, count):
    """函数名 = 动词 + 名词：看到名字就知道干什么、返回什么。"""
    return price * count


print("user_name =", user_name, " user_age =", user_age)          # 张三 30
print("calc_total_price(100.0, 3) =", calc_total_price(unit_price, order_count))  # 300.0
print("驼峰 userName / calcTotalPrice   蛇形 user_name / calc_total_price")

# C++ 对比：
#     // C++ 没有唯一官方风格，命名随团队/框架而变，编译器同样不检查：
#     //   Google C++ Style：变量 user_name、成员 user_name_（尾部下划线）
#     //   Qt / MFC：userName（驼峰）、m_strUserName（匈牙利命名，前缀标类型）
#     // Python 只有一套官方答案（PEP 8）：C++ 生态风格多元，Python 生态风格统一。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 2】类名用大驼峰，常量用全大写
# ------------------------------------------------------------------------------
# 口诀：「谁是人名谁就大写开头」——类像名词用 PascalCase，
# 常量是约定用 UPPER_CASE，其余（变量、函数、模块）全部小写。
MAX_RETRY = 3
DISCOUNT_RATE = 0.9


class OrderRecord:
    """类名大驼峰：每个单词首字母大写，不加下划线。"""

    def __init__(self, order_id, amount):
        self.order_id = order_id
        self.amount = amount

    def describe(self):
        """方法名依然小写下划线，只有「类名」才驼峰。"""
        return "订单 " + self.order_id + " 金额 " + str(self.amount)


record = OrderRecord("A1001", 199.0)
print(record.describe())                              # 订单 A1001 金额 199.0
print("MAX_RETRY =", MAX_RETRY, " 折后金额 =", record.amount * DISCOUNT_RATE)  # 3 179.1
# Python 没有 const，全大写只是「给读者看的告示牌」，你依然能改掉它。

# C++ 对比：
#     // C++ 用语言机制保证只读，改了就编译不过：
#     constexpr int kMaxRetry = 3;          // Google 风格常量前缀 k
#     // 差异：C++ 靠编译器守这条线，Python 只能靠「全大写 + code review」。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 3】避免 a / b / tmp / data 这类「无信息名字」
# ------------------------------------------------------------------------------
# 判断标准：把变量名读出来，能不能替代一行注释？
# 反例：能跑，但读不懂（求平均分）
a = [88, 59, 92]
b = 0
for c in a:
    b += c
d = b / len(a)
print("反例结果：", round(d, 1))            # 79.7

# 正例：同样逻辑，名字自带解释
scores = [88, 59, 92]
total = 0
for score in scores:
    total += score
average_score = total / len(scores)
print("正例结果：", round(average_score, 1))    # 79.7

# tmp 的合理边界：只在小到一眼看完的作用域里；Python 通常连 tmp 都不用，
# 直接元组交换：left, right = right, left

# C++ 对比：
#     // C++ 工程代码同样禁止 a/b/c，虽然 IDE 能跳转定义：
#     //   double avg = std::accumulate(scores.begin(), scores.end(), 0.0) / scores.size();
#     // 差异：C++ 的短名字多出现在"三行模板/循环"里，Python 的短名字更容易活到 50 行外。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 4】布尔值用 is_ / has_ / can_ 开头
# ------------------------------------------------------------------------------
# 好名字应该能直接填进 if 的括号里读通顺：
#     if is_active:        "如果是活跃的"      if has_permission:  "如果有权限"
# 反例 flag / status / ok：读者必须翻定义才知道它代表什么；
# 另外别用否定式命名（is_not_ready），否则 if not is_not_ready 会双重否定。
user = {"name": "李四", "active": True, "roles": ["admin"]}


def is_active(user):
    return user["active"]


def has_role(user, role):
    return role in user["roles"]


def can_edit(user):
    return is_active(user) and has_role(user, "admin")


print("is_active(user) =", is_active(user))                    # True
print("has_role(user, 'guest') =", has_role(user, "guest"))    # False
print("can_edit(user) =", can_edit(user))                      # True

# C++ 对比：
#     // C++ 同样流行 IsXxx() / HasXxx()，但按 Google 风格函数名是大驼峰：
#     //   bool IsActive() const;      // C++        bool is_active(user);   // Python
#     // 老代码常见匈牙利命名：BOOL bActive; BOOL m_bEnabled;（b 表示 bool）
#     // 「布尔名字要能被 if 直接读通」这条规则两门语言完全通用。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 5】循环变量 i / j 的合理使用边界
# ------------------------------------------------------------------------------
# i / j 不是不能用，而是只在下标本身没有业务含义时用：
#     纯下标遍历 -> i、j 可以；元素有含义 -> 用元素名；
#     嵌套超过两层或循环体很长 -> 一律改 row / col。
matrix = [[1, 2, 3], [4, 5, 6]]

visited_i = []
for i in range(len(matrix)):
    for j in range(len(matrix[i])):
        visited_i.append(matrix[i][j])
print("i / j 下标遍历：", visited_i)             # [1, 2, 3, 4, 5, 6]

visited_name = []
for row in range(len(matrix)):
    for col in range(len(matrix[row])):
        visited_name.append(matrix[row][col])
print("row / col 结果相同：", visited_name == visited_i)    # True

# 反例：内外层共用 i，外层的进度被内层覆盖（能跑，但结果是错的）
print("反例：内外层共用 i，三轮的 i 都变成 1")
for i in range(3):
    for i in range(2):
        pass
    print("  本轮结束后 i =", i)          # 三轮都打印 1，外层进度丢了

# C++ 对比：
#     // C++ 里内层重复声明同名变量，编译器会给出 -Wshadow 警告：
#     //   for (int i = 0; i < 3; ++i) for (int i = 0; i < 2; ++i) {}
#     // Python 没有块级作用域、也没有 shadow 警告，只能靠命名自律。

print("=" * 72)
print("17.1.2 缩进、空格与空行")
print("=" * 72)

# ------------------------------------------------------------------------------
# 【知识点 6】缩进用 4 个空格，永不混用制表符
# ------------------------------------------------------------------------------
# 这是 Python 唯一「带语法含义」的排版规则：缩进决定代码块归属。
#     · PEP 8 规定每层 4 个空格，禁止 Tab 与空格混用；
#     · 混用直接抛 TabError（IndentationError 的子类）。
#
# 反例（不运行）：
#     if True:
#     \tprint("Tab 缩进")
#         print("空格缩进")     # TabError: inconsistent use of tabs and spaces


def describe_level(score):
    if score >= 60:             # 第 1 层：4 空格
        if score >= 90:         # 第 2 层：8 空格
            return "优秀"       # 第 3 层：12 空格
        return "及格"
    return "不及格"


print("95 ->", describe_level(95), " 75 ->", describe_level(75),
      " 50 ->", describe_level(50))      # 优秀 及格 不及格

# 括号内续行用「悬挂缩进」：与上一行首元素对齐，或整体再缩 4 格。
numbers = [
    10, 20, 30,
]
print("多行列表：", numbers)              # [10, 20, 30]

# C++ 对比：
#     // C++ 缩进不影响编译，社区主流是 2 空格（Google）或 4 空格，靠 .clang-format 统一。
#     // 差异：C++ 缩进错了只是难看；Python 缩进错了程序根本跑不起来，
#     //       所以 4 空格在 Python 是硬约定，在 C++ 只是团队偏好。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 7】运算符两侧要空格，逗号后面要空格
# ------------------------------------------------------------------------------
# 空格解决的是「扫描速度」：人眼靠空隙切词，没有空隙就得逐字符读。
# 反例（能跑但难读）：total=price*count*(1+tax_rate)
price = 12.5
count = 4
tax_rate = 0.06
total = price * count * (1 + tax_rate)
print("total =", round(total, 2))        # 53.0

# 补充规则：逗号/冒号后加一个空格；函数调用括号前不留空格；
#           默认参数的等号两侧不留空格（def f(a, b=1)）。
records = {"a": 1, "b": 2}               # 反例 {"a":1,"b":2}
print("字典：", records)                  # {'a': 1, 'b': 2}


def format_point(x, y, unit="m"):
    return "(" + str(x) + ", " + str(y) + ") " + unit


print("format_point(1, 2, 'cm') =", format_point(1, 2, "cm"))   # (1, 2) cm

# C++ 对比：
#     // Google C++ Style 同样要求二元运算符两侧空格、逗号后空格：
#     //   int total = price * count * (1 + tax_rate);
#     // 但 C++ 多一个永不停歇的争论：星号贴类型还是贴变量名
#     //   int* p;  vs  int *p;  vs  int * p;   —— Python 没有指针，争论消失。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 8】空行的三种层级：2 行 / 1 行 / 0 行
# ------------------------------------------------------------------------------
# PEP 8 空行规则（空行是段落呼吸，也是给读者的分块信号）：
#     顶层函数之间、顶层类之间   -> 空 2 行
#     类内部的方法之间           -> 空 1 行
#     函数内的不同逻辑段之间     -> 空 1 行
#     关系紧密的几行             -> 不空行
# 下面这段代码本身就是示范：


def load_numbers():
    """顶层函数：与下面的函数之间空 2 行。"""
    return [3, 1, 4, 1, 5]


def summarize(numbers):
    """同样是顶层函数。"""
    total = sum(numbers)
    return len(numbers), total


class Report:
    """类之间也空 2 行；类内方法之间空 1 行。"""

    def __init__(self, name):
        self.name = name

    def title(self):
        return "报告：" + self.name


number_count, number_sum = summarize(load_numbers())
print("个数 =", number_count, " 总和 =", number_sum)     # 个数 = 5  总和 = 14
print(Report("月度").title())                            # 报告：月度

# C++ 对比：
#     // C++ 头文件里声明之间通常不空行（一行一个声明，块状排列）；
#     // 实现文件里函数之间空 1 行更常见，Google 风格也是空 1 行。
#     // 差异：Python 用 2 个空行强调「这是模块级的独立单元」，
#     //       因为 Python 的模块就是函数的集合，函数是第一等公民。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 9】行宽：79 还是 88？关键在团队统一
# ------------------------------------------------------------------------------
# 两个数字的来历：79 是 PEP 8 原始建议（终端 80 列留 1 列），
# 88 是 Black 格式化工具的默认值（理由是屏幕更宽）。选一个并全项目统一。
long_message = "订单 A1001 的客户张三于 2026 年 12 月提交退款申请，等待审核。"
print("这行中文长度：", len(long_message))       # 39

# 超长时优先用括号换行，字符串本身可以隐式拼接：
refund_reason = (
    "订单 A1001 的客户张三要求退款，"
    "原因是外包装破损，"
    "客服已确认并进入审核流程。"
)
print(refund_reason)
# 订单 A1001 的客户张三要求退款，原因是外包装破损，客服已确认并进入审核流程。

# C++ 对比：
#     // Google C++ Style 上限 80 列，字符串跨行靠相邻字面量拼接（和 Python 一样）：
#     //   const char* s = "第一段" "第二段";
#     // 差异：C++ 行宽由 .clang-format 强制，Python 由 black / ruff 强制。

print("=" * 72)
print("17.1.3 表达式书写清晰化")
print("=" * 72)

# ------------------------------------------------------------------------------
# 【知识点 10】一行只写一个语句，不用分号串起来
# ------------------------------------------------------------------------------
# 分号在 Python 里几乎只出现在交互式命令行中：
#     调试时断点难定位、git diff 里一行改动影响三处。
a = 1; b = 2; c = a + b          # 反例：合法，但不推荐
print("分号写法：", c)            # 3

a = 1
b = 2
c = a + b
print("分行写法：", c)            # 3

# 但要区分「一个语句管多个变量」——同时赋值是推荐的：
width, height = 3, 4
print("width =", width, " height =", height)      # width = 3  height = 4

# C++ 对比：
#     // C++ 一行多语句同样合法：int a = 1, b = 2;
#     // 而且 C++ 的 for 头部天生是「三个语句挤一行」：
#     //   for (int i = 0; i < n; ++i)
#     // Python 的 for 只能遍历，没有这种挤法，用 range 表达次数。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 11】换行用括号，不要用反斜杠
# ------------------------------------------------------------------------------
# 反斜杠是 Python 的显式续行符，但它很脆：行尾不能有任何字符（空格、注释），
# 而空格在编辑器里看不见，属于「隐形的雷」。
# 正确做法：用一对括号把表达式包起来，括号内可自由换行、还能写注释。
total_price = (
    100         # 商品 A
    + 200       # 商品 B
    + 300       # 商品 C
)
print("括号换行求和：", total_price)       # 600

# 反例（不运行）：反斜杠后跟了空格 -> 语法错误
#     total = 100 + \
#             200 + \        ← 行尾有空格就报 unexpected character
#             300

# C++ 对比：
#     // C++ 同样用反斜杠续行，同样怕行尾空格，工程代码也偏好括号：
#     //   int total = (100 + 200 + 300);
#     // 差异：C++ 有分号标示语句结束，反斜杠出问题容易发现；
#     //       Python 没有分号兜底，所以 PEP 8 直接建议「一律用括号」。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 12】复杂条件：加括号 + 起名字
# ------------------------------------------------------------------------------
# 一个条件里出现 4 个以上子条件时，读者工作记忆就撑不住了。两个动作：
#     1) 用括号显式表达优先级（别指望读者记住 and 比 or 优先）；
#     2) 把子条件起成有含义的变量（命名即注释）。


def can_get_discount_bad(user, amount):
    """反例：一行到底，必须逐字分析优先级。"""
    return user["level"] == "gold" and amount >= 300 or user["order_count"] == 0


def can_get_discount(user, amount):
    """正例：拆条件 -> 命名 -> 组合。"""
    is_vip = user["level"] == "gold"
    is_big_order = amount >= 300
    is_first_order = user["order_count"] == 0
    return (is_vip and is_big_order) or is_first_order


buyer = {"level": "gold", "order_count": 5}
newbie = {"level": "normal", "order_count": 0}
print("老客户买 400 元：", can_get_discount(buyer, 400))      # True
print("老客户买 200 元：", can_get_discount(buyer, 200))      # False
print("新客户买 200 元：", can_get_discount(newbie, 200))     # True
print("两种写法结果一致：",
      can_get_discount_bad(buyer, 400) == can_get_discount(buyer, 400))    # True

# C++ 对比：
#     // C++ 里同样的条件一般也拆成命名中间量：
#     //   const bool is_vip = (user.level == "gold");
#     //   return (is_vip && is_big) || is_first;
#     // 差异：&& / || / ! 对应 and / or / not；但 Python 的 and/or 返回
#     //       「操作数本身」而不是 bool（能写 name = name or "匿名"）。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 13】链式比较：0 <= score <= 100 是 Python 的独门写法
# ------------------------------------------------------------------------------
# 语义等价于 (0 <= score) and (score <= 100)，中间那个表达式只求值一次。
score = 85
print("0 <= score <= 100   :", 0 <= score <= 100)             # True
print("等价的 and 写法      :", 0 <= score and score <= 100)    # True
print("越界 -1             :", 0 <= -1 <= 100)                # False
print("越界 120            :", 0 <= 120 <= 100)               # False

# 但别滥用：a < b > c 合法（等于 a < b and b > c），读起来却像箭头，不建议。

# C++ 对比：
#     // C++ 没有链式比较，必须写两遍：if (score >= 0 && score <= 100)
#     // 而且 C++ 有经典坑（结果恒为真，只有 warning）：
#     //   if (0 <= score <= 100) {}    // 等价于 (0 <= score) <= 100，即 true <= 100
#     // 同样的写法在 Python 里是真正的区间判断——C++ 转 Python 最反差的语法点之一。

print("=" * 72)
print("本节小结")
print("=" * 72)
print("1. 命名统一按 PEP 8：变量/函数/模块用 snake_case，类名 PascalCase，常量全大写；")
print("2. 布尔值用 is_ / has_ / can_ 开头，让名字能直接填进 if 的括号读通顺；")
print("3. 拒绝 a / b / tmp / data 这类无信息名字，命名即注释；tmp 只在小作用域里用；")
print("4. i / j 只在「下标无业务含义」时用，绝不在内层复用外层循环变量；")
print("5. 缩进固定 4 空格、禁止 Tab 混用；Python 里缩进是语法，C++ 里只是排版；")
print("6. 运算符两侧、逗号之后各留一个空格；顶层函数/类之间空 2 行，方法之间空 1 行；")
print("7. 行宽 79 与 88 都可以，关键是全项目统一；断行用括号，不用反斜杠；")
print("8. 一行一个语句；复杂条件拆成有名字的布尔变量并加括号；区间判断用 0 <= x <= 100。")
