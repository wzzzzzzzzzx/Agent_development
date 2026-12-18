# -*- coding: utf-8 -*-
"""
================================================================================
第 14 章 文件操作
14.3 文件读写模式
================================================================================
本节包含：
    14.3.1 读模式
    14.3.2 写模式
    14.3.3 追加模式
    （附）模式对照表

语法边界说明：
    本节仍然只用「open + close」，不涉及 with（14.4 节）。
    异常处理在第 15 章，所以「文件不存在」「只能读不能写」这类会抛异常的调用
    一律注释掉，并写明异常类型；能提前判断的用 os.path.exists 判断，
    能查状态的用 f.readable() / f.writable() 查。
    所有演示文件都在 tempfile.gettempdir() 下，用完 os.remove。
================================================================================
"""

import os
import tempfile

base = tempfile.gettempdir()

print("=" * 72)
print("14.3.1 读模式")
print("=" * 72)

# ------------------------------------------------------------------------------
# 【知识点 1】'r' 是默认模式，可以不写
# ------------------------------------------------------------------------------
# open(path) 等价于 open(path, "r")，也等价于 open(path, "rt")。
#     r = read（读）
#     t = text（文本模式，默认值，可以省略）
# 完整写法 open(path, "r", encoding="utf-8") 是最清楚的，建议一直写全。
path_r = os.path.join(base, "py_study_demo_14_3_r.txt")

f = open(path_r, "w", encoding="utf-8")
f.write("第一行\n第二行\n")
f.close()

f = open(path_r, encoding="utf-8")          # 没写模式 = "r"
print("默认模式：", f.mode)                   # r
print("能读吗：", f.readable())               # True
print("能写吗：", f.writable())               # False
print("内容：", repr(f.read()))               # '第一行\n第二行\n'
f.close()

# C++ 对比：
#     std::ifstream in(path);      // ifstream 就是「只读」，默认模式
#     std::ofstream out(path);     // ofstream 就是「只写」
#     // C++ 靠「类」区分读/写，Python 靠「模式字符串」区分——
#     // 同一个 open 函数，换模式就换行为。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 2】文件不存在时：'r' 抛 FileNotFoundError
# ------------------------------------------------------------------------------
# 这是文件操作里最常见的异常。注意它继承自 OSError，属于「运行时才可能发生」的错误。
missing = os.path.join(base, "py_study_demo_14_3_not_exist.txt")
print("这个文件存在吗：", os.path.exists(missing))      # False

# 下面这行会抛异常，所以注释掉：
# open(missing, "r", encoding="utf-8")
#     -> FileNotFoundError: [Errno 2] No such file or directory: '...'

# 没有 try/except 时（第 15 章才学），标准做法是先用 os.path.exists 判断：
if os.path.exists(missing):
    f = open(missing, "r", encoding="utf-8")
    text = f.read()
    f.close()
    print("读到了：", text)
else:
    print("文件不存在，跳过读取（这里就是「先判断再操作」的写法）")
# 文件不存在，跳过读取（这里就是「先判断再操作」的写法）

# C++ 对比：
#     std::ifstream in(missing);        // 不抛异常，只是 in.is_open() == false
#     if (!in.is_open()) { /* 处理 */ }
#     // 或者打开异常：in.exceptions(std::ios::failbit);
#     // Python 默认「失败就抛异常」，所以不写 try 的话就必须先判断存在性；
#     // C++ 默认「静默失败」，必须自己查 is_open()——两种风格各有坑。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 3】'r' 模式只能读，不能写
# ------------------------------------------------------------------------------
# 用 readable()/writable() 可以提前查，不会抛异常：
f = open(path_r, "r", encoding="utf-8")
print("readable()：", f.readable())     # True
print("writable()：", f.writable())     # False

# 硬要写就会抛异常，所以注释掉：
# f.write("试试\n")
#     -> io.UnsupportedOperation: not writable
print("往 'r' 模式的句柄里 write -> io.UnsupportedOperation: not writable（已注释）")
f.close()

# C++ 对比：
#     std::ifstream in(path);
#     in << "x";          // 编译期就报错：ifstream 没有 operator<<
#     // C++ 在编译期拦住；Python 在运行期抛 io.UnsupportedOperation。
#     // 也就是说 Python 这类错误只能靠测试发现，C++ 靠编译器发现。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 4】'r' 模式的指针初始位置是「开头」
# ------------------------------------------------------------------------------
f = open(path_r, "r", encoding="utf-8")
print("打开后指针位置：", f.tell())          # 0（文件开头）
f.close()

# 对比 'a' 模式（后面 14.3.3 讲）：指针在末尾，所以写进去是「接在后面」。

