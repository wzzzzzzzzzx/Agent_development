# -*- coding: utf-8 -*-
"""
================================================================================
第 15 章 异常处理与基础调试
15.3 异常处理机制
================================================================================
本节包含：
    15.3.1 try-except
    15.3.2 else 与 finally
    15.3.3 捕获多个异常

语法边界说明：
    本节正式讲 try / except / else / finally 四个关键字。
    自定义异常类与异常继承需要 class（第 16 章），本节只用内置异常类型。
    「finally 里写 return 会吞掉异常」属于危险写法，只做注释说明（Python 3.14 会发 SyntaxWarning）。
    文件相关的清理演示都写在 tempfile.gettempdir() 下，用完立即删除。
================================================================================
"""

import os
import tempfile

print("=" * 72)
print("15.3.1 try-except")
print("=" * 72)

# ------------------------------------------------------------------------------
# 【知识点 1】基本结构：把「可能出错的代码」放进 try，把「出错后做什么」放进 except
# ------------------------------------------------------------------------------
# 语法：
#     try:
#         可能抛异常的语句
#     except 异常类型:
#         处理语句
#
# 执行流程：try 里的语句按顺序执行；
#           一旦某句抛异常，剩下的 try 语句全部跳过，跳到匹配的 except 里执行；
#           处理完继续执行 try-except 之后的代码（这就是「异常被捕获」）。
print("第一步：准备开始")
try:
    number = int("abc")            # 这里抛 ValueError
    print("这行不会执行")           # try 内剩余语句被跳过
except ValueError:
    print("第二步：捕获到 ValueError，程序没有崩")
print("第三步：try-except 之后的代码照常执行")

# 对比：如果不写 try，程序会在这里中断（注释掉，不要真的跑）
#     number = int("abc")
#     # ValueError: invalid literal for int() with base 10: 'abc'
#     # 之后的代码全部不会执行，终端会打印 traceback

# C++ 对比：
#     try {
#         int n = std::stoi("abc");
#     } catch (const std::invalid_argument& e) {
#         std::cout << "捕获到 invalid_argument" << std::endl;
#     }
#     std::cout << "继续执行" << std::endl;
#     // 结构几乎一比一对应：try / catch / 之后的代码继续跑。
#     // 差异：Python 的 except 写「类型名」，C++ 的 catch 写「类型名+变量声明」。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 2】只有「类型匹配」的 except 才会接住异常，否则继续向上传播
# ------------------------------------------------------------------------------
# except 后面写的是类型：异常类型必须匹配（或是它的子类）才捕获。
try:
    print("内层 try 开始")
    try:
        value = 1 / 0               # ZeroDivisionError
    except ValueError:              # 类型不匹配：接不住
        print("这一支不会执行")
    print("内层 try 剩余语句被跳过")
except ZeroDivisionError as e:
    print("外层接住了：", type(e).__name__, "->", e)     # ZeroDivisionError -> division by zero

# 结论：写错异常类型的 except 等于没写，异常会继续往外层冒泡（15.1.2 知识点 9）。
print("结论：except 写错类型 = 白写，异常继续向上传播")

# C++ 对比：
#     try { throw std::runtime_error("x"); }
#     catch (const std::out_of_range&) { }     // 不匹配，接不住，异常继续向外传播
#     // 一路没人接：C++ 调用 std::terminate（可被 set_terminate 换掉），
#     // Python 则打印 traceback 后退出。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 3】as e：把异常对象接出来看（信息、类型、参数）
# ------------------------------------------------------------------------------
try:
    data = {"a": 1}
    print(data["b"])
except KeyError as e:
    print("异常类型：", type(e).__name__)       # KeyError
    print("异常信息：", e)                      # 'b'
    print("异常参数：", e.args)                 # ('b',)
    err = e                                     # 想在块外继续用，先另存一份

# Python 特有的坑：as 后面的名字在 except 块结束时会被自动删除，
# 块外直接用 e 会 NameError: name 'e' is not defined（想让对象活久点，如上另存）
print("块外仍可用（另存过）：", repr(err))       # KeyError('b')

# 常见用法：把异常信息塞进自己的提示语里
try:
    n = int("12a")
except ValueError as e:
    print(f"输入不合法（{e}），请重新输入")

# C++ 对比：
#     catch (const std::exception& e) { std::cout << e.what(); }
#     // 相同点：都把异常对象接出来读信息。
#     // 差异：C++ 的 e 是引用，作用域只到 catch 块结束（与 Python 类似）；
#     //       C++ 只能读 what()，Python 还能读 e.args / type(e).__name__ / repr(e)，
#     //       因为 Python 的异常是完整的对象，携带的信息更多。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 4】try 的范围要「刚好包住会出错的语句」，不要包一大坨
# ------------------------------------------------------------------------------
# 反例：把整段逻辑都塞进 try，出了异常根本不知道是哪一步出的。
def parse_score_bad(text):
    try:
        score = int(text)           # 可能 ValueError
        average = score / 0         # 可能 ZeroDivisionError（这里故意写错）
        return average
    except Exception:
        return -1                    # 三种完全不同的错都被吞成一个 -1


