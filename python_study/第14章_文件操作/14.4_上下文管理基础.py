# -*- coding: utf-8 -*-
"""
================================================================================
第 14 章 文件操作
14.4 上下文管理基础
================================================================================
本节包含：
    14.4.1 with 语句
    14.4.2 自动释放资源
    14.4.3 文件处理规范

语法边界说明：
    本节的主角是 with。with 背后是「上下文管理器协议」（__enter__ / __exit__），
    自己写上下文管理器需要 class（第 16 章），所以本节只「使用」不「实现」，
    只通过 hasattr 观察这两个方法存在。
    「with 中途出错也会关闭」无法用 try/except 现场验证（异常会终止程序，
    而 try/except 是第 15 章内容），所以用注释说明 + 用 return 提前退出的方式
    间接验证「非正常出口也会关闭」。
    所有演示文件都在 tempfile.gettempdir() 下，用完删除。
================================================================================
"""

import os
import tempfile

base = tempfile.gettempdir()

print("=" * 72)
print("14.4.1 with 语句")
print("=" * 72)

# ------------------------------------------------------------------------------
# 【知识点 1】with 的基本语法：open 写在 with 后面，as 后面接变量名
# ------------------------------------------------------------------------------
# 语法结构：
#     with open(路径, 模式, encoding="utf-8") as f:
#         语句块（用 f 读写）
#     # 离开缩进块的那一刻，f 自动关闭
#
# 心智模型：with 块 = 「借用资源的范围」。进块时拿到资源，出块时自动归还。
path_1 = os.path.join(base, "py_study_demo_14_4_with.txt")

with open(path_1, "w", encoding="utf-8") as f:
    print("块内，文件是开着的吗：", not f.closed)      # True
    f.write("第一行\n")
    f.write("第二行\n")

print("块外，文件是开着的吗：", not f.closed)          # False
print("f 变量还在，但已关闭，f.closed =", f.closed)     # True

# 关闭后再写会抛 ValueError（注释掉）：
# f.write("再写一行\n")     # ValueError: I/O operation on closed file

# 读的一侧同理：
with open(path_1, "r", encoding="utf-8") as f:
    content = f.read()
print("读到的内容：", repr(content))     # '第一行\n第二行\n'

# 注意：content 是在块内赋值的，块外依然能用（Python 没有块级作用域），
# 但 f 已经关闭，所以「把数据拿出来、文件留在块里」是正确的用法。

# C++ 对比：
#     {
#         std::ofstream f(path);
#         f << "第一行\n" << "第二行\n";
#     }   // 右花括号：f 析构 -> 自动 close。这就是 C++ 的 RAII
#     // Python 的 with 就是「显式的 RAII 语法」：
#     //   C++ 靠「对象生命周期 + 析构函数」，Python 靠「with 协议 + __exit__」。
#     // 区别在于 C++ 是隐式的（只要是个对象就自动析构），
#     // Python 是显式的（必须写 with，否则不保证关闭）。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 2】一个 with 里同时管理多个文件（逗号分隔）
# ------------------------------------------------------------------------------
# 复制文件的经典写法：源文件读、目标文件写，两个都放在一个 with 里。
path_2 = os.path.join(base, "py_study_demo_14_4_copy.txt")

with open(path_1, "r", encoding="utf-8") as src, open(path_2, "w", encoding="utf-8") as dst:
    for line in src:
        dst.write(line)

with open(path_2, "r", encoding="utf-8") as f:
    print("复制结果：", repr(f.read()))       # '第一行\n第二行\n'

# 上面等价于两层嵌套 with（缩进更深，但语义完全相同）：
with open(path_1, "r", encoding="utf-8") as src:
    with open(path_2, "w", encoding="utf-8") as dst2:
        dst2.write(src.read())

# 退出顺序是「后进先出」：先关 dst，再关 src。

