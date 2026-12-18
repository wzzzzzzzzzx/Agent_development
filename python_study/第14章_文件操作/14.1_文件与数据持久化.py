# -*- coding: utf-8 -*-
"""
================================================================================
第 14 章 文件操作
14.1 文件与数据持久化
================================================================================
本节包含：
    14.1.1 文件的作用
    14.1.2 文件路径基础
    14.1.3 文本文件与二进制文件初识

语法边界说明：
    异常处理（try/except）在第 15 章才讲，所以本节所有「文件可能不存在 / 读不出来」
    的情况都用 os.path.exists() 先判断，不用 try 包起来。
    需要演示异常（如 FileNotFoundError、UnicodeDecodeError）的语句一律注释掉，
    并在注释里写明异常类型——想亲眼看到就临时取消注释再运行。
    本章所有真正读写的文件都放在临时目录（tempfile.gettempdir()），
    用完立即 os.remove，绝不在工程目录里留下 .txt / .log / .csv。
================================================================================
"""

import os
import tempfile

# 本章所有演示文件统一放在这里，文件名都以 py_study_demo_ 开头，方便识别与清理
base = tempfile.gettempdir()

print("=" * 72)
print("14.1.1 文件的作用")
print("=" * 72)

# ------------------------------------------------------------------------------
# 【知识点 1】变量活在内存里，进程结束就没了
# ------------------------------------------------------------------------------
# 到目前为止我们写的所有程序，数据都只存在于「内存」中：
#     变量名 -> 内存中的一块区域 -> 程序退出时被操作系统整体回收。
score = 95
name = "张三"
records = ["第一条备忘", "第二条备忘"]
print("内存中的变量：", score, name, records)
print("程序结束时这些数据会随进程一起消失，下次运行要从头再来")

# 这就是「内存」与「磁盘」的根本区别：
#     内存：快、断电即失、容量小；磁盘：慢、断电仍在、容量大。
# 「持久化（persistence）」= 把内存里的数据搬到磁盘上存下来。

# C++ 对比：
#     int score = 95;
#     std::string name = "张三";
#     std::vector<std::string> records = {"第一条备忘", "第二条备忘"};
#     // 一模一样：局部变量在栈上（或堆上），main 返回后由栈帧销毁 / OS 回收。
#     // C++ 里想让数据活过进程，同样要写文件（ofstream）或写数据库，
#     // 语言层面并没有「自动持久化」这种东西。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 2】持久化的最小闭环：写出去 -> 关掉 -> 再读回来
# ------------------------------------------------------------------------------
# 一次完整的持久化只需要三步：
#     1) 打开文件（open），拿到「文件对象」；
#     2) 写入数据（write）；
#     3) 关闭文件（close），确保数据真正落盘。
# 之后重新打开、读取，就能拿回刚才写的内容。
path_persist = os.path.join(base, "py_study_demo_14_1_persist.txt")

f = open(path_persist, "w", encoding="utf-8")   # "w" = 写模式（14.3 节详讲）
f.write("score=95\n")                           # write 不自动加换行，\n 要自己写
f.close()                                       # 必须关，让缓冲区刷到磁盘

print("文件写到：", path_persist)
print("文件存在吗：", os.path.exists(path_persist))        # True

f = open(path_persist, "r", encoding="utf-8")   # "r" = 读模式（默认就是它）
content = f.read()                              # read() 一次性读全部内容
f.close()
print("从磁盘读回：", repr(content))               # 'score=95\n'
print("长度：", len(content), "（含 1 个换行符）")   # 9：'score=95' 8 个字符 + '\n'

os.remove(path_persist)                         # 演示完立刻删掉，不留垃圾
print("删除后还存在吗：", os.path.exists(path_persist))    # False

# C++ 对比：
#     std::ofstream out(path);        // 默认就是「写 + 截断」，相当于 "w"
#     out << "score=95\n";            // operator<< 也不自动加换行，要自己写 "\n"
#     out.close();                    // 不 close 也行：析构函数会关（RAII）
#     std::ifstream in(path);
#     std::string line;
#     std::getline(in, line);         // 按行读
#     // 关键差异：C++ 的流对象出作用域自动关闭（析构函数），
#     // Python 的文件对象也能被 GC 关掉，但时机不确定，所以必须显式 close()。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 3】三类最常见的文件：配置、日志、数据
# ------------------------------------------------------------------------------
# 实际工程里，文件基本都落在这三类里，格式与写法习惯各不相同：
#
#   1) 配置文件：程序启动时读一次，量小，通常是 key=value、ini、json、yaml；
#   2) 日志文件：程序运行中不断「追加」，只增不改，用来事后排查；
#   3) 数据文件：csv / txt / json，成批读写，是程序的「数据库雏形」。
#
# 下面用最朴素的文本格式各写一遍，感受三者的区别。

