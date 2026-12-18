# -*- coding: utf-8 -*-
"""
================================================================================
第 5 章 字符串与文本处理基础
5.3 字符串常用操作
================================================================================
本节包含：
    5.3.1 查找与统计
    5.3.2 替换与清洗
    5.3.3 分割与拼接
    5.3.4 大小写转换

语法边界说明：
    只使用第 3、4、5 章已讲语法，不出现分支、循环、函数等后续内容。
    split() 的返回值是「列表」，属于第 9 章内容，本节只把它整体打印出来看效果，
    不做下标访问、不做遍历，相关位置会标注。
================================================================================
"""

print("=" * 72)
print("5.3.1 查找与统计")
print("=" * 72)

# ------------------------------------------------------------------------------
# 【知识点 1】find()：查找子串，找不到返回 -1
# ------------------------------------------------------------------------------
#  字符：  H   e   l   l   o   ,       P   y   t   h   o   n       W   o   r   l   d
#  下标：  0   1   2   3   4   5   6   7   8   9   10  11  12  13  14  15  16  17  18
text = "Hello, Python World"
print("text =", text)
print("text.find('o')      =", text.find("o"))        # 4   第一次出现的位置
print("text.rfind('o')     =", text.rfind("o"))       # 15  最后一次出现的位置（r = right）
print("text.find('Python') =", text.find("Python"))   # 7
print("text.find('z')      =", text.find("z"))        # -1  找不到，返回 -1 而不是报错
print("text.find('')       =", text.find(""))         # 0   空串永远「在开头找到」

# 指定查找区间 find(sub, start, stop)：在 [start, stop) 范围内找
print("text.find('o', 5)      =", text.find("o", 5))       # 11  从下标 5 往后找
print("text.find('o', 5, 12)  =", text.find("o", 5, 12))   # 11  区间内只有 11 这个 o
print("text.find('o', 12)     =", text.find("o", 12))      # 15
print("text.find('o', 16)     =", text.find("o", 16))      # -1  16 之后没有 o 了

# C++ 对比：
#     std::string text = "Hello, Python World";
#     text.find("o");             // 4
#     text.rfind("o");            // 15
#     text.find("z");             // 返回 std::string::npos（一个巨大的无符号数）
#     // 坑：C++ 里 if (s.find(x) >= 0) 永远为真，因为 npos 是无符号最大值；
#     //     Python 返回 -1，可以直接和 -1 比较，不会踩这个坑。
#     // npos 与 -1 的对应关系：
#     //     if (text.find("z") != std::string::npos) { ... }

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 2】index()：和 find() 一样，但找不到会报错
# ------------------------------------------------------------------------------
print("text.index('Python') =", text.index("Python"))      # 7  找到了，和 find 一样
print("text.rindex('o')     =", text.rindex("o"))           # 15

# 找不到时：
# print(text.index("z"))      # ValueError: substring not found
print("text.index('z') 会抛 ValueError，这就是 index 与 find 的唯一区别")

# 选择建议：
#     不确定子串是否存在  -> 用 find()，配合 -1 判断
#     确定一定存在        -> 用 index()，出错时能立刻暴露问题
print("find 与 index 找到时结果相同：", text.find("World") == text.index("World"))

# C++ 对比：
#     text.find("z");         // 返回 npos，不抛异常
#     // C++ 没有「找不到就抛异常」的版本，需要自己判断后 throw。
#     // Python 的 find / index 正好对应「静默失败 / 立即失败」两种风格。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 3】count()：统计子串出现次数
# ------------------------------------------------------------------------------
print("text.count('o')      =", text.count("o"))       # 3   下标 4、11、15
print("text.count('l')      =", text.count("l"))       # 3   下标 2、3、17
print("text.count('ll')     =", text.count("ll"))      # 1   "ll" 整体只出现一次
print("text.count('z')      =", text.count("z"))       # 0   没有出现，返回 0
print("text.count('')       =", text.count(""))        # 20  空串次数恒为「长度 + 1」

# 也可以指定范围 count(sub, start, stop)
print("text.count('o', 0, 12) =", text.count("o", 0, 12))   # 2   区间 [0,12) 内下标 4、11 两个 o

# 注意：count 统计的是「不重叠」出现次数
print("'aaaa'.count('aa')  =", "aaaa".count("aa"))      # 2  不是 3
print("'aaaa'.count('aaa') =", "aaaa".count("aaa"))     # 1

