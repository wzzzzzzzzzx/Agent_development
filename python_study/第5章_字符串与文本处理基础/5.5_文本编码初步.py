# -*- coding: utf-8 -*-
"""
================================================================================
第 5 章 字符串与文本处理基础
5.5 文本编码初步
================================================================================
本节包含：
    5.5.1 Unicode 基本概念
    5.5.2 编码与解码认知
    5.5.3 常见乱码问题初识

语法边界说明：
    只使用第 3、4、5 章已讲语法，不出现分支、循环、函数等后续内容。
    本节会讲解码失败的情况，但「捕获异常」属于第 15 章，
    所以会报错的写法只放在注释里，不放进可运行代码。
================================================================================
"""

print("=" * 72)
print("5.5.1 Unicode 基本概念")
print("=" * 72)

# ------------------------------------------------------------------------------
# 【知识点 1】str 存的是「字符」，不是「字节」
# ------------------------------------------------------------------------------
# 计算机只能存数字，要表示文字，就得先给每个字符编一个号。
#   ASCII   ：0~127，只够英文和基本符号
#   GBK     ：中文编码，一个汉字 2 字节
#   Unicode ：给全世界所有字符统一编号（叫「码点」），与具体存储无关
#   UTF-8   ：Unicode 的一种「存储方案」，英文 1 字节、汉字 3 字节
#
# Python 3 的 str 内部就是「Unicode 字符序列」，和编码无关；
# 只有在你把它写进文件、发到网络时，才需要选择用哪种编码「变成字节」。

chinese = "中"
english = "A"
emoji = "😀"

print("chinese =", chinese, " len =", len(chinese))     # 1  一个字符
print("english =", english, " len =", len(english))     # 1
print("emoji   =", emoji, " len =", len(emoji))         # 1  表情符号也是一个字符
print("三者类型都是：", type(chinese))

# C++ 对比：
#     // C++ 的 std::string 本质是「字节数组」：
#     std::string s = "中";        // s.size() == 3（UTF-8 编码的 3 个字节）
#     // 想知道「有几个字符」需要自己按 UTF-8 规则解析，
#     // 或改用 std::wstring / std::u32string / C++20 的 char8_t。
#     // Python 3 的 str 已经帮你把「字符」和「字节」分开了，这是最大的便利。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 2】码点：每个字符的「编号」
# ------------------------------------------------------------------------------
# ord()：字符 -> 码点（整数）
# chr()：码点 -> 字符
print("ord('A')     =", ord("A"))          # 65
print("ord('a')     =", ord("a"))          # 97
print("ord('0')     =", ord("0"))          # 48
print("ord('中')    =", ord("中"))         # 20013
print("chr(65)      =", chr(65))           # A
print("chr(20013)   =", chr(20013))        # 中
print("chr(0x4e2d)  =", chr(0x4E2D))       # 中   码点常写成十六进制

# 常用的码点区间（记住几个就够）
#     0x0000 ~ 0x007F   ASCII（英文、数字、基本符号）
#     0x4E00 ~ 0x9FFF   常用汉字（CJK 统一表意文字）
#     0x3040 ~ 0x30FF   日文假名
#     0x1F600 ~ 0x1F64F 表情符号
print("'中' 的十六进制码点：", hex(ord("中")))          # 0x4e2d
print("'A'  的十六进制码点：", hex(ord("A")))           # 0x41
print("'😀' 的十六进制码点：", hex(ord("😀")))          # 0x1f600

# 大小写字母的码点是连续的，可以做简单运算（第 4 章学过算术）
print("'A' + 1 的码点对应字符：", chr(ord("A") + 1))    # B
print("'a' 与 'A' 的码点差：", ord("a") - ord("A"))     # 32

# C++ 对比：
#     char c = 'A';
#     int code = (int)c;              // 65，但只对单字节字符安全
#     char b = c + 1;                 // 'B'
#     // 中文字符在 C++ 的 char 里根本放不下，要 (int) 只能拿到第一个字节。
#     // Python 的 ord/chr 对任意 Unicode 字符都成立，这是本质区别。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 3】len() 数的是「字符个数」
# ------------------------------------------------------------------------------
text = "Python 中文"
print("text =", text)
print("len(text) =", len(text))            # 9  = 6 个字母 + 1 个空格 + 2 个汉字

# 同一个字符串，不同编码下「字节数」完全不同
print("UTF-8  字节数：", len(text.encode("utf-8")))     # 13
print("GBK    字节数：", len(text.encode("gbk")))       # 11
print("字符数        ：", len(text))                    # 9