# C++ 对比：
#     // ifstream 打开后 get 指针在开头；ofstream 打开后 put 指针在开头（但文件已清空）；
#     // ofstream 用 ios::app 时 put 指针才会被强制移到末尾。

print("=" * 72)
print("14.3.2 写模式")
print("=" * 72)

# ------------------------------------------------------------------------------
# 【知识点 5】'w'：文件不存在就创建，存在就「清空」
# ------------------------------------------------------------------------------
# 这是 'w' 最危险也最需要记住的一点：它不是「打开原文件」，而是「清空重写」。
path_w = os.path.join(base, "py_study_demo_14_3_w.txt")
print("写之前文件存在吗：", os.path.exists(path_w))       # False

f = open(path_w, "w", encoding="utf-8")     # 不存在 -> 创建
f.write("第一次写的内容\n")
f.close()
print("写之后文件存在吗：", os.path.exists(path_w))       # True

f = open(path_w, "w", encoding="utf-8")     # 存在 -> 立刻清空！
print("刚打开 'w' 时能读到什么：", repr(f.read()) if f.readable() else "不可读")
# 不可读
f.write("第二次写的内容\n")
f.close()

f = open(path_w, "r", encoding="utf-8")
print("最终内容：", repr(f.read()))          # '第二次写的内容\n'
f.close()
print("结论：'w' 打开的那一刻，旧内容就已经没了（不是等 write 才清）")

# C++ 对比：
#     std::ofstream out(path);                      // 默认带 trunc，等于 "w"
#     std::ofstream out2(path, std::ios::trunc);    // 显式写出来更清楚
#     // 同样是「构造时清空」。想保留旧内容必须加 std::ios::app。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 6】'w' 只能写，不能读
# ------------------------------------------------------------------------------
f = open(path_w, "w", encoding="utf-8")
print("writable()：", f.writable())     # True
print("readable()：", f.readable())     # False

# 硬要读就会抛异常，所以注释掉：
# f.read()
#     -> io.UnsupportedOperation: not readable
print("往 'w' 模式的句柄里 read -> io.UnsupportedOperation: not readable（已注释）")
f.close()

# C++ 对比：
#     // 同理：ofstream 没有 operator>> / getline，编译期就过不去。
#     // 想在同一个流里又读又写，C++ 用 std::fstream；Python 用带 "+" 的模式。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 7】'w' 会创建文件，但不会创建「目录」
# ------------------------------------------------------------------------------
# 如果父目录不存在，'w' 也无法创建，会抛 FileNotFoundError：
sub_dir = os.path.join(base, "py_study_demo_14_3_dir", "deeper")
print("父目录存在吗：", os.path.isdir(sub_dir))         # False
# open(os.path.join(sub_dir, "a.txt"), "w", encoding="utf-8")
#     -> FileNotFoundError: [Errno 2] No such file or directory
print("目录不存在时 open(..., 'w') -> FileNotFoundError（已注释）")
print("正确做法：写入前先 os.makedirs(目录, exist_ok=True)（14.4.3 会再强调）")

# C++ 对比：
#     std::ofstream out("a/b/c.txt");     // 目录不存在同样失败，只是不抛异常
#     // C++17 用 std::filesystem::create_directories("a/b") 先建目录，
#     // 与 Python 的 os.makedirs(..., exist_ok=True) 对应。

print("=" * 72)
print("14.3.3 追加模式")
print("=" * 72)

# ------------------------------------------------------------------------------
# 【知识点 8】'a'：末尾追加，不破坏原有内容
# ------------------------------------------------------------------------------
path_a = os.path.join(base, "py_study_demo_14_3_a.log")

f = open(path_a, "w", encoding="utf-8")     # 先造一个已有内容的文件
f.write("第一行\n")
f.close()

f = open(path_a, "a", encoding="utf-8")     # 追加：旧内容保留
print("'a' 模式 open 后指针位置：", f.tell())
# 10（在文件末尾；"第一行\n" 是 3 个汉字 + 1 个换行 = 10 个字节）
f.write("第二行\n")
f.close()

f = open(path_a, "a", encoding="utf-8")
f.write("第三行\n")
f.close()

f = open(path_a, "r", encoding="utf-8")
print("追加两次后的内容：", repr(f.read()))
# '第一行\n第二行\n第三行\n'
f.close()