# C++ 对比：
#     // C++ 没有 count，需要手写循环：
#     size_t n = 0, pos = 0;
#     while ((pos = text.find("o", pos)) != std::string::npos) { ++n; ++pos; }
#     // 或用 std::count(text.begin(), text.end(), 'o') 统计「单字符」
#     // Python 的 count 更直接，但要记得它统计的是不重叠次数。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 4】in / not in：只判断「有没有」
# ------------------------------------------------------------------------------
# 第 4.5 节讲过成员运算，这里在字符串上再看一次：它比 find 更符合直觉。
print("'Python' in text      :", "Python" in text)        # True
print("'java' in text        :", "java" in text)          # False
print("'java' not in text    :", "java" not in text)      # True
print("'py' in text          :", "py" in text)            # False 区分大小写！

# in 只关心布尔结果，不告诉你位置；需要位置还是用 find。
print("in 判断 + find 定位配合使用：", "World" in text, text.find("World"))

# C++ 对比：
#     // C++20 之前没有 in，只能写 text.find("Python") != std::string::npos
#     // C++23 提供 std::string::contains()：
#     text.contains("Python");        // true
#     // Python 的 in 早就是语言级运算符，可读性明显更好。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 5】startswith() / endswith()：判断开头与结尾
# ------------------------------------------------------------------------------
file_name = "report_2026.pdf"
print("file_name =", file_name)
print("startswith('report') :", file_name.startswith("report"))     # True
print("startswith('Report') :", file_name.startswith("Report"))     # False 区分大小写
print("endswith('.pdf')     :", file_name.endswith(".pdf"))         # True
print("endswith('.docx')    :", file_name.endswith(".docx"))        # False

# 可以传「元组」一次判断多个后缀（元组是第 9 章内容，这里先记住写法即可）
print("endswith(('.pdf','.doc')) :", file_name.endswith((".pdf", ".doc")))   # True

# 典型用途：判断协议、扩展名、是否以换行结尾
url = "https://www.example.com"
print("是 https 链接吗：", url.startswith("https://"))
print("是否以换行结尾：", repr(file_name.endswith("\n")))

# C++ 对比：
#     std::string name = "report_2026.pdf";
#     name.rfind("report", 0) == 0;                  // 判断前缀的常见写法
#     name.compare(name.size() - 4, 4, ".pdf") == 0; // 判断后缀，很长
#     // C++20 起才有 name.starts_with("report") / name.ends_with(".pdf")，
#     // 且同样区分大小写。

print("=" * 72)
print("5.3.2 替换与清洗")
print("=" * 72)

# ------------------------------------------------------------------------------
# 【知识点 6】replace()：替换子串，返回新字符串
# ------------------------------------------------------------------------------
raw = "2026-12-16"
print("raw =", raw)
print("replace('-', '/')      =", raw.replace("-", "/"))       # 2026/12/16  全部替换
print("replace('-', '/', 1)   =", raw.replace("-", "/", 1))    # 2026/12-16  只替换第 1 个
print("替换次数限制的效果：", raw.replace("-", "/", 1))

print("replace('不存在的','X') =", raw.replace("不存在的", "X"))   # 没找到就原样返回

# 删除子串：把目标替换成空字符串
dirty = "手机号：138-1234-5678"
print("去掉短横线：", dirty.replace("-", ""))     # 手机号：13812345678

# 注意：replace 不会改动原字符串（str 不可变，见 5.1.3）
print("原字符串依然没变：", raw)

# C++ 对比：
#     std::string raw = "2026-12-16";
#     // C++ 的 replace 是「按下标替换」，语义完全不同！
#     raw.replace(4, 1, "/");              // 把下标 4 开始的 1 个字符换成 "/"
#     // C++ 想按内容替换要配合 find 循环，或 C++11 的 std::regex_replace。
#     // 这是最容易踩的坑：同名函数，参数含义完全不同。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 7】strip()：去掉首尾空白
# ------------------------------------------------------------------------------
user_input = "  张三  "
print("原始输入：", repr(user_input))
print("strip()   ：", repr(user_input.strip()))      # '张三'   去掉两端空白
print("lstrip()  ：", repr(user_input.lstrip()))     # '张三  ' 只去左边（l = left）
print("rstrip()  ：", repr(user_input.rstrip()))     # '  张三' 只去右边（r = right）

