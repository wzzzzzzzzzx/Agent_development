# -*- coding: utf-8 -*-
"""
================================================================================
第 4 章 运算符与表达式
4.5 成员运算与身份运算基础
================================================================================
本节包含：
    4.5.1 in 与 not in
    4.5.2 is 与 is not 初步
    4.5.3 == 与 is 的区别认知

语法边界说明：
    只使用第 3、4 章已讲语法。成员运算本节只演示字符串，
    列表、字典、集合的 in 用法分别在 9.2、10.1、10.3 节展开。
    is 判断只演示 None、数字、字符串这三种本章能接触到的对象。
================================================================================
"""

print("=" * 72)
print("4.5.1 in 与 not in")
print("=" * 72)

# ------------------------------------------------------------------------------
# 【知识点 1】in：判断「子串」是否存在于字符串中
# ------------------------------------------------------------------------------
# 语法：子串 in 字符串，结果是 bool。
text = "hello python world"

print("'python' in text        ->", "python" in text)         # True
print("'java' in text          ->", "java" in text)           # False
print("'PYTHON' in text        ->", "PYTHON" in text)         # False（区分大小写）
print("'hello' in text         ->", "hello" in text)          # True
print("'o p' in text           ->", "o p" in text)            # True（连续子串）
print("'' in text              ->", "" in text)               # True（空串是任何串的子串）

# 注意：in 判断的是「连续出现」，不是「所有字符都出现」。
print("'pyt' in text           ->", "pyt" in text)            # True
print("'pto' in text           ->", "pto" in text)            # False

# C++ 对比：
#     std::string text = "hello python world";
#     bool has = (text.find("python") != std::string::npos);
#     // C++ 要写 find + npos 比较；Python 直接 "python" in text，可读性更好。
#     // 注意 C++ 里 "" in text 这种写法不存在，空串判断要单独处理。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 2】not in：判断「不存在」
# ------------------------------------------------------------------------------
print("'java' not in text      ->", "java" not in text)       # True
print("'python' not in text    ->", "python" not in text)     # False

# not in 等价于 not (... in ...)，但语义更直接，推荐使用。
print("等价验证：", ("java" not in text) == (not ("java" in text)))    # True

# C++ 对比：
#     bool absent = (text.find("java") == std::string::npos);
#     // Python 的 not in 就是这句话的自然语言化。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 3】in 的常见用途
# ------------------------------------------------------------------------------
# 用途 1：检查输入里是否包含敏感字符
user_input = "我的银行卡号是 6222 0000"
sensitive = "银行卡"
print("包含敏感词：", sensitive in user_input)          # True

# 用途 2：检查文件扩展名（这里用字符串包含模拟）
filename = "report_2026.pdf"
print("是 pdf 文件吗：", ".pdf" in filename)            # True

# 用途 3：判断字符是否属于某个字符集合
letter = "a"
print("是元音字母吗：", letter in "aeiou")              # True
letter = "z"
print("是元音字母吗：", letter in "aeiou")              # False

# 用途 4：统计出现次数不能靠 in（in 只给 bool），要用第 5 章的 count() 方法
print("（统计次数请用第 5 章的 count()，in 只能告诉你「有没有」）")

# C++ 对比：
#     // 用途 3 在 C++ 里通常写：
#     bool is_vowel = (std::string("aeiou").find(letter) != std::string::npos);
#     // Python 直接 letter in "aeiou"，更接近数学写法。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 4】in 的优先级
# ------------------------------------------------------------------------------
# in / not in 属于比较运算符一类，优先级低于算术运算，高于 not。
print("('ab' + 'c') in 'abcdef' ->", "ab" + "c" in "abcdef")      # True（先字符串拼接）
print("not ('x' in 'abc')       ->", not ("x" in "abc"))           # True
# 注意链式比较会把它当成两个条件串联，容易写错：
print("'a' in 'abc' == True     ->", "a" in "abc" == True)         # False
# 上式等价于 ('a' in 'abc') and ('abc' == True)，第二项为假
print("('a' in 'abc') == True   ->", ("a" in "abc") == True)       # True（加括号才符合直觉）

# C++ 对比：
#     // C++ 没有 in 运算符，谈不上优先级问题；
#     // 用 find 时要注意 ::npos 的类型是 size_t，不能和 -1 直接比较。

print("=" * 72)
print("4.5.2 is 与 is not 初步")
print("=" * 72)