# 为什么 UTF-8 是 13：
#     P y t h o n -> 6 个字节（ASCII 字符 1 字节）
#     空格         -> 1 个字节
#     中、文       -> 各 3 个字节，共 6
#     6 + 1 + 6 = 13
# 为什么 GBK 是 11：
#     6 + 1 + 2 + 2 = 11（GBK 的汉字只占 2 字节）
print("拆开验证（字符数）：", len("Python"), len(" "), len("中"), len("文"))

# C++ 对比：
#     std::string text = "Python 中文";
#     text.size();        // 13（UTF-8 字节数），和 Python 的 len(encode) 相同
#     // 想数「字符数」在 C++ 里必须自己遍历并数「非续字节」的个数。
#     // 结论：C++ 的 size() 相当于 Python 的 len(s.encode("utf-8"))。

print("=" * 72)
print("5.5.2 编码与解码认知")
print("=" * 72)

# ------------------------------------------------------------------------------
# 【知识点 4】str -> bytes：encode() 编码
# ------------------------------------------------------------------------------
# 「编码」= 把字符（str）按某种规则变成字节（bytes）。
ascii_text = "hello"
chinese_text = "中"

print("ascii_text =", ascii_text)
print("类型：", type(ascii_text))
print("编码结果：", ascii_text.encode("utf-8"))       # b'hello'
print("类型：", type(ascii_text.encode("utf-8")))
print("字节数：", len(ascii_text.encode("utf-8")))    # 5

print("chinese_text =", chinese_text)
print("UTF-8 编码：", chinese_text.encode("utf-8"))   # b'\xe4\xb8\xad'
print("UTF-8 字节数：", len(chinese_text.encode("utf-8")))    # 3
print("GBK   编码：", chinese_text.encode("gbk"))     # b'\xd6\xd0'
print("GBK   字节数：", len(chinese_text.encode("gbk")))      # 2

# bytes 的显示形式：b'...' 里，可打印的 ASCII 原样显示，其余用 \x两两十六进制
print("十六进制表示（去掉 \\x 更好看）：", chinese_text.encode("utf-8").hex())   # e4b8ad

# C++ 对比：
#     // C++ 的 std::string 本身就是字节串，不需要「编码」这一步：
#     std::string s = "中";           // 源码文件存成 UTF-8，这里就是 3 个字节
#     s.size();                        // 3
#     // Python 因为区分 str 与 bytes，必须显式 encode，好处是「编码」这件事
#     // 在代码里看得见，不会像 C++ 那样悄悄把「字节」当「字符」用。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 5】bytes -> str：decode() 解码
# ------------------------------------------------------------------------------
# 「解码」= 把字节按某种规则还原成字符。
data = b"\xe4\xb8\xad"
print("字节数据：", data)
print("用 UTF-8 解码：", data.decode("utf-8"))        # 中
print("解码后的类型：", type(data.decode("utf-8")))

# GBK 的字节要用 GBK 解码，用错编码就还原不出来
gbk_data = b"\xd6\xd0"
print("GBK 字节用 GBK 解码：", gbk_data.decode("gbk"))    # 中

# 编码与解码必须成对出现
original = "编程"
round_trip = original.encode("utf-8").decode("utf-8")
print("原串：", original, " 编码后解码：", round_trip, " 相等吗：", original == round_trip)

# C++ 对比：
#     // C++ 没有 decode 这一步，字节就是字节；
#     // 只有在显示或比较「字符」时才需要考虑编码。
#     // Python 的 decode 相当于「按 UTF-8 规则把字节还原成字符」，
#     // 对应 C++ 里手写的 UTF-8 解析函数，或者 ICU 的转换接口。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 6】常用编码一览
# ------------------------------------------------------------------------------
#     utf-8     ：最通用，兼容 ASCII，中文 3 字节，推荐默认使用
#     gbk/gb2312：中文环境老编码，中文 2 字节，只在对接老系统时用到
#     ascii     ：只支持 0~127，遇到中文直接报错
#     latin-1   ：单字节，能「装下」任意字节（解码永不报错，但会得到乱码）
#     utf-16    ：Windows 内部常用，带 BOM，文件更大

print("utf-8 编 '中'：", "中".encode("utf-8"))       # b'\xe4\xb8\xad'
print("gbk   编 '中'：", "中".encode("gbk"))         # b'\xd6\xd0'
print("utf-16 编 '中'：", "中".encode("utf-16"))      # 带 BOM 的 4 个字节

# ascii 只能编英文
print("ascii 编 'abc'：", "abc".encode("ascii"))     # b'abc'
# print("中".encode("ascii"))      # UnicodeEncodeError: 'ascii' codec can't encode ...
print("ascii 遇到中文会抛 UnicodeEncodeError，代码在注释里")

# latin-1 什么字节都收，所以「解码不报错」，但结果是乱的
print("latin-1 解 '中' 的字节：", "中".encode("utf-8").decode("latin-1"))   # ä¸­