path_conf = os.path.join(base, "py_study_demo_14_1_conf.txt")
path_log = os.path.join(base, "py_study_demo_14_1_log.txt")
path_data = os.path.join(base, "py_study_demo_14_1_data.csv")

# 配置文件：一次性盖写（"w"），内容固定不变
f = open(path_conf, "w", encoding="utf-8")
f.write("# 程序配置\n")
f.write("debug=false\n")
f.write("level=3\n")
f.close()
print("配置写好了：", os.path.basename(path_conf))

# 日志文件：用追加模式（"a"），一行一条，越写越长
f = open(path_log, "a", encoding="utf-8")
f.write("[INFO] 程序启动\n")
f.write("[INFO] 加载配置完成\n")
f.close()
f = open(path_log, "a", encoding="utf-8")       # 再追加一次，旧内容不会丢
f.write("[WARNING] 配置文件缺少 timeout 项，使用默认值\n")
f.close()
print("日志写好了：", os.path.basename(path_log))

# 数据文件：多行结构化文本，一行一条记录
f = open(path_data, "w", encoding="utf-8")
f.write("张三,88\n")
f.write("李四,92\n")
f.write("王五,79\n")
f.close()
print("数据写好了：", os.path.basename(path_data))

# 逐个读回来验证
for p in (path_conf, path_log, path_data):
    f = open(p, "r", encoding="utf-8")
    text = f.read()
    f.close()
    print("  ", os.path.basename(p), "->", len(text), "个字符")

# 清理
os.remove(path_conf)
os.remove(path_log)
os.remove(path_data)
print("三个演示文件已全部删除")

# C++ 对比：
#     // 配置文件：std::ifstream + 逐行 getline + 自己 split("=")
#     // 日志文件：std::ofstream out(path, std::ios::app);   // app = 追加，不清空
#     // 数据文件：std::ofstream + std::to_string + "," 手工拼
#     // 三者在 C++ 里也是「同一个 ofstream，换 ios 标志」，与 Python 换模式字符同理。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 4】持久化的边界：文件不是数据库
# ------------------------------------------------------------------------------
# 文件适合：数据量不大、读写不频繁、需要人肉打开看（配置、日志、导出报表）。
# 文件不适合：多人并发写、需要按条件查询、数据量大到装不进内存。
# 那类需求要换数据库（第 18 章之后才涉及），本节只建立「文件够用就用文件」的判断力。
print("选择依据：数据量小、单进程访问、人能看懂 -> 用文本文件就够了")

# C++ 对比：
#     // C++ 也是同样取舍：小数据用 fstream 拼文本；大数据量用 sqlite3 / 各种 DB 库。
#     // 语言不决定这件事，是「数据规模 + 并发 + 查询需求」决定。

print("=" * 72)
print("14.1.2 文件路径基础")
print("=" * 72)

# ------------------------------------------------------------------------------
# 【知识点 5】绝对路径 vs 相对路径
# ------------------------------------------------------------------------------
# 绝对路径：从根目录写起，任何工作目录下都能定位同一个文件。
#     macOS / Linux：/Users/wzx/data/a.txt
#     Windows：      C:\Users\wzx\data\a.txt
# 相对路径：从「当前工作目录（cwd）」写起，会随启动位置变化。
#     a.txt、data/a.txt、../a.txt
#
# 关键：相对路径依赖 os.getcwd()。同一个 "a.txt"，
#       在不同目录下启动程序，指向的可能是完全不同的文件。
print("当前工作目录 cwd：", os.getcwd())
print("cwd 是绝对路径吗：", os.path.isabs(os.getcwd()))     # True

rel = "data.txt"
print("相对路径 -> 绝对路径：", os.path.abspath(rel).endswith("data.txt"))   # True
print("isabs('data.txt')：", os.path.isabs(rel))          # False
print("isabs('/tmp')：", os.path.isabs("/tmp"))           # True

