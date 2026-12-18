# -*- coding: utf-8 -*-
"""
================================================================================
第 14 章 文件操作
14.2 文件读写操作
================================================================================
本节包含：
    14.2.1 打开与关闭文件
    14.2.2 读取文本内容
    14.2.3 写入与追加内容

语法边界说明：
    本节统一用「手动 open + 手动 close」的写法，把「文件必须关」这件事讲透；
    自动关闭的 with 语句留到 14.4 节。异常处理（try/except）在第 15 章，
    所以会抛异常的语句一律注释掉并注明异常类型。
    所有演示文件都在 tempfile.gettempdir() 下，用完立即 os.remove，不留垃圾。
================================================================================
"""

import os
import tempfile

base = tempfile.gettempdir()

print("=" * 72)
print("14.2.1 打开与关闭文件")
print("=" * 72)

# ------------------------------------------------------------------------------
# 【知识点 1】open() 返回的是「文件对象」，不是文件内容
# ------------------------------------------------------------------------------
# open(路径, 模式, encoding=...) 这一步只做三件事：
#     1) 向操作系统申请打开一个文件（拿到文件描述符 fd）；
#     2) 包一层 Python 的「文件对象」（TextIOWrapper）；
#     3) 把当前位置定位到开头（或末尾，取决于模式）。
# 真正的读写要调用这个对象的方法。
path_a = os.path.join(base, "py_study_demo_14_2_open.txt")

f = open(path_a, "w", encoding="utf-8")
print("文件对象的类型：", type(f).__name__)      # TextIOWrapper
print("它记录的名字：", os.path.basename(f.name))
# py_study_demo_14_2_open.txt
print("打开模式：", f.mode)                      # w
print("编码：", f.encoding)                      # utf-8
print("当前是否已关闭：", f.closed)               # False

f.write("第一行内容\n")
f.close()
print("close 之后：", f.closed)                  # True

# C++ 对比：
#     std::ofstream f(path);          // 构造即打开，f.is_open() 表示成功
#     f << "第一行内容\n";            // 直接用 operator<< 写
#     f.close();                      // f.is_open() 变 false
#     // C++ 的流对象「本身」就代表打开的文件；
#     // Python 的 open() 是函数，返回一个对象，两者只是写法不同，语义一样。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 2】文件对象的主要成员（先认识，后面逐个用）
# ------------------------------------------------------------------------------
# 用 dir() 能看到全部成员，这里按用途分组（筛选用 8.1 节的推导式）：
all_names = [m for m in dir(f) if not m.startswith("_")]
need = ["close", "read", "readline", "readlines", "write", "writelines",
        "seek", "tell", "flush", "name", "mode", "encoding"]
print("常用成员是否都存在：", all(x in all_names for x in need))      # True

# 分组记忆：
#     状态：closed / name / mode / encoding     读：read / readline / readlines
#     写：write / writelines / truncate    指针：seek / tell    收尾：close / flush

# C++ 对比：
#     // C++ 的文件对象是「流」，用 operator>> / operator<< / getline / read / write；
#     // Python 的文件对象没有运算符重载，一切走方法调用（read/write），
#     // 好处是显式，坏处是没法写 f << x。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 3】为什么 close() 必须调用：三个具体后果
# ------------------------------------------------------------------------------
# 后果 1：缓冲区里的数据可能还没落盘。
#         Python 的文本写入是「带缓冲」的：write() 只是把内容放进内存缓冲区，
#         攒够一定量才真正写磁盘。不 close() 就可能丢掉最后一段数据。
path_buf = os.path.join(base, "py_study_demo_14_2_buf.txt")

f = open(path_buf, "w", encoding="utf-8")
f.write("这段内容还在缓冲区里\n")
# 此时既没 close 也没 flush，另开一个句柄去读，看到的是空：
f2 = open(path_buf, "r", encoding="utf-8")
print("未 flush 时另一个句柄读到：", repr(f2.read()))     # ''
f2.close()