print("反例结果：", parse_score_bad("90"))          # -1（真实原因被吞掉了）

# 正例：只保护真正会出错的转换步骤，其余逻辑放在 try 外面，异常类型也写具体。
def parse_score_good(text):
    try:
        score = int(text)
    except ValueError:
        print("  提示：", repr(text), "不是整数")
        return None
    if not 0 <= score <= 100:
        print("  提示：分数应在 0~100，收到", score)
        return None
    return score


print("正例结果：", parse_score_good("90"))         # 90
print("正例结果：", parse_score_good("abc"))        # 提示： 'abc' 不是整数 -> None

# 判断标准：try 里的语句越少，出错时你对「是谁出错」就越有把握。
print("原则：try 只包住可能出错的那一两句，except 写具体类型")

# C++ 对比：
#     try {
#         auto a = parse(text);      // 一大段
#         ...
#     } catch (...) { return -1; }   // 同样的问题：吞掉一切、原因不明
#     // C++ 里 catch(...) 是「捕获所有」，危险性与 Python 的裸 except 一样。
#     // 两门语言的建议也一致：缩小 try 范围、捕获具体类型。

print("=" * 72)
print("15.3.2 else 与 finally")
print("=" * 72)

# ------------------------------------------------------------------------------
# 【知识点 5】else：只在「try 里没有发生异常」时才执行
# ------------------------------------------------------------------------------
# 语法：
#     try: ...
#     except 类型: ...
#     else: ...        # 没有异常时才走这里
#
# 作用：把「成功之后才该做的事」和「可能出错的代码」分开，语义更清楚。
def divide(a, b):
    try:
        result = a / b               # 只有这一句可能出错
    except ZeroDivisionError:
        print("  捕获：除数不能为 0")
    else:
        print("  没有异常，else 执行：result =", result)
    finally:
        pass                         # 本节知识点 6 再讲


print("调用 divide(10, 2)：")
divide(10, 2)                        # 没有异常，else 执行：result = 5.0
print("调用 divide(10, 0)：")
divide(10, 0)                        # 捕获：除数不能为 0（else 不执行）

# 观察点：两次调用，finally 那块都执行了，但 else 只在第一次执行。
# 记忆：else = 「成功分支」，分开写能一眼看出「这段代码不在异常保护范围内」。

# C++ 对比：
#     // C++ 的 try-catch 没有 else 子句，只能把「成功后的代码」写在 try 块末尾：
#     try { double r = a / b; /* 成功代码 */ } catch (...) { }
#     // Python 的 else 是把「成功代码」从 try 里挪出来的语法糖，
#     // 好处是 try 块只剩真正可能抛异常的语句，责任更清晰。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 6】finally：无论有没有异常、有没有 return，都会执行
# ------------------------------------------------------------------------------
# 语法：
#     try: ...
#     except ...: ...
#     finally: ...     # 三条路（正常结束 / 被捕获 / 异常传播出去）都走这里
def run_and_log(should_fail):
    events = []
    try:
        events.append("try 开始")
        if should_fail:
            raise RuntimeError("模拟出错")       # 主动抛异常（15.4 节讲）
        events.append("try 正常结束")
    except RuntimeError:
        events.append("except 处理掉错误")
    finally:
        events.append("finally 清理")
    return events


print("正常路径：", run_and_log(False))
# ['try 开始', 'try 正常结束', 'finally 清理']
print("异常路径：", run_and_log(True))
# ['try 开始', 'except 处理掉错误', 'finally 清理']   <- 两条路 finally 都走到

# 更关键的场景：异常没被捕获（要往外传播），finally 依然执行。
def fail_but_clean():
    try:
        raise ValueError("这个错没人接")
    finally:
        print("  finally 在异常传播前执行了一次")


try:
    fail_but_clean()
except ValueError as e:
    print("  外层最终接到：", e)         # 这个错没人接

# C++ 对比：
#     // C++ 没有 finally，等价物是「析构函数」：
#     struct Guard { ~Guard(){ std::cout << "清理"; } };
#     void f() { Guard g; throw std::runtime_error("x"); }   // 栈展开时 g 析构
#     // Python 没有析构保证，所以给了 finally；文件/锁等资源更推荐 with（14.4 节），
#     // with 本质上就是「自动写好的 finally」。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 7】用 finally 做清理：关文件、删临时文件、恢复现场
# ------------------------------------------------------------------------------
# 场景：手动打开文件（不用 with），必须保证无论成功失败都关闭。
base = tempfile.gettempdir()
path = os.path.join(base, "py_study_demo_15_3_finally.txt")