# C++ 对比：
#     std::ifstream src(path1);
#     std::ofstream dst(path2);
#     std::string line;
#     while (std::getline(src, line)) dst << line << "\n";
#     // C++ 里两个流都是「定义即打开、出作用域即关」，不需要额外的块语法。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 3】「中途出错也会关闭」：with 最重要的价值
# ------------------------------------------------------------------------------
# 如果不用 with，而是手动 open / close：
#     f = open(path, "w")
#     f.write(可能出错的操作)      # 这里一旦抛异常
#     f.close()                    # 这一行就永远执行不到 -> 文件泄漏
# 用了 with：
#     with open(path, "w") as f:
#         f.write(可能出错的操作)  # 抛异常时，with 保证 __exit__ 仍被调用 -> 自动关闭
#
# 现场无法演示（异常会直接终止程序，捕获要等第 15 章的 try/except），
# 所以下面这段只是示意，注释掉：
#     with open(path_1, "w", encoding="utf-8") as f:
#         1 / 0                      # ZeroDivisionError
#     # 走到这里程序已经崩了，但 f 已经被关闭（可以在调试器里验证 f.closed）
print("原理：离开 with 块时（正常结束、return、break、raise 都算），一定会调用 __exit__")

# C++ 对比：
#     // C++ 里同一个场景：
#     std::ofstream f(path);
#     f << x;                // 抛异常（如果开了 exceptions）
#     // 栈展开时 f 的析构函数被调用 -> 自动 close。
#     // C++ 的保证来自「栈展开 + 析构」，Python 的保证来自「__exit__ 一定被调用」。
#     // 这是两种语言「异常安全」的共同答案。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 4】非正常出口也会关闭：用 return 验证
# ------------------------------------------------------------------------------
# 函数中途 return、循环里 break，都会「提前离开 with 块」，文件同样会被关闭。
# 这里用 break 和 return 两种出口各验证一次。
def count_lines(path):
    """统计行数：在 with 块里 return，文件依然会被关闭。"""
    with open(path, "r", encoding="utf-8") as f:
        lines = f.readlines()
        return len(lines)          # 提前 return，f 照样被关


n = count_lines(path_1)
print("count_lines 结果：", n)      # 2

with open(path_1, "r", encoding="utf-8") as f:
    for line in f:
        if line.startswith("第二"):
            break                  # break 跳出 for，也跳出 with -> 自动关闭
print("break 之后 f.closed =", f.closed)     # True

# C++ 对比：
#     int count_lines(const std::string& path) {
#         std::ifstream f(path);
#         std::string line; int n = 0;
#         while (std::getline(f, line)) ++n;
#         return n;                  // 提前 return，f 析构 -> 关闭
#     }
#     // 同样的保证，机制不同：C++ 靠析构，Python 靠 with 的 __exit__。

print("=" * 72)
print("14.4.2 自动释放资源")
print("=" * 72)

# ------------------------------------------------------------------------------
# 【知识点 5】为什么「靠 GC 自动关闭」不可靠
# ------------------------------------------------------------------------------
# 新手常听到一种说法：「不 close 也没事，Python 会自动回收」。
# 这句话只对了一半：
#     1) CPython 用「引用计数」，最后一个引用消失时会立刻回收对象并关闭文件；
#     2) 但这是 CPython 的实现细节，PyPy / Jython 用「分代 GC」，回收时机不确定；
#     3) 即使 CPython，循环引用、全局变量、异常栈里残留的引用都会推迟回收。
# 所以「依赖 GC 关闭文件」在工程上是不可接受的。
path_gc = os.path.join(base, "py_study_demo_14_4_gc.txt")

f = open(path_gc, "w", encoding="utf-8")
f.write("引用计数演示\n")
f_ref = f                      # 再存一个引用
del f                          # 只删掉一个引用，对象还活着 -> 没有关闭
print("del f 之后，另一个引用还能用吗：", not f_ref.closed)      # True
f_ref.close()                  # 只能手动关
print("手动 close 后：", f_ref.closed)                          # True

# 反过来说：只要还有引用，文件就一直开着，描述符就一直被占用。
# 在循环里 open 一万次而不关，就会撞上 OSError: Too many open files。