f.flush()                       # flush = 把缓冲区立刻刷到磁盘，但不关闭
f2 = open(path_buf, "r", encoding="utf-8")
print("flush 之后读到：", repr(f2.read()))                # '这段内容还在缓冲区里\n'
f2.close()
f.close()                       # 最终还是要关

# 后果 2：文件描述符泄漏。每进程能打开的文件数有限（macOS 默认 256~10240），
#         循环里反复 open 不 close，几百次就会 OSError: Too many open files；
#         后果 3：Windows 上没关闭的文件，别的进程可能删不掉、改不了。

# C++ 对比：
#     // C++ 的 ofstream 析构时自动 close（RAII），所以「忘记关」通常不会出事；
#     // Python 的文件对象没有析构保证（虽然 CPython 靠引用计数能兜住大多数情况，
#     // 但那是实现细节，PyPy 或循环引用下就不保证了）。
#     // 所以在 Python 里必须显式 close，或者用 14.4 节的 with。

print("-" * 72)

# 补充：关闭后的文件对象基本「作废」了，再写会抛异常（这是好事，比静默失效强）。
# f.write("还想再写\n")        # ValueError: I/O operation on closed file
print("关闭后再 write -> ValueError: I/O operation on closed file（已注释）")
print("但 f.closed 这种读取状态的属性仍可用：", f.closed)     # True

os.remove(path_buf)

# C++ 对比：
#     // C++ 关掉流之后再 << 不抛异常，只是置 failbit，流「静默失效」，
#     // 必须写 if (!f) 才查得出来；Python 直接抛 ValueError，更容易发现。

print("=" * 72)
print("14.2.2 读取文本内容")
print("=" * 72)

# 准备一个 3 行的演示文件，每行都以 \n 结尾
path_r = os.path.join(base, "py_study_demo_14_2_read.txt")
f = open(path_r, "w", encoding="utf-8")
f.write("第一行\n")
f.write("第二行\n")
f.write("第三行\n")
f.close()
print("演示文件准备完毕：", os.path.basename(path_r))

# ------------------------------------------------------------------------------
# 【知识点 5】read()：一次性读全部，返回一个 str
# ------------------------------------------------------------------------------
f = open(path_r, "r", encoding="utf-8")
whole = f.read()
f.close()
print("read() 结果：", repr(whole))
# '第一行\n第二行\n第三行\n'
print("字符数：", len(whole))          # 12：每行 3 个汉字 + 1 个换行，共 3 行
print("行数（splitlines）：", len(whole.splitlines()))    # 3

# read() 是「一次性」的：读完后指针停在末尾，紧接着再读只会得到 ''
f = open(path_r, "r", encoding="utf-8")
first_read = f.read()
second_read = f.read()          # 指针已在末尾
f.close()
print("第一次 read 长度：", len(first_read), " 紧接着再 read：", repr(second_read))
# 12  ''

# C++ 对比：
#     std::ifstream in(path);
#     std::string all((std::istreambuf_iterator<char>(in)), std::istreambuf_iterator<char>());
#     // 或者 in.seekg(0, std::ios::end); auto n = in.tellg(); 再 read 到 buffer。
#     // C++ 想「一次读全部」比 Python 啰嗦得多，Python 的 read() 是现成的。
print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 6】read(n)：只读 n 个「字符」（文本模式下不是字节）
# ------------------------------------------------------------------------------
f = open(path_r, "r", encoding="utf-8")
print("read(3) ：", repr(f.read(3)))        # '第一行'
print("read(2) ：", repr(f.read(2)))        # '\n第'
print("read(5) ：", repr(f.read(5)))        # '二行\n第三'
print("剩余全部：", repr(f.read()))         # '行\n'
f.close()

# 注意：文本模式的 n 是字符数；二进制模式下才是字节数。
# 所以「按字节截断」必须用 "rb"（14.1.3 讲过）。