# C++ 对比：
#     std::ofstream out(path, std::ios::app);
#     // 注意：只写 std::ios::out 会 trunc（清空），必须显式 app 才是追加。
#     // 而且 app 模式下每次写都自动 seek 到末尾，和 Python 的 'a' 一样。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 9】'a'：文件不存在时自动创建
# ------------------------------------------------------------------------------
path_new = os.path.join(base, "py_study_demo_14_3_new.log")
print("追加前存在吗：", os.path.exists(path_new))       # False
f = open(path_new, "a", encoding="utf-8")
f.write("这条日志让文件被创建出来\n")
f.close()
print("追加后存在吗：", os.path.exists(path_new))       # True

# 所以日志文件不需要「先手工建一个空文件」再写：
#     直接 open(path, "a") 就行，第一次写会自动创建。

# C++ 对比：
#     // 同理：std::ofstream(path, std::ios::app) 也会自动创建不存在的文件。
#     // 这是 ofstream / 'w' / 'a' 的共同点：open 时文件不存在就创建。

os.remove(path_new)

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 10】'a' 也只能写，不能读
# ------------------------------------------------------------------------------
f = open(path_a, "a", encoding="utf-8")
print("writable()：", f.writable())     # True
print("readable()：", f.readable())     # False
# f.read()     # -> io.UnsupportedOperation: not readable
print("往 'a' 模式的句柄里 read -> io.UnsupportedOperation: not readable（已注释）")
f.close()

# 想「追加完立刻读回来」，要么关掉重新以 'r' 打开（推荐，语义清楚），
# 要么用 'a+'（下面讲，但要注意指针位置）。

# C++ 对比：
#     std::ofstream 同样只能写；要读写兼备用 std::fstream + ios::in | ios::app。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 11】'a' 与 'w' 的累积效果对比（一张表看清）
# ------------------------------------------------------------------------------
path_cmp = os.path.join(base, "py_study_demo_14_3_cmp.txt")

print("用 w 连写三次（每次都清空）：")
for i in range(1, 4):
    f = open(path_cmp, "w", encoding="utf-8")
    f.write("第 " + str(i) + " 次\n")
    f.close()
f = open(path_cmp, "r", encoding="utf-8")
print("   结果：", repr(f.read()))          # '第 3 次\n'
f.close()

print("用 a 连写三次（每次追加）：")
for i in range(1, 4):
    f = open(path_cmp, "a", encoding="utf-8")
    f.write("第 " + str(i) + " 次\n")
    f.close()
f = open(path_cmp, "r", encoding="utf-8")
print("   结果：", repr(f.read()))
# '第 3 次\n第 1 次\n第 2 次\n第 3 次\n'
f.close()

os.remove(path_cmp)

# C++ 对比：
#     // 完全一致：trunc 与 app 的区别，循环写多次最能体现。

print("=" * 72)
print("附：模式对照表")
print("=" * 72)

# ------------------------------------------------------------------------------
# 【知识点 12】按「能不能读 / 能不能写 / 是否清空」三列记
# ------------------------------------------------------------------------------
# 基础三兄弟（都不带 +，都是「只能干一件事」）：
print("模式              可读  可写  说明")
print("  'r'  (默认)     是    否   文件必须存在，否则 FileNotFoundError")
print("  'w'             否    是   不存在则创建；存在则清空（危险！）")
print("  'a'             否    是   不存在则创建；永远写到末尾")
print("")
# 带 + 的「读写」组合（每个都要记清「清不清空」「指针在哪」）：
print("带 + 的读写模式：")
print("  'r+'            是    是   不清空；文件必须存在；指针在开头，写会覆盖开头")
print("  'w+'            是    是   清空！文件必须存在或创建；指针在开头")
print("  'a+'            是    是   不清空；指针在末尾，读之前要先 seek(0)")
print("")
# 文本 / 二进制：
print("文本与二进制（可与上面任意组合）：")
print("  't'             文本模式，是默认值，可省略：'r' == 'rt'")
print("  'b'             二进制模式：'rb' / 'wb' / 'ab'，不能传 encoding")
print("  'x'             独占创建：文件已存在就 FileExistsError（防误覆盖）")

# C++ 对比：
#     // C++ 用「位或组合标志」，没有统一的模式字符：
#     std::ios::in / std::ios::out / std::ios::app / std::ios::trunc / std::ios::binary
#     // 对照关系：'r' → in；'w' → out|trunc；'a' → out|app；'b' → binary；'+' → in|out
#     // Python 用一串字符表达同一件事，写起来短，但必须记住每个字符的含义。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 13】带 + 的模式实测：三个模式的差别在「清空」和「指针」
# ------------------------------------------------------------------------------
path_plus = os.path.join(base, "py_study_demo_14_3_plus.txt")