# C++ 对比：
#     // C++ 里没有「GC 帮你关文件」这回事，全靠析构函数（确定性的、作用域一结束就执行）。
#     // Java / C# 的 GC 才和 Python 的 PyPy 情况类似：finalizer 时机不确定，
#     // 所以它们也有 try-with-resources / using 语句——与 Python 的 with 是同一个思路。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 6】with 的本质：上下文管理器协议
# ------------------------------------------------------------------------------
# 能被 with 管理的对象叫「上下文管理器（context manager）」，必须实现两个方法：
#     __enter__(self)  -> 进入 with 块时调用，返回值给 as 后面的变量
#     __exit__(self, exc_type, exc_value, traceback) -> 离开 with 块时调用
#                        返回 True 表示「异常已被处理」，返回 False/None 表示继续抛出。
#
# 文件对象 open() 的返回值恰好实现了这两个方法，所以能直接 with。
with open(path_gc, "r", encoding="utf-8") as f:
    print("有 __enter__ 吗：", hasattr(f, "__enter__"))     # True
    print("有 __exit__ 吗：", hasattr(f, "__exit__"))       # True
    print("对象类型：", type(f).__name__)                   # TextIOWrapper

# 执行顺序（可以用「两个特殊方法」理解）：
#     with open(...) as f:          # 1) 调用 open() 得到对象
#         ...                       # 2) 调用对象的 __enter__()，结果赋给 f
#     ...                           # 3) 离开块时调用 __exit__()，里面执行 f.close()

# 自己写一个上下文管理器需要 class（第 16 章），本节只需记住：
#     「支持 with 的对象 = 有 __enter__ / __exit__ 的对象」，
#     打开任何需要「用完必须收尾」的东西，先看它能不能 with。

# C++ 对比：
#     // C++ 对应的是「析构函数」这个语言机制，不需要注册到某个协议里：
#     // 只要对象离开作用域，析构就自动执行。
#     // Python 的 with 是「显式声明作用域」，好处是「关闭时机」在代码里一眼可见；
#     // 坏处是忘记写 with 就退化为「靠 GC」。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 7】哪些资源必须 with：所有「有限 + 需要归还」的东西
# ------------------------------------------------------------------------------
# 共同特征：数量有限、用完必须归还，否则会「泄漏」直到进程崩溃。
#     文件句柄：操作系统每进程有上限（ulimit -n）
#     网络连接 / 数据库连接：服务端有连接数上限
#     线程 / 进程 / 锁：不释放会死锁
#     临时目录：不删会堆垃圾
# 判断口诀：**创建它的时候，你是否需要「配对」一个收尾动作？** 需要就用 with。
print("必须配对收尾的资源：文件、网络连接、数据库连接、锁、临时文件 -> 一律用 with")
print("反例（都是真实事故）：")
print("   - 循环里 open 不关 -> OSError: Too many open files")
print("   - 拿到锁不释放 -> 整个程序卡死")
print("   - 数据库连接不归还 -> 连接池耗尽，服务 503")

# C++ 对比：
#     // 同一条原则，C++ 的说法是「RAII：资源获取即初始化」。
#     // std::lock_guard / std::unique_ptr / std::ofstream 都是这个思想的产物。
#     // Python 的 with 就是「手写版的 RAII」。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 8】with 也不能替你做的事
# ------------------------------------------------------------------------------
# with 只管「关闭」，不管「内容对不对」。三件事它管不了：
#     1) 编码写错（传了 gbk 却按 utf-8 读）—— with 不会帮你猜编码；
#     2) 模式选错（想追加却用了 'w'）—— 文件照样被清空；
#     3) 数据没 flush 就断电 —— with 只在退出时 flush。
print("记住：with 解决的是「一定关闭」，不解决「用对模式 / 用对编码」")

# C++ 对比：
#     // 一样：RAII 只保证析构被调用，不保证你写进去的字节是对的。

