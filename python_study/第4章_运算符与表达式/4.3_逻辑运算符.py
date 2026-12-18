# -*- coding: utf-8 -*-
"""
================================================================================
第 4 章 运算符与表达式
4.3 逻辑运算符
================================================================================
本节包含：
    4.3.1 and
    4.3.2 or
    4.3.3 not

语法边界说明：
    只使用第 3、4 章已讲语法，不出现分支、循环、函数、列表字典等后续内容。
    （第 6 章会把这里的逻辑表达式放进 if 里，本节只观察表达式的结果。）
================================================================================
"""

print("=" * 72)
print("4.3.0 前置知识：什么是「真值」")
print("=" * 72)

# ------------------------------------------------------------------------------
# 【知识点 1】逻辑运算的判断依据是「真值（truthiness）」而不是 bool 类型
# ------------------------------------------------------------------------------
# Python 允许任何对象参与逻辑运算，判断规则是：
#     「空/零/无」为假：0、0.0、""、None、False
#     其他为真
print("bool(0)     ->", bool(0))          # False
print("bool(0.0)   ->", bool(0.0))        # False
print("bool('')    ->", bool(""))         # False
print("bool(None)  ->", bool(None))       # False
print("bool(False) ->", bool(False))      # False

print("bool(1)     ->", bool(1))          # True
print("bool(-5)    ->", bool(-5))         # True
print("bool('0')   ->", bool("0"))        # True  ！非空字符串即真
print("bool(' ')   ->", bool(" "))        # True  空格也算非空

# C++ 对比：
#     if (0)      { }        // false，非零即真
#     if (-5)     { }        // true
#     std::string s = "";
#     if (s)      { }        // 编译错误！std::string 不能隐式转 bool
#     if (!s.empty()) { }    // C++ 必须显式判空
#     // Python 里 if s: 就等于「非空判断」，这是相比 C++ 最大的便利。

print("=" * 72)
print("4.3.1 and（逻辑与）")
print("=" * 72)

# ------------------------------------------------------------------------------
# 【知识点 2】and 的基本规则
# ------------------------------------------------------------------------------
# 只有两边都为真，结果才为真。
print("True  and True  ->", True and True)       # True
print("True  and False ->", True and False)      # False
print("False and True  ->", False and True)      # False
print("False and False ->", False and False)     # False

# 数字版本（非零即真）
print("1 and 1 ->", 1 and 1)                     # 1
print("1 and 0 ->", 1 and 0)                     # 0
print("0 and 5 ->", 0 and 5)                     # 0

# C++ 对比：
#     bool r = (true && true);        // true
#     // C++ 用 &&，Python 用 and（全小写单词），不能用 &&。
#     // 写 && 在 Python 里会直接 SyntaxError。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 3】and 返回的是「操作数本身」，不是 True/False
# ------------------------------------------------------------------------------
# 规则：从左往右找第一个「假值」，找到就返回它；
#      如果全都是真值，返回最后一个操作数。
print("'a' and 'b'  ->", repr("a" and "b"))      # 'b'   都真，返回最后一个
print("'' and 'b'   ->", repr("" and "b"))       # ''    遇到假值，返回它
print("'a' and ''   ->", repr("a" and ""))       # ''
print("0 and 'x'    ->", repr(0 and "x"))        # 0
print("1 and 2 and 3->", repr(1 and 2 and 3))    # 3

# 这个特性常用于「取值 + 校验」：
name = "张三"
print("name 有值就取标记字符串：", repr(name and "已填写姓名"))

# C++ 对比：
#     bool r = a && b;                // 结果一定是 bool（true/false）
#     // C++ 的 && 不能返回操作数本身，想「返回 a 或 b」只能用三元：
#     //     auto r = a ? a : b;

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 4】短路求值：右边可能根本不执行
# ------------------------------------------------------------------------------
# 左边已经是假值时，and 不会再看右边，这叫「短路」。
print("False and True ->", False and True)       # False，右边没算
print("0 and (1 / 0) 演示：")
print("  下面这行不会报除零错误，因为左边 0 已经短路：")
print("  结果 =", 0 and (1 / 0))

# 反过来，左边为真时右边必须执行，所以会真的触发除零错误：
# print(1 and (1 / 0))        # ZeroDivisionError: division by zero

# C++ 对比：
#     bool r = (false && (1 / 0));    // C++ 同样短路，不会除零
#     // 短路规则两门语言一致，这也是写「先判空再取值」的前提：
#     //     if (obj && obj->ready())