# ------------------------------------------------------------------------------
# 【知识点 5】is 判断「是不是同一个对象」
# ------------------------------------------------------------------------------
# == 比较「值」，is 比较「身份（内存中是不是同一个对象）」。
# 可以用 id() 观察对象的编号（CPython 中近似内存地址）。
number_1 = 100
number_2 = 100
print("number_1 == number_2 ?", number_1 == number_2)     # True 值相等
print("number_1 is number_2 ?", number_1 is number_2)     # True（小整数有缓存）

big_1 = int("100000")
big_2 = int("100000")
print("big_1 == big_2 ?", big_1 == big_2)                 # True  值相等
print("big_1 is big_2 ?", big_1 is big_2)                 # False 两个不同对象
print("id(big_1) =", id(big_1))
print("id(big_2) =", id(big_2))

# C++ 对比：
#     int a = 100, b = 100;
#     (&a == &b)              // 比较地址（对应 Python 的 is）
#     a == b                  // 比较值（对应 Python 的 ==）
#     // C++ 里地址比较用 &，Python 用 is，语义完全对应。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 6】is not：判断「不是同一个对象」
# ------------------------------------------------------------------------------
print("big_1 is not big_2 ?", big_1 is not big_2)          # True
print("number_1 is not number_2 ?", number_1 is not number_2)   # False

# 同 not in 一样，is not 比 not (a is b) 更易读。
print("等价验证：", (big_1 is not big_2) == (not (big_1 is big_2)))    # True

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 7】is 最正经的用途：判断 None
# ------------------------------------------------------------------------------
# None 是 NoneType 的唯一实例，全世界只有一个 None 对象，
# 所以判空用 is None 是最准确、也最被推荐的写法。
result = None
print("result is None     ->", result is None)             # True
print("result is not None ->", result is not None)         # False

missing_value = None
print("两个 None 是同一对象吗：", result is missing_value)    # True

empty_text = ""
zero_value = 0
print("空字符串是 None 吗：", empty_text is None)          # False
print("0 是 None 吗：", zero_value is None)                # False

# C++ 对比：
#     const char* p = nullptr;
#     if (p == nullptr) { }        // 判空指针
#     std::optional<int> o;
#     if (!o) { }                  // 判空 optional
#     // Python 统一用 x is None 表达「没有值」。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 8】True / False 也是单例
# ------------------------------------------------------------------------------
flag = True
print("flag is True      ->", flag is True)               # True
print("flag is False     ->", flag is False)              # False

# 但「值相等」和「是同一个对象」在布尔上通常同时成立，
# 所以日常用 if flag: 就够了（第 6 章）。

# C++ 对比：
#     bool flag = true;
#     // C++ 的 true/false 也是字面量，但没有「单例对象身份」的概念。

print("=" * 72)
print("4.5.3 == 与 is 的区别认知")
print("=" * 72)

# ------------------------------------------------------------------------------
# 【知识点 9】一句话区分
# ------------------------------------------------------------------------------
#     ==  问：「这两个东西的值一样吗？」
#     is  问：「这两个名字是不是指向同一个东西？」
#
# 关系：同一个对象一定 == 相等；但 == 相等的两个对象不一定是同一个对象。

value_a = int("250")
value_b = int("250")
print("值相等（==）：", value_a == value_b)      # True
print("同一对象（is）：", value_a is value_b)    # False

# C++ 对比：
#     int a = 250, b = 250;
#     a == b;             // 值比较
#     &a == &b;           // 地址比较（两个不同的变量，地址一定不同）
#     // Python 的 is 就是「地址比较」的语法糖，不需要取地址符。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 10】为什么不要用 is 比较数值
# ------------------------------------------------------------------------------
# 小整数 -5~256 会被 CPython 缓存复用，大整数不会。
# 所以「is」的结果会随数值大小变化，这属于实现细节，绝不能依赖。

small_a = 256
small_b = 256
print("小整数用 is 比较 ->", small_a is small_b)        # True（缓存范围内）

huge_a = int("1000000")
huge_b = int("1000000")
print("大整数用 is 比较 ->", huge_a is huge_b)          # False（缓存范围外）

# 如果用 is 做比较，同样的逻辑在 256 和 1000000 上结果不同，
# 这种「时真时假」的代码是最难排查的 bug。
#
# 正确做法：比较值一律用 ==，只有比较「是不是同一个对象」才用 is。