# C++ 对比：
#     char buf[4];
#     in.read(buf, 3);            // 严格 3 个字节，不是 3 个字符
#     // C++ 的流只认字节，字符宽度要靠 std::wistream / codecvt 另行处理。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 7】readline()：每次读一行，返回含 \n 的 str
# ------------------------------------------------------------------------------
f = open(path_r, "r", encoding="utf-8")
print("第 1 次 readline：", repr(f.readline()))    # '第一行\n'
print("第 2 次 readline：", repr(f.readline()))    # '第二行\n'
print("第 3 次 readline：", repr(f.readline()))    # '第三行\n'
print("第 4 次 readline：", repr(f.readline()))    # ''  <- 读完返回空串，不是异常
f.close()

# 读完后返回空字符串 ''，这就是「用 while 循环读到结尾」的判断依据：
f = open(path_r, "r", encoding="utf-8")
line = f.readline()
count = 0
while line != "":
    count += 1
    line = f.readline()
f.close()
print("while + readline 数出的行数：", count)      # 3

# C++ 对比：
#     std::string line;
#     while (std::getline(in, line)) { ++count; }
#     // std::getline 会「吃掉并丢弃」换行符，读出的 line 不带 '\n'；
#     // Python 的 readline() 会「保留」换行符，需要自己 strip。
#     // 这是两者最容易踩反的差异：C++ 默认不带 \n，Python 默认带 \n。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 8】readlines()：一次性读成「列表」，每个元素一行
# ------------------------------------------------------------------------------
f = open(path_r, "r", encoding="utf-8")
lines = f.readlines()
f.close()
print("readlines() 结果：", lines)
# ['第一行\n', '第二行\n', '第三行\n']
print("元素个数：", len(lines))               # 3
print("类型：", type(lines).__name__)         # list

# 想拿到「干净」的字符串，用推导式去掉换行（8.1 节的推导式 + 5.3 节的 rstrip）
clean = [s.rstrip("\n") for s in lines]
print("去掉换行后：", clean)                   # ['第一行', '第二行', '第三行']

# C++ 对比：
#     std::vector<std::string> lines;
#     std::string line;
#     while (std::getline(in, line)) lines.push_back(line);
#     // C++ 没有现成的 readlines()，得自己写这个 3 行循环。
#     // 而且 getline 已经去掉了 \n，等价于 Python 的 [s.rstrip("\n") for s in ...]。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 9】for line in f：逐行遍历，最推荐的读法
# ------------------------------------------------------------------------------
# 优点：一次只在内存里放一行，读多大的文件都不会爆内存；readlines() 则要全读进内存。
print("for 循环逐行（直接 print 会多一个空行，因为行本身带 \\n）：")
f = open(path_r, "r", encoding="utf-8")
for line in f:
    print("   ", line)
f.close()
# 这 6 行注释掉的是它真实的输出（每行后面多一个空行，因为行里已经带了 \n）：
#     第一行 / （空行） / 第二行 / （空行） / 第三行 / （空行）

# 正确姿势：用 end="" 抑制 print 自己的换行
print("  用 end='' 抑制 print 自己的换行：")
f = open(path_r, "r", encoding="utf-8")
for line in f:
    print("   ", line, end="")
f.close()
print()     # 补一个换行，避免和下一段输出粘在一起

# C++ 对比：
#     // 对应写法：
#     std::string line;
#     while (std::getline(in, line)) std::cout << "   " << line << "\n";
#     // C++ 里不需要「抑制多余换行」，因为 getline 已经把 \n 去掉了。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 10】行尾 \n 的处理：三种手法怎么选
# ------------------------------------------------------------------------------
#     1) rstrip("\n")   只去换行，保留行尾空格（最精确，推荐处理数据时用）
#     2) rstrip()       去掉所有行尾空白（含空格、\t、\r），适合宽松场景
#     3) splitlines()   把整段文本按「各种换行」切成列表，不保留换行符
line_demo = "  数据一行  \r\n"
print("原始：", repr(line_demo))
print("rstrip('\\n') ：", repr(line_demo.rstrip("\n")))    # '  数据一行  \r'
print("rstrip()     ：", repr(line_demo.rstrip()))         # '  数据一行'
print("splitlines() ：", repr(line_demo.splitlines()))     # ['  数据一行  ']