# 默认去掉的「空白」包括：空格、\t、\n、\r
messy = "\n\t  李四 \t\n"
print("清洗前后对比：", repr(messy), "->", repr(messy.strip()))

# 也可以指定要去掉的字符集合（注意：是「字符集合」，不是完整子串）
stars = "***重要通知***"
print("strip('*')  ：", stars.strip("*"))        # 重要通知
dashes = "--a-b--"
print("strip('-')  ：", dashes.strip("-"))       # a-b  两端的 - 全去掉，中间的保留

# C++ 对比：
#     // C++ 没有内建 strip，需要自己写：
#     auto begin = s.find_first_not_of(" \t\n");
#     auto end   = s.find_last_not_of(" \t\n");
#     s = (begin == std::string::npos) ? "" : s.substr(begin, end - begin + 1);
#     // Python 一行 s.strip() 搞定，这是 Python 处理输入时的高频操作。
#     // 注意 C++ 的 trim 常常是「原地修改」，Python 是返回新串。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 8】removeprefix() / removesuffix()：按固定前缀后缀裁剪
# ------------------------------------------------------------------------------
# Python 3.9 新增，比 replace 更精确（只去掉开头/结尾那一个，且必须完全匹配）。
full_url = "https://www.example.com"
print("full_url =", full_url)
print("removeprefix('https://') =", full_url.removeprefix("https://"))   # www.example.com
print("removesuffix('.com')     =", full_url.removesuffix(".com"))       # https://www.example
print("前缀不匹配时原样返回：", full_url.removeprefix("http://"))

# 对比：用 replace 的话，会把中间出现的也换掉
path = "data/data/report.txt"
print("replace 会把所有 data/ 都换掉：", path.replace("data/", ""))      # report.txt
print("removeprefix 只动开头一个：", path.removeprefix("data/"))         # data/report.txt

# C++ 对比：
#     // C++20 才有 starts_with；裁剪仍要 substr：
#     if (url.starts_with("https://")) url = url.substr(8);
#     // Python 3.9+ 的 removeprefix 不需要先判断，且语义明确。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 9】清洗的常见组合（方法链式调用）
# ------------------------------------------------------------------------------
# 多个方法可以连在一起写：前一个的返回值直接给后一个用。
#     左值 -> strip() -> replace() -> lower() -> 结果
raw_input = "  USER@Example.COM  \n"
cleaned = raw_input.strip().replace(" ", "").lower()
print("原始：", repr(raw_input))
print("清洗：", cleaned)          # user@example.com

# 拆开看等价过程（用中间变量更清楚，调试时也更方便）
step1 = raw_input.strip()
step2 = step1.replace(" ", "")
step3 = step2.lower()
print("分步结果：", repr(step1), repr(step2), repr(step3))

# C++ 对比：
#     // C++ 方法返回 void 或引用，无法这样链式写，只能一步步来：
#     trim(raw_input);
#     erase_all(raw_input, " ");
#     to_lower(raw_input);
#     // Python 的链式调用很常见，但链太长会难读，一般不超过 3~4 个。

print("=" * 72)
print("5.3.3 分割与拼接")
print("=" * 72)

# ------------------------------------------------------------------------------
# 【知识点 10】split()：按分隔符切成若干段
# ------------------------------------------------------------------------------
# 注意：返回值是「列表」（第 9 章内容），这里只整体打印，不取下标、不遍历。
line = "张三,18,北京"
parts = line.split(",")
print("line =", line)
print("split(',') =", parts)            # ['张三', '18', '北京']

# 不传参数：按「任意空白」切分，并自动去掉多余的空白
spaced = "  Python   is   easy  "
print("不传参数 split()：", spaced.split())     # ['Python', 'is', 'easy']
print("传空格 split(' ')：", spaced.split(" "))  # 会切出很多空串，通常不是你要的

# maxsplit：最多切几次，剩下的整体保留
ip = "192.168.1.100"
print("split('.', 1)  =", ip.split(".", 1))      # ['192', '168.1.100']
print("split('.', 2)  =", ip.split(".", 2))      # ['192', '168', '1.100']

# rsplit：从右边开始切
print("rsplit('.', 1) =", ip.rsplit(".", 1))     # ['192.168.1', '100']