# C++ 对比：
#     // C++ 标准库没有编码转换接口，需要 std::wstring_convert（C++17 弃用）
#     // 或 Windows 的 MultiByteToWideChar / Linux 的 iconv。
#     // Python 内置十几种常用编码，encode/decode 一行搞定。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 7】bytes 的基本特征
# ------------------------------------------------------------------------------
raw = b"abc"
print("raw =", raw, " 类型：", type(raw))
print("len(raw) =", len(raw))            # 3
print("raw[0]   =", raw[0])              # 97  取出来是「整数」，不是字符！
print("chr(raw[0]) =", chr(raw[0]))      # a   转成字符看看

# bytes 和 str 不能直接混用（拼接、比较都会出问题）
# print("abc" + b"def")     # TypeError: can only concatenate str (not "bytes") to str
print("str 和 bytes 不能直接相加，必须先统一编码")

# bytes 是不可变的，和 str 一样
# raw[0] = 98               # TypeError: 'bytes' object does not support item assignment
print("bytes 也不可修改")

# C++ 对比：
#     std::string raw = "abc";
#     raw[0];                  // 'a'，是 char 不是 int
#     raw[0] = 'x';            // C++ 的 std::string 可变
#     // Python 的 bytes[i] 返回 int（0~255），要 chr() 才变成字符，
#     // 这一点和 C++ 的 char 行为不同，迁移时容易踩。

print("=" * 72)
print("5.5.3 常见乱码问题初识")
print("=" * 72)

# ------------------------------------------------------------------------------
# 【知识点 8】乱码的本质：编码与解码用了不同的规则
# ------------------------------------------------------------------------------
# 乱码 = 字节没错，但「你以为的规则」和「当初写入的规则」不一致。
wrong = "你好".encode("utf-8").decode("gbk")
print("原文：", "你好")
print("UTF-8 字节：", "你好".encode("utf-8"))
print("按 GBK 解码后：", wrong)          # 浣犲ソ
print("这就是典型的「UTF-8 被当成 GBK 读」的乱码")

wrong_2 = "编码".encode("utf-8").decode("gbk")
print("再试一个：", "编码", "->", wrong_2)     # 缂栫爜

# 注意：这种「成功解码但内容错了」是最难发现的乱码，
#       因为程序不报错，只是文字变得莫名其妙。

# C++ 对比：
#     // C++ 里这种情况更常见：std::string 全程都是字节，
#     // 用错编码时编译器、运行时都不会提醒你，控制台直接显示「锟斤拷」。
#     // Python 至少在「按错误编码解码」时会抛 UnicodeDecodeError，
#     // 能帮你早一点发现问题。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 9】解码失败的两种表现
# ------------------------------------------------------------------------------
# 表现 1：完全解不出来 -> 抛 UnicodeDecodeError
# print(b"\xe4\xb8\xad".decode("gbk"))
# UnicodeDecodeError: 'gbk' codec can't decode byte 0xad in position 2:
#                     illegal multibyte sequence
print("表现 1：字节不符合该编码规则 -> UnicodeDecodeError（代码在注释里）")

# 表现 2：能解出来，但内容是乱的（见知识点 8）
print("表现 2：能解出来但内容错了 -> 静默的乱码，更难查")

# 表现 3：编码时遇到不支持的字符 -> UnicodeEncodeError
# "中".encode("ascii")      # UnicodeEncodeError
print("表现 3：字符不在该编码的字符集里 -> UnicodeEncodeError")

# C++ 对比：
#     // C++ 的 std::string 不会因为这些情况抛异常，
#     // 要么静默产生错误字节，要么直接是未定义行为。
#     // Python 的严格报错其实是在帮你，后期排查成本低得多。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 10】errors 参数：控制「解不出来怎么办」
# ------------------------------------------------------------------------------
# 默认 errors="strict"：直接抛异常。
# 另外两个常用值：
#     errors="ignore"  ：丢掉解不出来的字节
#     errors="replace" ：用 �（U+FFFD）代替
broken = "中文".encode("utf-8")       # b'\xe4\xb8\xad\xe6\x96\x87'

print("strict 会报错，代码在注释里；下面看另外两种：")
# print(broken.decode("gbk", errors="strict"))
print("ignore  ：", repr(broken.decode("gbk", errors="ignore")))
print("replace ：", repr(broken.decode("gbk", errors="replace")))
print("以上两种能跑通，但内容已经不可信，只适合「先跑起来再说」的场景")

# 经验：正式代码里用默认的 strict，出错就让程序停，
#       用 ignore/replace 往往只是把问题藏起来。