# C++ 对比：
#     // C++ 里不会有人用 &a == &b 来比较值，
#     // Python 里用 is 比较值就相当于犯了同样的错误。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 11】什么时候该用 is
# ------------------------------------------------------------------------------
# 应该用 is 的场景：
#     1) 与 None 比较：        value is None
#     2) 与 True/False 比较（可选，通常直接 if flag 更简洁）
#     3) 判断两个名字是否指向同一对象（如后面章节的单例、缓存）
#
# 不应该用 is 的场景：
#     1) 比较数字：       a is 5        （错，用 ==）
#     2) 比较字符串内容： s is "abc"    （错，用 ==）
#     3) 比较运算结果：   (a + b) is 10 （错，用 ==）

score = 88
eighty_eight = 88
print("score == eighty_eight ->", score == eighty_eight)   # 正确
print("score is eighty_eight ->", score is eighty_eight)   # 结果不可靠，不要这么写

text_value = "abc"
another_text = "abc"
print("text == another_text ->", text_value == another_text)   # 正确
print("text is another_text ->", text_value is another_text)   # 可能 True（字符串驻留），不可依赖

# C++ 对比：
#     std::string s = "abc";
#     s == "abc";                  // 正确：比较内容
#     s.c_str() == "abc";          // 错误：比较的是指针地址
#     // Python 里「用 is 比较字符串」等价于 C++ 里「比较 char* 指针」。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 12】三者对比表
# ------------------------------------------------------------------------------
print("""
运算符     比较什么          典型用途                示例
------------------------------------------------------------------
in         包含关系          子串/元素判断           "py" in "python"
not in     不包含            反向判断                "java" not in text
is         对象身份          判空、判单例            value is None
is not     对象身份（取反）   反向判断                value is not None
==         值相等            数据比较                score == 100
!=         值不相等          数据比较                score != 100
------------------------------------------------------------------
""")

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 13】常见错误与坑
# ------------------------------------------------------------------------------
# 坑 1：用 is 比较数字，结果时真时假
print("坑 1：small_a is small_b ->", small_a is small_b,
      "；但 int('1000000') is int('1000000') ->", int("1000000") is int("1000000"))

# 坑 2：用 == 判断 None（不报错，但不符合规范，且可被重载）
nothing = None
print("坑 2：nothing == None ->", nothing == None, "（能跑，但应写 is None）")

# 坑 3：以为 in 支持正则或模糊匹配
print("坑 3：'cat' in 'concatenate' ->", "cat" in "concatenate", "（只是子串匹配）")

# 坑 4：in 大小写敏感
print("坑 4：'Python' in 'python' ->", "Python" in "python", "（区分大小写）")

# C++ 对比：
#     // 坑 1、坑 2 是 Python 特有；
#     // 坑 3、坑 4 在 C++ 的 find 里同样成立（find 也是子串、也区分大小写）。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 14】综合练习：用成员/身份运算做输入校验
# ------------------------------------------------------------------------------
email = "student@example.com"
print("邮箱：", email)
print("包含 @ ：", "@" in email)
print("包含 . ：", "." in email)
print("以 .com 结尾吗（更准确的方式见第 5 章 endswith）：", ".com" in email)
print("没有空格：", " " not in email)

# 判断可选参数是否传值
nickname = None
print("昵称是否未设置：", nickname is None)
print("昵称是否已设置：", nickname is not None)

# 组合判断（第 6 章会用 if 把它变成真正的分支）
email_valid = ("@" in email) and ("." in email) and (" " not in email)
print("邮箱格式初步合法：", email_valid)

# C++ 对比：
#     bool ok = email.find('@') != std::string::npos
#            && email.find('.') != std::string::npos
#            && email.find(' ') == std::string::npos;
#     // 同样的逻辑，Python 可读性明显更高。

print("=" * 72)
print("本节小结")
print("=" * 72)
print("1. in / not in 判断包含关系，本节用于字符串子串判断，区分大小写；")
print("2. is / is not 判断是不是同一个对象（身份），不是值；")
print("3. 判空一律用 value is None，不要用 == None；")
print("4. == 比较值，is 比较身份；同一个对象一定 ==，反之不成立；")
print("5. 小整数和短字符串有缓存复用，用 is 比较值会时真时假，绝对不要这么写。")