# 'r+'：不清空，指针在开头 -> 写入会「覆盖」开头几个字符，后面的内容还在
f = open(path_plus, "w", encoding="utf-8")
f.write("ABCDEFG\n")
f.close()
f = open(path_plus, "r+", encoding="utf-8")
print("'r+' 可读：", f.readable(), " 可写：", f.writable())    # True True
f.write("XY")                                  # 覆盖前 2 个字符
f.seek(0)                                      # 写完要 seek 回开头才能读
print("'r+' 写入 XY 后：", repr(f.read()))      # 'XYCDEFG\n'
f.close()

# 'w+'：先清空，再读写
f = open(path_plus, "w+", encoding="utf-8")
print("'w+' 打开后指针位置：", f.tell())        # 0
f.write("HELLO\n")
f.seek(0)
print("'w+' 写入后读回：", repr(f.read()))      # 'HELLO\n'
f.close()

# 'a+'：不清空，写永远在末尾；想读必须 seek 到前面
f = open(path_plus, "a+", encoding="utf-8")
f.write("WORLD\n")                             # 追加到末尾
print("'a+' 写完后的指针位置：", f.tell())      # 12（末尾）
f.seek(0)
print("'a+' seek(0) 后读回：", repr(f.read()))  # 'HELLO\nWORLD\n'
f.close()

os.remove(path_plus)

# 一句话记忆：
#     r+ = 只加「写」能力，不清空，容易覆盖数据；
#     w+ = 加了「读」能力，但会清空；
#     a+ = 加了「读」能力，不清空，但写永远在末尾。

# C++ 对比：
#     std::fstream f(path, std::ios::in | std::ios::out);              // ≈ "r+"
#     std::fstream f(path, std::ios::in | std::ios::out | std::ios::trunc);  // ≈ "w+"
#     std::fstream f(path, std::ios::in | std::ios::out | std::ios::app);    // ≈ "a+"
#     // C++ 用位或组合标志，Python 用字符组合，表达力等价。
#     // 两者共同点：写完再读之前，都必须先把指针挪回去（C++ 是 seekg/seekp）。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 14】二进制模式：'b' 不能和 encoding 一起用
# ------------------------------------------------------------------------------
path_bin = os.path.join(base, "py_study_demo_14_3_bin.dat")

f = open(path_bin, "wb")            # 二进制写，不传 encoding
f.write(b"\x00\x01\x02\xff")
f.close()
f = open(path_bin, "rb")
data = f.read()
f.close()
print("二进制读到的字节：", data)            # b'\x00\x01\x02\xff'
print("长度：", len(data))                   # 4

# 二进制模式下传 encoding 会抛异常，所以注释掉：
# open(path_bin, "rb", encoding="utf-8")
#     -> ValueError: binary mode doesn't take an encoding argument
print("'rb' 传 encoding -> ValueError: binary mode doesn't take an encoding（已注释）")

os.remove(path_bin)

# 顺序可以写反：'rb' 与 'br' 等价，'r+b' 与 'rb+' 也等价。
# 但习惯上把 b 放最后，可读性最好。

# C++ 对比：
#     std::fstream f(path, std::ios::in | std::ios::out | std::ios::binary);
#     // C++ 的 binary 是「关闭换行转换」，不会改变数据类型（永远是 char）；
#     // Python 的 b 是「切换成 bytes 世界」，连 read() 的返回类型都变了。

# 本节演示文件清理
if os.path.exists(path_r):
    os.remove(path_r)
if os.path.exists(path_w):
    os.remove(path_w)
if os.path.exists(path_a):
    os.remove(path_a)
print("本节演示文件已全部删除")

print("=" * 72)
print("本节小结")
print("=" * 72)
print("1. 'r' 是默认模式，文件不存在直接抛 FileNotFoundError；不写 try 就先 os.path.exists 判断；")
print("2. 'r' 只能读不能写（writable() 为 False），硬写抛 io.UnsupportedOperation: not writable；")
print("3. 'w' 文件不存在则创建、存在则在「打开的那一刻」清空，只能写不能读；")
print("4. 'w' 不会创建父目录，目录不存在同样抛 FileNotFoundError，要先 os.makedirs；")
print("5. 'a' 不清空旧内容、写到末尾、文件不存在则自动创建，是日志文件的标准模式；")
print("6. 三个基础模式都只能干一件事；带 + 的 r+/w+/a+ 才能又读又写，")
print("   差别在「是否清空」与「初始指针位置」，写完再读要记得 seek(0)；")
print("7. 't' 是默认的文本模式（'r' == 'rt'），'b' 切到字节世界且不能传 encoding；")
print("8. 'x' 是「独占创建」，文件已存在就抛 FileExistsError，适合防止误覆盖配置。")