# 注意：上面没有把 abspath 的完整结果打印成「期望输出」写进注释，
# 因为它随运行目录变化，写死会误导人。

# C++ 对比：
#     std::filesystem::current_path();             // 取 cwd
#     std::filesystem::absolute("data.txt");       // 相对转绝对
#     std::filesystem::path("data.txt").is_absolute();
#     // 语义与 os.getcwd / os.path.abspath / os.path.isabs 一一对应。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 6】用 os.path.join 拼路径，不要手写 "/" 或 "\\"
# ------------------------------------------------------------------------------
# 拼路径最容易踩的坑是分隔符：Windows 用 \，macOS/Linux 用 /。
# os.path.join(a, b) 会按当前平台自动选分隔符，还会吃掉多余的斜杠。
print("本平台分隔符 os.sep：", repr(os.sep))          # '/'
print('join("data", "a.txt")     ->', os.path.join("data", "a.txt"))      # data/a.txt
print('join("data/", "a.txt")    ->', os.path.join("data/", "a.txt"))     # data/a.txt
print('join("/tmp", "a.txt")     ->', os.path.join("/tmp", "a.txt"))      # /tmp/a.txt
print('join("a", "b", "c.txt")   ->', os.path.join("a", "b", "c.txt"))    # a/b/c.txt

# 坑：join 遇到「绝对路径」参数会把它前面的全部丢掉（这是规定行为，不是 bug）
print('join("/tmp", "/etc", "a") ->', os.path.join("/tmp", "/etc", "a"))  # /etc/a

# C++ 对比：
#     std::filesystem::path p = std::filesystem::path("data") / "a.txt";
#     // 用 operator/ 拼，同样会自动处理分隔符，而且遇到绝对路径也会「重置」。
#     // C++17 之前只能手工拼 std::string，最经典的 bug 就是漏写分隔符。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 7】__file__：拿到「本脚本自己」的路径
# ------------------------------------------------------------------------------
# __file__ 是 Python 自动提供的内置变量，值是当前脚本的路径。
# 它可能是相对路径（比如用 python3 xxx.py 在当前目录启动时），
# 所以标准做法是：先 abspath，再 dirname，就得到「脚本所在目录」。
print("__file__ 的 basename：", os.path.basename(__file__))
# 14.1_文件与数据持久化.py

script_dir = os.path.dirname(os.path.abspath(__file__))
print("脚本所在目录名：", os.path.basename(script_dir))
# 第14章_文件操作

# 有了脚本目录，就能写出「跟着脚本走」的路径，不受启动位置影响：
#     data_path = os.path.join(script_dir, "data", "a.txt")
# 注意本节不真的往脚本目录写文件（会污染工程目录），只是演示路径怎么算。
print("（示例）脚本同级的 data 目录：",
      os.path.join(script_dir, "data").endswith(os.path.join("第14章_文件操作", "data")))  # True

# C++ 对比：
#     // C++ 没有 __file__ 这种东西。
#     // __FILE__ 宏是「编译期」的源码路径，可能是相对路径，也可能被编译器裁剪。
#     // 想在 C++ 里拿可执行文件所在目录，要走 main 的 argv[0] 或者平台 API
#     // （Linux: /proc/self/exe，Windows: GetModuleFileName），比 Python 麻烦得多。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 8】路径的三个常用拆分：目录 / 文件名 / 扩展名
# ------------------------------------------------------------------------------
# 处理文件时经常需要「只看文件名」「只看后缀」，用现成函数比字符串切片安全。
sample = os.path.join("some", "dir", "report.final.csv")
print("完整路径：", sample)                       # some/dir/report.final.csv
print("dirname  ：", os.path.dirname(sample))     # some/dir
print("basename ：", os.path.basename(sample))    # report.final.csv
print("split    ：", os.path.split(sample))
# ('some/dir', 'report.final.csv')
print("splitext ：", os.path.splitext(sample))
# ('some/dir/report.final', '.csv')  ← 只切最后一个点