print("=" * 72)
print("4.3.2 or（逻辑或）")
print("=" * 72)

# ------------------------------------------------------------------------------
# 【知识点 5】or 的基本规则
# ------------------------------------------------------------------------------
# 只要有一边为真，结果就为真。
print("True  or True  ->", True or True)         # True
print("True  or False ->", True or False)        # True
print("False or True  ->", False or True)        # True
print("False or False ->", False or False)       # False

# 数字版本
print("0 or 0 ->", 0 or 0)                       # 0
print("0 or 5 ->", 0 or 5)                       # 5
print("3 or 5 ->", 3 or 5)                       # 3

# C++ 对比：
#     bool r = (a || b);              // C++ 用 ||，Python 用 or。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 6】or 返回的是「第一个真值」，全假则返回最后一个
# ------------------------------------------------------------------------------
print("'a' or 'b'   ->", repr("a" or "b"))       # 'a'  左边为真，直接返回
print("'' or 'b'    ->", repr("" or "b"))        # 'b'
print("0 or 0 or 7  ->", repr(0 or 0 or 7))      # 7
print("None or ''   ->", repr(None or ""))       # ''   全假，返回最后一个

# 最常用的模式：给变量提供「默认值」
user_nickname = ""
display_name = user_nickname or "匿名用户"
print("展示名称：", display_name)                # 匿名用户

config_timeout = 0
timeout = config_timeout or 30
print("超时时间：", timeout)                     # 30

# C++ 对比：
#     std::string name = nickname.empty() ? "匿名用户" : nickname;
#     int timeout = config ? config : 30;
#     // Python 用 or 一行搞定，C++ 需要三元表达式或 if。
#     // 注意：如果合法值可能是 0 或空字符串，用 or 会被误判为「没设置」，
#     //      这种场景要用 is None 判断（第 4.5 节）。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 7】or 的短路求值
# ------------------------------------------------------------------------------
# 左边已经是真值时，右边不再执行。
print("True or (1 / 0) 演示：")
print("  右边不会被求值，结果 =", True or (1 / 0))

# 常见用途：避免在可能出错的表达式上继续计算
has_value = False
print("避免无效计算：", has_value or "默认内容")

# C++ 对比：
#     bool r = (true || (1 / 0));     // 同样短路
#     // 「先判断再计算」的模式在两种语言里都是靠短路实现的。

print("=" * 72)
print("4.3.3 not（逻辑非）")
print("=" * 72)

# ------------------------------------------------------------------------------
# 【知识点 8】not 把真值取反，返回值一定是 bool
# ------------------------------------------------------------------------------
print("not True   ->", not True)          # False
print("not False  ->", not False)         # True
print("not 0      ->", not 0)             # True
print("not 1      ->", not 1)             # False
print("not ''     ->", not "")            # True
print("not 'abc'  ->", not "abc")         # False
print("not None   ->", not None)          # True

# 注意：and / or 返回操作数，而 not 永远返回 True/False。
print("not 的结果类型：", type(not 1))    # <class 'bool'>

# C++ 对比：
#     bool r = !true;                 // false
#     // C++ 用 !，Python 用 not。
#     // 但 C++ 的 ! 也可以作用于整数（!0 == true），Python 的 not 同样支持。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 9】not 与比较运算符搭配
# ------------------------------------------------------------------------------
score = 55
print("score >= 60       ->", score >= 60)          # False
print("not (score >= 60) ->", not (score >= 60))     # True
print("not score >= 60   ->", not score >= 60)       # True（not 优先级低于比较，等价上一行）

# 风格建议：能直接写 score < 60 就别写 not (score >= 60)，
# 双重否定会降低可读性。
print("更清晰的写法 score < 60 ->", score < 60)      # True

# C++ 对比：
#     bool r = !(score >= 60);        // 完全一致
#     // 可读性建议也一致：优先用正向表达。

print("=" * 72)
print("4.3.4 三个运算符的优先级与组合")
print("=" * 72)

# ------------------------------------------------------------------------------
# 【知识点 10】优先级：not > and > or
# ------------------------------------------------------------------------------
# not   最高
# and   中间
# or    最低
print("True or False and False  ->", True or False and False)    # True
# 先算 False and False 得 False，再算 True or False 得 True

print("not True and False       ->", not True and False)         # False
# 先算 not True 得 False，再算 False and False 得 False