print("=" * 72)
print("14.4.3 文件处理规范")
print("=" * 72)

# ------------------------------------------------------------------------------
# 【知识点 9】规范 1：文本模式永远显式写 encoding="utf-8"
# ------------------------------------------------------------------------------
# 理由（14.1.3 讲过）：不写就用平台默认编码，Windows 上是 GBK，
# 代码换台机器就炸。写全了，行为在所有平台上一致。
path_enc = os.path.join(base, "py_study_demo_14_4_enc.txt")

with open(path_enc, "w", encoding="utf-8") as f:     # 好：显式指定
    f.write("中文内容\n")

with open(path_enc, "r", encoding="utf-8") as f:     # 好：读写两边一致
    print("读回：", repr(f.read()))                    # '中文内容\n'

# 反例（能跑，但换平台就出事）：open(path_enc, "w") 不写 encoding
print("反例：open(path, 'w') 不写 encoding -> 用平台默认编码，跨平台不一致")

# C++ 对比：
#     // C++ 没有「默认编码」概念，字节就是字节；
#     // 想保证 UTF-8 只能靠「源文件存成 UTF-8 + 不经过 locale 转换」。
#     // Python 的 encoding 参数是把这件事显式化、可检查化。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 10】规范 2：一律用 with，不手写 close
# ------------------------------------------------------------------------------
# 手写 open/close 的三种翻车方式：
#     1) 忘了 close；
#     2) 中间 return / raise 跳过了 close；
#     3) 多个文件时，漏关其中一个。
# 用 with 一次解决全部。前面 14.2 / 14.3 用 close 是为了讲清机制，
# 从本节起，正式代码一律 with。
with open(path_enc, "a", encoding="utf-8") as f:
    f.write("追加一行\n")
print("with + 'a' 追加完成，文件自动关闭")

# C++ 对比：
#     // 对应 C++ 的「不要 new/delete 手写，用 RAII 包装」这条经验。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 11】规范 3：路径一律用 os.path.join 拼
# ------------------------------------------------------------------------------
# 手写 "dir/" + name 在 macOS 上没问题，到 Windows 上就是 "dir/name"，
# 虽然 Python 通常能容忍，但混用分隔符会出现在日志、报错里，很难看也难排查。
data_dir = os.path.join(base, "py_study_demo_14_4_dir")
data_path = os.path.join(data_dir, "note.txt")
print("拼出来的路径以 note.txt 结尾：", data_path.endswith("note.txt"))     # True

# C++ 对比：
#     auto p = std::filesystem::path(base) / "py_study_demo_14_4_dir" / "note.txt";
#     // operator/ 与 os.path.join 职责相同。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 12】规范 4：写入前先确认目录存在
# ------------------------------------------------------------------------------
# open(..., "w") 会创建「文件」，但不会创建「目录」。
# 所以写之前检查目录，目录不存在就先建：
print("目录存在吗（写之前）：", os.path.isdir(data_dir))       # False
if not os.path.isdir(data_dir):
    os.makedirs(data_dir, exist_ok=True)      # exist_ok=True：已存在也不报错
print("目录存在吗（makedirs 之后）：", os.path.isdir(data_dir))  # True

with open(data_path, "w", encoding="utf-8") as f:
    f.write("目录先建好，再写文件\n")
with open(data_path, "r", encoding="utf-8") as f:
    print("读回：", repr(f.read()))            # '目录先建好，再写文件\n'

# 为什么加 exist_ok=True：不加的话，目录已存在会抛 FileExistsError。
# 有了它，「检查 + 创建」两步可以合并，也不必担心并发。