# C++ 对比：
#     // C++ 没有对应的 errors 策略，字节错位就是错位，
#     // 只能在解析函数里自己判断「这个字节是不是合法续字节」然后决定丢还是替换。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 11】文件编码与源码编码
# ------------------------------------------------------------------------------
# 1) 源码文件编码：Python 3 默认按 UTF-8 读取 .py 文件，
#    本文件第一行的 `# -*- coding: utf-8 -*-` 是历史习惯，写上更保险。
# 2) 读写文件时要显式指定编码（第 16 章会讲 open），
#    否则会用「系统默认编码」，Windows 上常是 GBK，跨平台就容易乱码。
#
#     正确姿势（第 16 章内容，先看个大概）：
#         f = open("data.txt", "r", encoding="utf-8")
#
# 3) 终端显示编码：终端也要能显示 UTF-8，否则「文件没错、程序没错、显示错了」。
print("本文件的源码编码声明在第一行：", "# -*- coding: utf-8 -*-")
print("推荐原则：全链路统一使用 UTF-8（源码、文件、数据库、终端）")

# C++ 对比：
#     // C++ 源码文件的编码由编译器选项决定（如 MSVC 的 /utf-8），
#     // 读写文件时同样要处理 BOM、换行符、locale 等细节。
#     // Python 3 把「默认 UTF-8」定成了标准行为，省掉了很多配置工作。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 12】常见错误与坑
# ------------------------------------------------------------------------------
# 坑 1：以为 len(s) 就是字节数
s = "中文"
print("坑 1：len(s) =", len(s), " 而 len(s.encode('utf-8')) =", len(s.encode("utf-8")))

# 坑 2：encode 与 decode 写反
# "abc".decode("utf-8")      # AttributeError: 'str' object has no attribute 'decode'
# b"abc".encode("utf-8")     # AttributeError: 'bytes' object has no attribute 'encode'
print("坑 2：str 只能 encode，bytes 只能 decode，方向不能反")

# 坑 3：混用不同编码做加解密
print("坑 3：'中'.encode('utf-8') 与 '中'.encode('gbk') 不相等：",
      "中".encode("utf-8") == "中".encode("gbk"))

# 坑 4：用 latin-1「强行解码」掩盖问题
print("坑 4：latin-1 解码不报错，但得到的是乱码：", "中".encode("utf-8").decode("latin-1"))

# C++ 对比：
#     坑 1 在 C++ 里是反过来的（size() 就是字节数），迁移时特别容易搞混；
#     坑 3 在 C++ 里同样存在（UTF-8 与 GBK 字节不同）；
#     坑 4 对应 C++ 里「按 char 直接打印 UTF-8 字节」的经典乱码。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 13】综合练习：查看一段文本的真实存储形态
# ------------------------------------------------------------------------------
sample = "Python 编码 101"
print("原始文本：", sample)
print("字符数        ：", len(sample))
print("UTF-8 字节数  ：", len(sample.encode("utf-8")))
print("UTF-8 字节    ：", sample.encode("utf-8"))
print("UTF-8 十六进制：", sample.encode("utf-8").hex())

# 逐个字符看码点（这里只取几个，遍历第 7 章才讲）
print("第 0 个字符：", sample[0], " 码点：", ord(sample[0]))
print("第 7 个字符：", sample[7], " 码点：", hex(ord(sample[7])))
print("第 8 个字符：", sample[8], " 码点：", hex(ord(sample[8])))

# 结论：
#     字符数 13，UTF-8 字节数 17，
#     差出来的 4 个字节来自 2 个汉字（每个 3 字节，比 1 字节多 2）
print("字符数 + 2 * 汉字数 = 字节数 ：", 13 + 2 * 2, "==", len(sample.encode("utf-8")))

# C++ 对比：
#     // C++ 想看十六进制字节，需要自己格式化每个 unsigned char：
#     for (unsigned char c : s) printf("%02x", c);
#     // Python 一行 s.encode("utf-8").hex() 就得到同样的结果。

print("=" * 72)
print("本节小结")
print("=" * 72)
print("1. str 是「字符序列」，bytes 是「字节序列」，两者用 encode/decode 互相转换；")
print("2. ord/chr 在字符与码点之间转换，汉字码点集中在 0x4E00 ~ 0x9FFF；")
print("3. len(str) 数字符个数，len(s.encode('utf-8')) 数字节数，两者不同；")
print("4. UTF-8：英文 1 字节、汉字 3 字节；GBK：汉字 2 字节；ascii 遇到中文报错；")
print("5. 乱码的本质是「编码与解码用了不同规则」，能在不报错的情况下静默发生；")
print("6. errors='ignore'/'replace' 能强行跑通，但会掩盖问题，正式代码慎用；")
print("7. 最佳实践：源码、文件读写、终端显示全链路统一 UTF-8。")