print("not (True and False)     ->", not (True and False))       # True
# 括号让 and 先算

print("1 or 0 and 0             ->", 1 or 0 and 0)               # 1

# C++ 对比：
#     // C++ 的优先级同样是 ! > && > ||，规则完全一致
#     true || false && false;      // true
#     // 结论也一致：不确定就加括号。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 11】用括号组织复杂条件
# ------------------------------------------------------------------------------
age = 22
is_member = True
has_coupon = False
order_amount = 150

# 场景：会员且订单满 100，或者有优惠券，都能享受折扣
can_discount = (is_member and order_amount >= 100) or has_coupon
print("能否享受折扣：", can_discount)          # True

# 不加括号时 and 先算，结果相同，但可读性差很多
can_discount_2 = is_member and order_amount >= 100 or has_coupon
print("不加括号结果相同：", can_discount_2)     # True

# C++ 对比：
#     bool ok = (is_member && order_amount >= 100) || has_coupon;
#     // 完全对应，只是符号不同。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 12】德摩根定律：not 进去，and 变 or
# ------------------------------------------------------------------------------
#     not (A and B)  等价于  (not A) or (not B)
#     not (A or B)   等价于  (not A) and (not B)
A = True
B = False
print("not (A and B)        ->", not (A and B))            # True
print("(not A) or (not B)   ->", (not A) or (not B))       # True
print("两者相等吗           ->", (not (A and B)) == ((not A) or (not B)))   # True

print("not (A or B)         ->", not (A or B))             # False
print("(not A) and (not B)  ->", (not A) and (not B))      # False

# 用途：把「不满足任一条件」改写成更直白的表达，提升可读性。
# C++ 对比：逻辑等价式与 C++ 完全相同，属于布尔代数通用规律。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 13】常见错误与坑
# ------------------------------------------------------------------------------
# 坑 1：用 && || ! 代替 and or not（直接语法错误）
#     print(True && False)      # SyntaxError

# 坑 2：以为 and/or 返回 bool
print("坑 2：'' or '默认' ->", repr("" or "默认"), " 类型：", type("" or "默认"))

# 坑 3：误用 or 处理 0 值
count = 0
print("坑 3：count or 10 ->", count or 10, "（0 被当成「没设置」了！）")

# 坑 4：and 的优先级高于 or，忘记括号导致逻辑变化
print("坑 4：True or False and False ->", True or False and False, "（不是 False）")

# 坑 5：把字符串当布尔用（"False" 是真值）
flag_text = "False"
print("坑 5：bool('False') ->", bool(flag_text), "（非空字符串就是真）")

# C++ 对比：
#     坑 1 在 C++ 里是正确写法，Python 里是语法错误；
#     坑 3 在 C++ 里 int 不会有「默认值」语义，通常不踩；
#     坑 5 是 Python 特有（C++ 的 string 不能直接当 bool）。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 14】综合练习：登录条件判断（只算结果，不分支）
# ------------------------------------------------------------------------------
username = "admin"
password = "123456"
captcha = "8F2C"
input_captcha = "8f2c"

name_ok = username == "admin"
password_ok = password == "123456"
# 这里按原样比较（验证码不区分大小写的处理需要字符串方法，见 5.3.4）
captcha_ok = captcha == input_captcha

print("用户名正确：", name_ok)
print("密码正确：", password_ok)
print("验证码正确：", captcha_ok)
print("可以登录：", name_ok and password_ok and captcha_ok)

# 场景 2：判断是否「既不是会员也没有优惠券」
is_member = False
has_coupon = False
no_benefit = not (is_member or has_coupon)
print("没有任何优惠资格：", no_benefit)

# C++ 对比：
#     bool ok = (username == "admin") && (password == "123456") && captcha_ok;
#     // 思路完全一致：把多个比较结果用逻辑与串起来，
#     // Python 用 and，C++ 用 &&。

print("=" * 72)
print("本节小结")
print("=" * 72)
print("1. and/or 判断的是「真值」，0、''、None、False 为假，其余为真；")
print("2. and 返回第一个假值或最后一个值，or 返回第一个真值或最后一个值；")
print("3. 两者都短路求值，可用来「先判空再计算」和「提供默认值」；")
print("4. not 永远返回 True/False，优先级高于 and，and 高于 or；")
print("5. 复杂条件用括号组织，牢记 not 与 and/or 的德摩根定律。")