f = open(path, "w", encoding="utf-8")
try:
    f.write("第一行\n")
    # 模拟中途出错（真实场景可能是编码错误、磁盘满等）
    # raise OSError("模拟写入失败")     # 取消注释会看到 finally 依然关文件
    f.write("第二行\n")
    print("写入完成，f.closed =", f.closed)        # False
finally:
    f.close()                                      # 无论上面怎样，这里一定执行
    print("finally 关闭文件，f.closed =", f.closed)  # True

with open(path, "r", encoding="utf-8") as reader:
    print("读回内容：", repr(reader.read()))        # '第一行\n第二行\n'
os.remove(path)                                     # 清理临时文件，不污染目录
print("临时文件已删除：", not os.path.exists(path))  # True

# 但有更省心的写法：with 已经替你做了「finally 关闭」（14.4 节）
with open(path, "w", encoding="utf-8") as f2:
    f2.write("with 版\n")
print("with 版结束后 f2.closed =", f2.closed)        # True

# C++ 对比：
#     std::ofstream f(path);
#     try { f << "第一行"; } catch (...) { f.close(); throw; }
#     // C++ 也常写「catch 里关闭再 rethrow」，但更地道的做法是 RAII：
#     // 让 ofstream 当局部对象，靠析构自动 close，根本不写 try。
#     // Python 的对应物就是 with —— 所以「显式 finally 关文件」在实践中很少见。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 8】finally 的两个坑：return 会吞异常、覆盖返回值
# ------------------------------------------------------------------------------
# 坑 1：finally 里写 return，会把正在传播的异常「吃掉」。
#     def bad():
#         try:
#             raise ValueError("应该被看到")
#         finally:
#             return "我赢了"      # 异常消失，调用者只拿到 "我赢了"
#     print(bad())                  # 我赢了（ValueError 永远看不到）
#     # 这种写法在 Python 3.14 会报 SyntaxWarning: 'return' in a 'finally' block
#
# 坑 2：try 里已经 return 了表达式，finally 里再改局部变量不影响返回值。
#     def tricky():
#         x = 1
#         try: return x        # 返回值 1 已确定
#         finally: x = 99      # 改局部变量无效
#     print(tricky())          # 1
print("坑 1：finally 里的 return 会吞掉异常（危险，只做说明不运行）")
print("坑 2：try 已 return，finally 里改局部变量不影响返回值")
print("结论：finally 只放「清理」代码，绝不放 return / break / continue")

# C++ 对比：
#     // C++ 的析构函数里抛异常或提前 return 都不存在（析构不能 return），
#     // 但「析构里抛异常」同样危险：栈展开过程中再抛会直接 terminate。
#     // 两门语言的结论一致：清理代码必须简单、不能改变控制流。

print("=" * 72)
print("15.3.3 捕获多个异常")
print("=" * 72)

# ------------------------------------------------------------------------------
# 【知识点 9】多个 except：按顺序匹配，只执行第一个命中的
# ------------------------------------------------------------------------------
def describe_error(value):
    try:
        return 100 / value
    except ZeroDivisionError:
        return "错误：除数不能为 0"
    except TypeError:
        return "错误：数据类型不对（需要数字）"


print("describe_error(0)   ->", describe_error(0))         # 错误：除数不能为 0
print("describe_error(None)->", describe_error(None))      # 错误：数据类型不对（需要数字）
print("describe_error(4)   ->", describe_error(4))         # 25.0

# 顺序很重要：父类必须写在子类后面，否则子类分支永远轮不到。
#     错误顺序示例（不要这么写）：
#         except Exception: ...      # 先写了父类
#         except ZeroDivisionError: # 永远执行不到（死代码）
print("顺序原则：具体类型在前，宽泛类型（Exception）在后")

# C++ 对比：
#     try { ... }
#     catch (const std::out_of_range&) { ... }   // 具体类型在前
#     catch (const std::exception&) { ... }      // 基类在后，规则完全一致：
#     // 也按书写顺序匹配，基类写前面同样会让后面的 catch 变成死代码。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 10】元组：一个 except 同时捕获多种异常
# ------------------------------------------------------------------------------
# 语法：except (类型1, 类型2, ...) as e:
# 适用：几种异常要用「同一种方式」处理时，避免复制粘贴。
def parse_number(text):
    try:
        return int(text)
    except (TypeError, ValueError) as e:
        print("  统一处理：", type(e).__name__, "->", e)
        return None


print("parse_number('42')  ->", parse_number("42"))        # 42
print("parse_number('abc') ->", parse_number("abc"))
print("parse_number(None)  ->", parse_number(None))
# 注意 TypeError 和 ValueError 的报错信息完全不同，用 as e 能看出具体是哪种。