# C++ 对比：
#     // C++ 没有字符串 split，必须配合 std::stringstream 或手写 find 循环：
#     std::vector<std::string> parts;
#     std::stringstream ss("张三,18,北京");
#     std::string item;
#     while (std::getline(ss, item, ',')) parts.push_back(item);
#     // 或用 C++20 的 views::split，但写法仍比 Python 复杂不少。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 11】splitlines()：按行切分
# ------------------------------------------------------------------------------
poem = "床前明月光\n疑是地上霜\n举头望明月\n低头思故乡"
lines = poem.splitlines()
print("原文行数（按 \\n 切）:", len(lines))
print("splitlines() =", lines)
print("对比 split('\\n') =", poem.split("\n"))

# 两者区别：splitlines() 认识的换行符更多（\n、\r\n、\r），且不会在末尾留下空串
with_tail = "a\nb\n"
print("末尾带换行时：")
print("  splitlines()  =", with_tail.splitlines())    # ['a', 'b']
print("  split('\\n')   =", with_tail.split("\n"))     # ['a', 'b', '']

# C++ 对比：
#     // C++ 里读行用 std::getline(stream, line)，本身就是「逐行」接口；
#     // 已有整串想按行拆，仍要手写循环 + 判断 '\n' 与 '\r'。
#     // Python 的 splitlines() 一次性处理了各种换行符差异。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 12】partition()：按第一个分隔符一分为三
# ------------------------------------------------------------------------------
# 返回 (前, 分隔符, 后) 三段，分隔符会被保留，方便再拼回去。
email = "zhangsan@example.com"
result = email.partition("@")
print("email =", email)
print("partition('@') =", result)          # ('zhangsan', '@', 'example.com')

# 找不到分隔符时：前 = 整串，分隔符和后都是空串（不会报错）
print("partition('#') =", email.partition("#"))    # ('zhangsan@example.com', '', '')

# 对比 split：split 会丢掉分隔符，partition 保留它
print("split('@')     =", email.split("@"))        # ['zhangsan', 'example.com']

# C++ 对比：
#     // C++ 没有 partition，需要 find + substr 组合：
#     auto pos = email.find('@');
#     std::string user = email.substr(0, pos);
#     std::string host = email.substr(pos + 1);
#     // Python 的 partition 还能顺便避免 pos == npos 的越界问题。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 13】join()：把多段文本拼成一个字符串
# ------------------------------------------------------------------------------
# 语法：分隔符.join(可迭代对象)，注意是「分隔符在前」。
words = ["Python", "is", "easy"]     # 列表，第 9 章详讲，这里只当数据容器用
print("words =", words)
print("' '.join(words)  =", " ".join(words))        # Python is easy
print("'-'.join(words)  =", "-".join(words))        # Python-is-easy
print("''.join(words)   =", "".join(words))         # Pythoniseasy

# join 的元素必须都是字符串，混入数字会报错
# print("-".join(["a", 1]))   # TypeError: sequence item 1: expected str, int found
print("混入数字会 TypeError，需要先转成 str")

# 字符串本身也是「一串字符」，可以直接 join
print("','.join('abc')   =", ",".join("abc"))       # a,b,c

# 典型用途：把 split 的结果重新拼成另一种格式
date_parts = "2026-12-16".split("-")
print("date_parts =", date_parts)
print("重排为 / 分隔：", "/".join(date_parts))       # 2026/12/16

# C++ 对比：
#     // C++ 没有 join，常见写法：
#     std::string out;
#     for (size_t i = 0; i < v.size(); ++i) {
#         if (i) out += ",";
#         out += v[i];
#     }
#     // 或者用 std::accumulate 配合 lambda（第 12 章才讲函数）。
#     // Python 的 join 同时解决了「不产生多余分隔符」的问题。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 14】split 与 join 的组合：字符串的「批量修改」
# ------------------------------------------------------------------------------
# 因为字符串不可变，想改其中一段，常见套路是：split -> 改某一段 -> join。
# （这里只是演示思路，真正做到「改某一段」需要下标，属于第 9 章 list）
sentence = "I like Java and Java is old"
print("原文：", sentence)
print("整体替换：", sentence.replace("Java", "Python"))
print("按空格切成段：", sentence.split(" "))