# 为什么 Windows 文件会带 \r？它用 \r\n 换行。文本模式下 Python 默认做「通用换行」转换，
# 把 \r\n 统一成 \n，所以正常读取看不到 \r；只有二进制模式或手工拼字符串才要提防。

# C++ 对比：
#     // C++ 在 Windows 上写 "\n" 会被自动转成 "\r\n"（文本模式），读的时候再转回来；
#     // 打开时加 std::ios::binary 就关掉这个转换。
#     // Python 的文本模式默认也做同样的转换（newline=None 时）。

print("-" * 72)

# 知识点补充：文件对象内部有一个「当前位置」，读写都从这儿往后走；
# tell() 看位置、seek(0) 回到开头（文本模式下 tell 的值是字节偏移，不是字符数）。
# 所以 read() 之后想重新读，必须 seek(0)。

os.remove(path_r)

print("=" * 72)
print("14.2.3 写入与追加内容")
print("=" * 72)

# ------------------------------------------------------------------------------
# 【知识点 12】write() 不会自动加换行
# ------------------------------------------------------------------------------
# 这是新手最常见的「写出来全挤在一行」的原因：write 是原样写入，
# 想要分行就必须自己在字符串里加 "\n"。
path_w = os.path.join(base, "py_study_demo_14_2_write.txt")

f = open(path_w, "w", encoding="utf-8")
f.write("苹果")                # 没有 \n
f.write("香蕉")                # 紧贴着上一行
f.write("橘子\n")              # 只有这里才有换行
f.close()

f = open(path_w, "r", encoding="utf-8")
text = f.read()
f.close()
print("不加换行的结果：", repr(text))     # '苹果香蕉橘子\n'

# 正确写法：每行自己带 \n
f = open(path_w, "w", encoding="utf-8")     # "w" 会清空重写
f.write("苹果\n")
f.write("香蕉\n")
f.write("橘子\n")
f.close()
f = open(path_w, "r", encoding="utf-8")
text = f.read()
f.close()
print("每行带 \\n 的结果：", repr(text))
# '苹果\n香蕉\n橘子\n'

# C++ 对比：
#     out << "苹果";          // operator<< 同样不自动加换行
#     out << "香蕉" << "\n";  // 要自己加；或者用 std::endl（加换行 + flush）
#     // 完全一致：C++ 也没有「自动一行一条」的写入。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 13】writelines()：写一个「字符串序列」，同样不加换行
# ------------------------------------------------------------------------------
# 名字有欺骗性：它不是「按行写」，而是「把序列里每个元素依次 write 一遍」。
# 所以元素里有没有 \n，完全由你决定。
rows = ["张三,88\n", "李四,92\n", "王五,79\n"]
f = open(path_w, "w", encoding="utf-8")
f.writelines(rows)
f.close()
f = open(path_w, "r", encoding="utf-8")
print("writelines（元素自带 \\n）：", repr(f.read()))
# '张三,88\n李四,92\n王五,79\n'
f.close()

# 元素不带 \n 的后果：全糊成一行
f = open(path_w, "w", encoding="utf-8")
f.writelines(["张三,88", "李四,92", "王五,79"])
f.close()
f = open(path_w, "r", encoding="utf-8")
print("writelines（元素不带 \\n）：", repr(f.read()))
# '张三,88李四,92王五,79'
f.close()

# 常见补救：用推导式补换行（等价于 "\n".join(rows) + "\n"）
rows2 = ["张三,88", "李四,92", "王五,79"]
f = open(path_w, "w", encoding="utf-8")
f.writelines(r + "\n" for r in rows2)   # 传生成器也行，writelines 只要求可迭代
f.close()

# C++ 对比：
#     // C++ 里没有 writelines，等价写法是：
#     for (auto& r : rows) out << r;
#     // Python 的 writelines 只是把这个循环收进一个方法，避免 Python 层的循环开销。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 14】"w" 覆盖 与 "a" 追加 的直观对比
# ------------------------------------------------------------------------------
path_wa = os.path.join(base, "py_study_demo_14_2_wa.txt")