# C++ 对比：
#     // C++11 起 catch 仍然只能写一个类型，想合并处理只能：
#     catch (const std::invalid_argument&) { ... } catch (const std::out_of_range&) { ... }
#     // 或者都继承同一个基类，catch 基类。Python 的元组写法更省事。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 11】Exception 兜底：什么时候该用、什么时候不该用
# ------------------------------------------------------------------------------
# Exception 是所有「普通异常」的基类（不含 SystemExit / KeyboardInterrupt）。
# 兜底的合理场景：
#     1) 程序最外层（如 main 函数）——保证任何意外都有友好提示，而不是一大坨 traceback；
#     2) 批处理循环里处理单条数据——一条坏了不影响其余（但要记录日志）；
#     3) 兜底之后一定要「把原因记下来」，否则等于掩盖 bug。
def process_batch(items):
    ok, failed = [], []
    for item in items:
        try:
            ok.append(int(item))
        except Exception as e:                  # 兜底：单条失败不影响整批
            failed.append((item, type(e).__name__, str(e)))
    return ok, failed


ok_list, bad_list = process_batch(["1", "x", None, "4"])
print("成功的：", ok_list)                        # [1, 4]
print("失败的：", bad_list)
# 实际输出是一条 ValueError（'x'）加一条 TypeError（None），形状见上面这行打印

# 不该用的场景：把 Exception 当「万能保险」，导致真正的 bug 被静默吞掉。
#     反例：
#         try:
#             result = business_logic()
#         except Exception:
#             result = None          # 编程错误（拼写、None、索引）全被藏起来
print("取舍：兜底要「记录 + 上报」，不能只 return None")

# C++ 对比：
#     try { ... } catch (const std::exception& e) { log(e.what()); }
#     // 对应 Python 的 except Exception as e；C++ 的 catch(...) 才对应 Python 的裸 except。
#     // 两者共同原则：兜底可以，但必须记录，否则 bug 会静默。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 12】不要用裸 except（except:）吞掉一切
# ------------------------------------------------------------------------------
# 裸 except 等价于 except BaseException，它连「不该被接住的信号」都会吞：
#     - KeyboardInterrupt：用户按 Ctrl+C 想中断程序，被你吞掉，程序继续跑；
#     - SystemExit：sys.exit() / 解释器退出，被吞掉后程序退不出去；
#     - GeneratorExit：生成器收尾信号。
# 它们都继承 BaseException，但「不是错误」，而是「控制流信号」。
print("KeyboardInterrupt 是 Exception 吗？", issubclass(KeyboardInterrupt, Exception))      # False
print("KeyboardInterrupt 是 BaseException 吗？", issubclass(KeyboardInterrupt, BaseException))  # True
print("ZeroDivisionError 是 Exception 吗？", issubclass(ZeroDivisionError, Exception))       # True

# 所以最坏写法（完全不要写）：
#     try:
#         do_something()
#     except:                # 连 Ctrl+C 都被吞
#         pass               # 而且什么都不说 —— 双重灾难
# 次坏写法：except Exception: pass（不吞 Ctrl+C，但仍然静默掩盖 bug）
# 推荐写法：写具体类型；确实要兜底就 except Exception as e: 并打印/记录 e
try:
    risky = int("oops")
except ValueError as e:                    # 具体类型 + 明确处理
    print("正确处理：输入不是整数 ->", e)

# C++ 对比：
#     try { ... } catch (...) { }        // 同样是「吞掉一切」，但 C++ 里没有 Ctrl+C 信号可吞
#     // Python 的裸 except 更危险，因为它会把「用户中断」也当成错误处理，
#     // 表现为「按了 Ctrl+C 程序却停不下来」。

print("=" * 72)
print("本节小结")
print("=" * 72)
print("1. try-except：try 放可能出错的语句，except 放处理逻辑，捕获后程序继续往下走；")
print("2. except 必须类型匹配（或匹配其子类），否则异常继续向上冒泡；")
print("3. as e 能拿到异常对象（type / str / args），但 e 在块结束会被删除，要在块外保留需另存；")
print("4. try 范围越小越容易定位问题，except 类型越具体越好，别用一大坨 try 包住整个函数；")
print("5. else 只在 try 没有异常时执行，用来放「成功之后才该做的事」；")
print("6. finally 无论正常、被捕获还是异常传播都执行，专门做清理；绝不在里面写 return；")
print("7. 多个 except 按书写顺序匹配，具体类型在前、Exception 在后；元组可一次捕获多种；")
print("8. 不要用裸 except（它连 Ctrl+C 都吞），兜底用 Exception 可以，但必须记录并上报原因。")