# replace 与 split+join 的选择：
#     只是换内容        -> replace 最快最直观
#     需要按位置精细处理 -> 先 split，处理后再 join
print("两种方式结果一致：", sentence.replace("Java", "Python") == " ".join(sentence.split(" ")).replace("Java", "Python"))

# C++ 对比：
#     // C++ 中 std::string 可变，可以直接按下标改字符：
#     std::string s = "I like Java";
#     s.replace(7, 4, "Python");     // 按下标替换
#     // Python 因为不可变，只能「拆开 -> 生成新串 -> 拼回」，
#     // 这也是 Python 文本处理里 split / join 用得特别多的原因。

print("=" * 72)
print("5.3.4 大小写转换")
print("=" * 72)

# ------------------------------------------------------------------------------
# 【知识点 15】upper() / lower()：整体转大写 / 小写
# ------------------------------------------------------------------------------
title = "Python Programming"
print("原串：", title)
print("upper()：", title.upper())     # PYTHON PROGRAMMING
print("lower()：", title.lower())     # python programming

# 只影响字母，数字、标点、中文都不变
mixed = "第 5 章 Python 3.11"
print("mixed.lower()：", mixed.lower())     # 第 5 章 python 3.11

# 典型用途：不区分大小写的比较（先统一转小写再比）
answer = "YES"
print("用户输入：", answer)
print("统一转小写后判断：", answer.lower() == "yes")     # True

# C++ 对比：
#     // C++ 没有内建 upper/lower，要用 std::transform + ::toupper：
#     std::transform(s.begin(), s.end(), s.begin(), ::toupper);
#     // 注意这里的 toupper 对中文/超出 char 范围的字符是未定义行为，
#     // Python 的 upper() 支持 Unicode，'ä'.upper() -> 'Ä' 是安全的。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 16】capitalize() / title() / swapcase()
# ------------------------------------------------------------------------------
sentence = "hello PYTHON world"
print("原串：", sentence)
print("capitalize()：", sentence.capitalize())   # Hello python world  只首字母大写，其余全小写
print("title()     ：", sentence.title())        # Hello Python World  每个单词首字母大写
print("swapcase()  ：", sentence.swapcase())     # HELLO python WORLD  大小写互换

# 注意 capitalize 会「把其余字母变小写」，不是单纯首字母大写
print("注意 capitalize 会压平其他大写：", "hELLO".capitalize())     # Hello

# title() 对带撇号的词会误判
print("title 对 don't 的处理：", "don't stop".title())    # Don'T Stop

# C++ 对比：
#     // std::string 没有这些方法：
#     s[0] = std::toupper(s[0]);                       // 只有首个字符
#     // title() 需要自己遍历并记录「上一个字符是不是字母」，逻辑不少。
#     // swapcase 在 C++ 里要写 toupper/tolower 的条件判断。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 17】大小写判断：isupper() / islower() / istitle()
# ------------------------------------------------------------------------------
print("'ABC'.isupper()    :", "ABC".isupper())      # True
print("'Abc'.isupper()    :", "Abc".isupper())      # False
print("'abc'.islower()    :", "abc".islower())      # True
print("'123'.islower()    :", "123".islower())      # False 没有字母，既不算大写也不算小写
print("'Hello World'.istitle() :", "Hello World".istitle())   # True

# casefold()：比 lower() 更彻底的「用于比较」的小写化（德语 ß 等特殊字符）
print("'STRASSE'.lower()   :", "STRASSE".lower())       # strasse
print("'ß'.casefold()      :", "ß".casefold())          # ss
print("'ß'.lower()         :", "ß".lower())             # ß   两者不同

# C++ 对比：
#     // C++ 要自己判断：所有字符都 isupper 才算「全大写」，
#     // 还要处理「没有字母」的边界情况（Python 直接返回 False）。
#     // casefold 是 Unicode 概念，C++ 标准库没有对应实现，
#     // 需要 ICU 之类的第三方库。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 18】其他常用判断方法一览
# ------------------------------------------------------------------------------
print("'abc123'.isalnum() :", "abc123".isalnum())   # True  全是字母或数字
print("'abc 123'.isalnum():", "abc 123".isalnum())   # False 有空格
print("'123'.isdigit()    :", "123".isdigit())      # True
print("'12.3'.isdigit()   :", "12.3".isdigit())     # False 小数点不算数字
print("'abc'.isalpha()    :", "abc".isalpha())      # True
print("'中文'.isalpha()   :", "中文".isalpha())     # True  Unicode 字母也算字母
print("'   '.isspace()    :", "   ".isspace())      # True
print("''.isalpha()       :", "".isalpha())         # False 空串对所有这些判断都是 False