# C++ 对比：
#     std::filesystem::path p = "some/dir/report.final.csv";
#     p.parent_path();      // some/dir
#     p.filename();         // report.final.csv
#     p.extension();        // .csv
#     p.stem();             // report.final
#     // 一一对应，只是 C++ 用成员函数，Python 用 os.path 模块函数。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 9】临时目录：tempfile.gettempdir()
# ------------------------------------------------------------------------------
# 学文件操作时最该养成的习惯：练习用的文件别丢在工程目录里。
# tempfile.gettempdir() 返回本平台的临时目录（macOS: /var/folders/.../T），
# 系统会定期清理，也不会污染代码仓库——本节的演示文件就全放在这里。
print("临时目录：", base)
print("是目录吗：", os.path.isdir(base))          # True
print("是绝对路径吗：", os.path.isabs(base))      # True

# 用 join 拼出「这次演示专用的文件」，命名带前缀便于识别：
demo_path = os.path.join(base, "py_study_demo_14_1_path.txt")
print("演示文件全名：", os.path.basename(demo_path))
# py_study_demo_14_1_path.txt

f = open(demo_path, "w", encoding="utf-8")
f.write("临时文件内容\n")
f.close()
print("写完后存在吗：", os.path.exists(demo_path))     # True
os.remove(demo_path)
print("删除后存在吗：", os.path.exists(demo_path))     # False

# C++ 对比：
#     // C++17 有 std::filesystem::temp_directory_path()，语义与 gettempdir() 相同。
#     // C 风格的 tmpnam()/tmpfile() 现在已不推荐（有安全问题）。

print("=" * 72)
print("14.1.3 文本文件与二进制文件初识")
print("=" * 72)

# ------------------------------------------------------------------------------
# 【知识点 10】文本模式：写入时按编码「编码」，读取时按编码「解码」
# ------------------------------------------------------------------------------
# 文件在磁盘上永远只是「一堆字节」，没有字符这个概念。
#   文本模式（默认）：Python 帮你做转换
#       写：str --encode(encoding)--> bytes --> 磁盘
#       读：磁盘 bytes --decode(encoding)--> str
#   二进制模式（"b"）：原样进出，不做任何转换，拿到的是 bytes。
#
# 一句话：文本模式处理 str，二进制模式处理 bytes。encoding 参数只在文本模式下有意义。
path_txt = os.path.join(base, "py_study_demo_14_1_text.txt")

f = open(path_txt, "w", encoding="utf-8")
f.write("中文")                                # 2 个字符
f.close()

f = open(path_txt, "rb")                      # 二进制读，看到真实字节
raw = f.read()
f.close()
print("磁盘上真实字节：", raw)                  # b'\xe4\xb8\xad\xe6\x96\x87'
print("字节数：", len(raw))                     # 6（UTF-8 下一个汉字 3 字节）
print("用 utf-8 解码回来：", raw.decode("utf-8"))    # 中文
os.remove(path_txt)                            # 演示完立刻删，不留垃圾

# C++ 对比：
#     // C++ 的 ofstream 默认不做编码转换：std::string 里是什么字节就写什么字节。
#     // 所以 C++ 写中文是否正常，完全取决于源文件/字面量的编码，
#     // 读回来还要自己判断编码、自己转码（或交给 iconv / ICU）。
#     // Python 的 encoding="utf-8" 是在「编码不匹配」问题上主动做了一次约定。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 11】二进制模式：读写都是 bytes，一个字节都不改
# ------------------------------------------------------------------------------
# 二进制模式打开时用 "rb" / "wb" / "ab"，此时：
#     1) 不得传 encoding（传了会 ValueError：binary mode doesn't take an encoding）
#     2) read() 返回 bytes，write() 只接受 bytes
#     3) 不会做换行符转换，也不会报解码错误
path_bin = os.path.join(base, "py_study_demo_14_1_bin.bin")

# 手工造一个「很像图片」的二进制文件：PNG 文件的头 8 个字节是固定签名
png_sign = b"\x89PNG\r\n\x1a\n"
f = open(path_bin, "wb")                      # wb = 二进制写
f.write(png_sign)
f.write(b"\x00\x00\x00\x0d")                  # 后面随便跟几个字节模拟数据
f.close()

f = open(path_bin, "rb")
data = f.read()
f.close()
print("二进制读到的类型：", type(data).__name__)        # bytes
print("前 8 字节（PNG 签名）：", data[:8])             # b'\x89PNG\r\n\x1a\n'
print("总字节数：", len(data))                        # 12
print("是不是 PNG 签名：", data.startswith(png_sign))  # True
os.remove(path_bin)
print("演示文件已删除")