f = open(path_wa, "w", encoding="utf-8")     # 第一次：w 模式写入
f.write("第一版内容\n")
f.close()

# 第二次：还是 w 模式 -> 旧内容被清空（很多人误以为是「接着写」）
f = open(path_wa, "w", encoding="utf-8")
f.write("第二版内容\n")
f.close()
f = open(path_wa, "r", encoding="utf-8")
print("两次 w 之后：", repr(f.read()))      # '第二版内容\n'   <- 第一版没了
f.close()

# 换成 a 模式 -> 旧内容保留，新内容接在后面
f = open(path_wa, "a", encoding="utf-8")
f.write("追加的一行\n")
f.close()
f = open(path_wa, "a", encoding="utf-8")
f.write("再追加一行\n")
f.close()
f = open(path_wa, "r", encoding="utf-8")
print("a 模式追加两次后：", repr(f.read()))
# '第二版内容\n追加的一行\n再追加一行\n'
f.close()

# 记忆：w = write（重写整篇），a = append（续写末尾）。
# 日志用 a，配置用 w。写错了清空线上配置文件，是常见事故。

# C++ 对比：
#     std::ofstream out(path);                       // 默认 trunc，等于 "w"
#     std::ofstream out2(path, std::ios::app);       // 等于 "a"
#     // 名字也一一对应：ofstream 默认会 truncate，所以「只想追加」必须显式加 ios::app。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 15】flush 的意义：不关闭也要让数据落盘
# ------------------------------------------------------------------------------
# 场景：程序长时间运行、不断写日志，但不会随时关闭文件。
# 如果只靠缓冲区攒数据，进程被 kill 掉，最后一段日志就没了。
# flush() 把缓冲区推给操作系统（但不关闭文件），就能让数据尽早可见。
path_flush = os.path.join(base, "py_study_demo_14_2_flush.log")

f = open(path_flush, "a", encoding="utf-8")
f.write("[INFO] 开始处理\n")
# 此时如果进程被杀，这一行大概率丢失（还在缓冲区）
f.flush()                            # 刷盘：现在别的进程就能读到这一行
f2 = open(path_flush, "r", encoding="utf-8")
print("flush 后别的句柄能立刻读到：", repr(f2.read()))
# '[INFO] 开始处理\n'
f2.close()
f.write("[INFO] 处理完成\n")
f.close()                            # close 内部会先 flush，所以这是安全的
# 补充：close() = flush() + 释放文件描述符，所以 flush 的意义就是「不关也能落盘」。

# C++ 对比：
#     out << "[INFO] 开始处理\n";
#     out.flush();                     // 同名同义
#     out << std::endl;                // endl = "\n" + flush（略微影响性能）
#     // 只要不是用 std::endl，C++ 也会把数据攒在缓冲区，同样有「丢了最后一段」的风险。

os.remove(path_a)
os.remove(path_w)
os.remove(path_wa)
os.remove(path_flush)
print("本节演示文件已全部删除")

print("=" * 72)
print("本节小结")
print("=" * 72)
print("1. open() 返回文件对象（TextIOWrapper），真正的读写都靠它的方法，模式由第二个参数决定；")
print("2. 必须显式 close()：否则缓冲区数据可能丢、文件描述符会泄漏，关闭后再操作抛 ValueError；")
print("3. 读全部用 read()，读 n 个字符用 read(n)，按行用 readline()/readlines()，逐行遍历用 for line in f；")
print("4. 文本模式的 read(n) 按字符算；但 tell() 返回的是不透明的位置值（底层是字节偏移），只能用于 seek；")
print("5. Python 的 readline()/for line 会保留行尾 \\n，需要自己 rstrip 或 print 时加 end=''；")
print("6. write() 和 writelines() 都不会自动加换行，要分行必须自己写 \\n；")
print("7. 'w' 会清空原文件（不是续写），'a' 才是追加；日志用 a、配置用 w；")
print("8. flush() 让缓冲区立刻落盘但不关闭文件，close() = flush + 释放描述符。")