# 常见用途：判断用户输入是不是「纯数字」
user_number = "13800138000"
print("是不是纯数字：", user_number.isdigit())     # True
print("是不是纯字母：", user_number.isalpha())     # False

# C++ 对比：
#     // C++ 要配合 <cctype> 的 isalnum / isdigit / isalpha / isspace 逐字符判断：
#     bool all_digit = !s.empty() &&
#                      std::all_of(s.begin(), s.end(), ::isdigit);
#     // Python 直接在整串上调方法，且自动处理空串与 Unicode。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 19】常见错误与坑
# ------------------------------------------------------------------------------
# 坑 1：以为字符串方法会「就地修改」
s = "  hello  "
s.strip()
print("坑 1：s.strip() 之后 s 还是：", repr(s))     # 仍是 '  hello  '
s = s.strip()                                       # 必须重新赋值
print("     正确写法 s = s.strip() 之后：", repr(s))

# 坑 2：split 不传参数时按「任意空白」切，传 " " 会切出空串
sample = "a  b"          # 中间两个空格
print("坑 2：split()     =", sample.split())        # ['a', 'b']
print("      split(' ')  =", sample.split(" "))     # ['a', '', 'b']

# 坑 3：join 的调用顺序写反
# print(words.join(" "))        # AttributeError: 'list' object has no attribute 'join'
print("坑 3：正确写法是 '分隔符'.join(列表)，不是 列表.join('分隔符')")

# 坑 4：replace 与 C++ 的 replace 语义不同（C++ 是按下标）
print("坑 4：'abc'.replace('b', 'X') =", "abc".replace("b", "X"), " 语义是「按内容替换」")

# C++ 对比：
#     坑 1 在 C++ 里不存在（大多方法就地修改），迁移时最容易忘；
#     坑 3 在 C++ 里以 std::accumulate 形式出现，写法完全不同；
#     坑 4 是同名不同义，务必记牢。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 20】综合练习：清洗一条脏数据（只用本节方法）
# ------------------------------------------------------------------------------
raw_record = "  张三 ; 18 ; 北京 ; python "
print("原始记录：", repr(raw_record))

step_1 = raw_record.strip()                 # 去掉两端空白 -> '张三 ; 18 ; 北京 ; python'
print("1. 去两端空白：", repr(step_1))
step_2 = step_1.replace(" ", "")            # 去掉所有空格 -> '张三;18;北京;python'
print("2. 去所有空格：", repr(step_2))
step_3 = step_2.split(";")                  # 按分号切分 -> ['张三', '18', '北京', 'python']
print("3. 切分：", step_3)
step_4 = " | ".join(step_3)                 # 用 | 重新拼接 -> '张三 | 18 | 北京 | python'
print("4. 重新拼接：", step_4)
step_5 = step_4.replace("python", "PYTHON")                     # 末字段转大写
print("5. 末字段大写：", step_5)

# C++ 对比：
#     // C++ 的等价流程需要 trim + erase + stringstream + 循环拼接，
#     // 代码量大约是 Python 的 4~5 倍，但每一步做的事情是一样的：
#     // 清洗 -> 规范化分隔符 -> 拆分成字段 -> 重组为可读文本。

print("=" * 72)
print("本节小结")
print("=" * 72)
print("1. 查找：find / rfind 找不到返回 -1，index / rindex 找不到抛 ValueError；")
print("2. 统计：count 统计不重叠出现次数；in / startswith / endswith 只给布尔结果；")
print("3. 替换：replace 按「内容」替换，与 C++ 按「下标」替换完全不同；")
print("4. 清洗：strip / lstrip / rstrip 去空白，removeprefix / removesuffix 精确裁边；")
print("5. 分割：split / rsplit / splitlines / partition 返回列表或元组，join 负责拼回；")
print("6. 大小写：upper / lower / capitalize / title / swapcase，判断用 isxxx 系列；")
print("7. 所有字符串方法都返回新字符串，必须重新赋值才能「保存」结果。")