# C++ 对比：
#     std::ofstream out(path, std::ios::binary);   // binary 标志，杜绝换行转换
#     out.write(reinterpret_cast<const char*>(buf), n);
#     std::ifstream in(path, std::ios::binary);
#     in.read(buf, n);
#     // C++ 的 ifstream 本来就不做编码转换，binary 主要是关掉 Windows 的 \n -> \r\n。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 12】图片、音频、压缩包都是二进制文件
# ------------------------------------------------------------------------------
# 判断标准很简单：能不能用文本编辑器「正常」看？
#     .txt / .csv / .py / .json / .html  -> 文本文件，可以用文本模式
#     .png / .jpg / .mp3 / .zip / .exe / .pdf -> 二进制文件，必须用二进制模式
# 强行用文本模式打开图片，几乎必然 UnicodeDecodeError（因为字节序列不合法）。
#
# 下面这行会抛异常，因此注释掉：
# open(os.path.join(base, "some.png"), "r", encoding="utf-8").read()
#     -> UnicodeDecodeError: 'utf-8' codec can't decode byte 0x89 in position 0
print("图片/音频/压缩包 -> 用 'rb'；想要文件大小就用 len(读出的 bytes)")

# C++ 对比：
#     // C++ 里文本/二进制只是 ios::binary 标志的区别，读到的都是 char 序列，
#     // 没有「自动解码成 Unicode 字符」这层，所以「打开图片报解码错误」这种事
#     // 在 C++ 里不存在——代价是所有编码问题都得自己扛。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 13】encoding="utf-8" 为什么必须显式写
# ------------------------------------------------------------------------------
# 不写 encoding 时，Python 用「平台默认编码」：
#     macOS / Linux：多数是 UTF-8
#     Windows：      多数是 GBK（cp936）
# 也就是说，同一份代码在同事的 Windows 上读同一个文件，可能直接崩掉。
# 所以规范是：**文本模式打开文件，永远显式写 encoding="utf-8"**。
path_gbk = os.path.join(base, "py_study_demo_14_1_gbk.txt")

f = open(path_gbk, "w", encoding="gbk")       # 故意用 GBK 写
f.write("中文")
f.close()
f = open(path_gbk, "rb")
raw_gbk = f.read()
f.close()
print("GBK 写 2 个汉字占字节：", len(raw_gbk))       # 4（GBK 一个汉字 2 字节）
print("UTF-8 写 2 个汉字占字节：", 6, "（一个汉字 3 字节）")

# 用错误的编码去解码，就会失败（编码与解码必须配对）：
# raw_gbk.decode("utf-8")
#     -> UnicodeDecodeError: 'utf-8' codec can't decode byte 0xd6 in position 0
print("同一个字节串，换编码解释就不一样：", raw_gbk.decode("gbk"))    # 中文

os.remove(path_gbk)
print("演示文件已删除")

# C++ 对比：
#     // C++ 的编码问题比 Python 更麻烦：
#     //   - std::string 只存字节，编码是「约定」而不是类型；
#     //   - 想按 UTF-8 解析得自己写，或用 C++20 的 std::u8string；
#     //   - 控制台输出中文在 Windows 上还要 SetConsoleOutputCP(65001)。
#     // Python 把「编码」变成 open 的一个参数，是明显的进步。

print("=" * 72)
print("本节小结")
print("=" * 72)
print("1. 变量在内存中，进程结束即消失；要跨次运行保留数据，就必须持久化到磁盘文件；")
print("2. 持久化的最小闭环是 open -> write -> close，再 open -> read 就能读回；")
print("3. 三类常见文件：配置（读一次）、日志（不断追加）、数据（成批读写）；")
print("4. 绝对路径不随启动位置变化，相对路径依赖 os.getcwd()，容易出「找不到文件」的怪事；")
print("5. 拼路径用 os.path.join，它按平台自动选分隔符；遇到绝对路径参数会把前面的部分丢掉；")
print("6. __file__ + abspath + dirname 可以得到脚本所在目录，写出「跟着脚本走」的路径；")
print("7. 文本模式处理 str（按 encoding 编解码），二进制模式处理 bytes（原样进出）；")
print("8. 文本模式打开文件必须显式写 encoding='utf-8'，否则行为随平台变化，换台机器就可能报错。")