# C++ 对比：
#     std::filesystem::create_directories(dir);   // 已存在不报错，语义就等于 exist_ok=True
#     // 注意 C++ 的 create_directory（单数）已存在会返回 false，不再抛异常。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 13】规范 5：不要用裸 except 吞掉错误
# ------------------------------------------------------------------------------
# 反面教材（第 15 章才学 try/except，这里只讲为什么它是坏习惯）：
#     try:
#         读取文件
#     except:                 # 裸 except，捕获一切
#         pass                # 什么都不做
# 后果：文件不存在、权限不足、编码错误、磁盘满……全部被静默忽略，
#       程序带着「空数据」继续跑，最后在一个完全无关的地方报错，极难排查。
#
# 正确姿势（第 15 章会写）：
#     except FileNotFoundError: ...      # 只捕获预期的异常
#     except UnicodeDecodeError: ...     # 每种错误都单独处理
# 本节可用的替代写法：先 os.path.exists / os.path.isdir 判断，把「预期内的缺失」挡在外面。
if os.path.exists(data_path):
    with open(data_path, "r", encoding="utf-8") as f:
        print("存在才读，安全：", f.readline().rstrip("\n"))    # 目录先建好，再写文件
else:
    print("文件不存在，走默认流程")

# C++ 对比：
#     try { ... } catch (...) { }        // 同样是最糟的写法
#     // C++ 的 catch (...) 和 Python 的裸 except 是同一个反模式：
#     // 把「能诊断的错误」变成「沉默的错误」。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 14】把五条规范合成一个函数：一份「标准写法」模板
# ------------------------------------------------------------------------------
# 以后写文件操作，照着这个结构抄就不会有大错：
#     1) 用 join 拼路径；2) 检查/创建目录；3) with 打开并显式 encoding；
#     4) 成对读写；5) 需要判断存在性时用 os.path.exists。
def save_lines(path, lines):
    """把一组字符串各写一行到文件，返回写入的行数。"""
    folder = os.path.dirname(path)
    if folder and not os.path.isdir(folder):
        os.makedirs(folder, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.writelines(line + "\n" for line in lines)
    return len(lines)


def load_lines(path):
    """读回所有行（已去掉行尾换行），文件不存在就返回空列表。"""
    if not os.path.exists(path):
        return []
    with open(path, "r", encoding="utf-8") as f:
        return [line.rstrip("\n") for line in f]


written = save_lines(data_path, ["苹果", "香蕉", "橘子"])
print("写入行数：", written)                    # 3
print("读回内容：", load_lines(data_path))     # ['苹果', '香蕉', '橘子']
print("读不存在的文件：", load_lines(os.path.join(base, "py_study_demo_14_4_none.txt")))   # []

# C++ 对比：
#     int save_lines(const fs::path& p, const std::vector<std::string>& lines) {
#         fs::create_directories(p.parent_path());
#         std::ofstream out(p);                    // 析构自动关闭
#         for (auto& s : lines) out << s << "\n";
#         return (int)lines.size();
#     }
#     // 结构与 Python 版几乎一比一对应，只是 C++ 不用写 with / close。

# 清理本节所有演示文件与目录
os.remove(path_1)
os.remove(path_2)
os.remove(path_enc)
os.remove(data_path)
os.rmdir(data_dir)
os.remove(path_gc)
print("本节演示文件与目录已全部删除")

print("=" * 72)
print("本节小结")
print("=" * 72)
print("1. with open(...) as f: 的语义是「进入块拿到资源，离开块自动归还」，块外 f 已关闭；")
print("2. 一个 with 可以用逗号管理多个文件，等价于嵌套 with，退出顺序是后进先出；")
print("3. with 的最大价值是异常安全：正常结束、return、break、raise 都会调用 __exit__ 关闭文件；")
print("4. 靠 GC 关闭不可靠：CPython 的引用计数是实现细节，只要还有引用文件就一直开着；")
print("5. with 的本质是上下文管理器协议（__enter__ / __exit__），文件对象正好实现了它；")
print("6. 一切「有限且需要归还」的资源（文件/连接/锁）都该 with，与 C++ 的 RAII 是同一思想；")
print("7. 五条规范：显式 encoding='utf-8'、一律 with、路径用 os.path.join、写前建目录、不写裸 except；")
print("8. with 只保证「一定会关闭」，不保证「模式对、编码对」，这两件事仍要自己把关。")
