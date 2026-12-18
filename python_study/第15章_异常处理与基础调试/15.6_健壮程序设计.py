# -*- coding: utf-8 -*-
"""
================================================================================
第 15 章 异常处理与基础调试
15.6 健壮程序设计
================================================================================
本节包含：
    15.6.1 输入容错设计
    15.6.2 文件异常处理
    15.6.3 用户交互程序优化

语法边界说明：
    本节把前五节的知识组装成「不会因为一次错误输入就崩掉」的程序。
    交互演示一律用「模拟输入队列」代替 input()，保证文件可完整跑完、不阻塞；
    真正的 input() 用法与第 3 章一致，这里只是把输入源换成了列表。
    文件演示全部落在 tempfile.gettempdir() 下，结束时删除（含权限恢复）。
    日志用标准库 logging（第 13 章标准库范围）；自定义异常类需要 class（第 16 章），不涉及。
================================================================================
"""

import logging
import os
import tempfile

base = tempfile.gettempdir()

print("=" * 72)
print("15.6.1 输入容错设计")
print("=" * 72)

# ------------------------------------------------------------------------------
# 【知识点 1】循环 + try/except：一直问到输入合法为止
# ------------------------------------------------------------------------------
# 模板：while True -> 取值 -> try 转换 -> 成功就 break -> 失败提示后继续
# 关键：break 只在成功路径上；任何异常都回到循环开头。
def read_int(prompt, queue):
    """从队列里取输入，直到拿到合法整数；队列空了返回 None。"""
    while True:
        if not queue:
            print("  （模拟输入已用尽，放弃）")
            return None
        raw = queue.pop(0)                       # 真实程序里这里是 input(prompt)
        print(f"  {prompt}{raw}")
        try:
            return int(raw)
        except ValueError as e:
            print(f"  × 输入无效：{e}")
            print("  → 请输入一个整数，例如 42")


queue_1 = ["abc", "", " 12 ", "7"]               # 错、空、带空格（能转成功）
print("开始读取整数：")
print("最终拿到：", read_int("请输入整数：", queue_1))       # 12（int 会忽略首尾空白）

# C++ 对比：
#     int x;
#     while (!(std::cin >> x)) { std::cin.clear(); std::cin.ignore(10000, '\n');
#                                std::cout << "请输入整数\n"; }
#     // C++ 必须手动 clear + ignore，否则无限循环（新手最常踩的坑）；
#     // Python 用「异常 + 循环」，不需要维护流状态。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 2】给用户明确的错误提示：期望什么 + 收到什么 + 下一步怎么做
# ------------------------------------------------------------------------------
# 坏提示：「输入错误」——不知道错在哪、该怎么改。
# 好提示：「年龄必须在 0~150 之间，收到 999 / 请重新输入 0~150 的整数」。
def ask_age(queue):
    while queue:
        raw = queue.pop(0)
        print(f"  请输入年龄：{raw}")
        try:
            age = int(raw)
            if not 0 <= age <= 150:
                raise ValueError(f"年龄必须在 0~150 之间，收到 {age}")
            return age
        except ValueError as e:
            print(f"  × {e}")
            print("  → 请重新输入 0~150 的整数，例如 25")
    return None


print("提示对比演示（模拟输入 abc / 999）：")
print("最终年龄：", ask_age(["abc", "999"]))       # 两次都失败，队列耗尽 -> None
print("换一组（-1 / 30）：", ask_age(["-1", "30"]))  # 30
print("提示模板：期望什么 + 收到什么 + 下一步怎么做")

# C++ 对比：
#     std::cerr << "年龄必须在 0~150 之间，收到 " << age << "\n";
#     // 提示语与语言无关；但 Python 的 f-string + repr 让「把收到的值嵌进提示」更省事，
#     // 这也是「提示要具体」在 Python 里更容易做到的原因。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 3】不要静默失败：吞掉异常还不吭声，是最坏的处理方式
# ------------------------------------------------------------------------------
# 反例（绝对不要写）：except Exception: return None —— 出错后什么都没说。
def save_bad(data):
    try:
        return data["score"] * 2
    except Exception:
        return None                 # 谁也不知道发生了什么


# 正例：至少说一句，最好再说清「下一步怎么办」。
def save_good(data):
    try:
        return data["score"] * 2
    except KeyError as e:
        print("  [警告] 数据缺少字段", e, "，已跳过这条记录")
        return None
    except TypeError as e:
        print("  [错误] 字段类型不对：", e, "（已记录，建议排查上游数据）")
        return None


print("反例 save_bad({}) =", save_bad({}))              # None（原因被吞）
print("正例 save_good({}) =", save_good({}))            # 警告 + None
print("正例 save_good({'score': None}) =", save_good({"score": None}))   # 错误 + None
print("原则：捕获之后至少要说一句；三个月后的你能看出发生了什么吗？")

# C++ 对比：
#     try { ... } catch (...) { }        // 同样静默失败
#     // C++ 的经典版本是「fopen 返回 nullptr 却不检查」，崩溃点离错误点很远。
#     // 语言无关结论：吞掉错误 = 把 bug 推迟到更难查的地方。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 4】加一道保险：限制重试次数 / 提供默认值，避免死循环
# ------------------------------------------------------------------------------
# while True 有风险：输入源永远不合法（管道、脚本、机器人）时会一直转。
def read_int_safe(prompt, queue, max_tries=3, default=0):
    for attempt in range(1, max_tries + 1):
        if not queue:
            print(f"  输入源为空，使用默认值 {default}")
            return default
        raw = queue.pop(0)
        print(f"  {prompt}{raw}（第 {attempt}/{max_tries} 次）")
        try:
            return int(raw)
        except ValueError:
            print("  × 不是整数")
    print(f"  重试 {max_tries} 次仍失败，使用默认值 {default}")
    return default


print("一直输错：", read_int_safe("数量：", ["a", "b", "c"]))      # 3 次后 -> 0
print("输入源为空：", read_int_safe("数量：", []))                  # 直接 -> 0
print("中途成功：", read_int_safe("数量：", ["x", "5", "9"]))       # -> 5

# C++ 对比：
#     for (int i = 0; i < 3; ++i) { if (std::cin >> x) return x; std::cin.clear(); }
#     // 套路一致：限次数 + 失败返回默认值。「重试必须有上限」是工程硬要求。

print("=" * 72)
print("15.6.2 文件异常处理")
print("=" * 72)

# ------------------------------------------------------------------------------
# 【知识点 5】FileNotFoundError：读一个不存在的文件
# ------------------------------------------------------------------------------
missing_path = os.path.join(base, "py_study_demo_15_6_missing.txt")
if os.path.exists(missing_path):
    os.remove(missing_path)                  # 确保它真的不存在

# 错误写法（会崩，注释掉）：
#     with open(missing_path, "r", encoding="utf-8") as f: content = f.read()
#     # FileNotFoundError: [Errno 2] No such file or directory: '...'
try:
    with open(missing_path, "r", encoding="utf-8") as f:
        content = f.read()
except FileNotFoundError as e:
    print("FileNotFoundError ->", type(e).__name__, e)
    # 信息里同时有 errno(2)、描述和完整路径——这才是能定位问题的错误信息

# 规避 1：先判断存在（适合「不存在算正常」）
print("存在吗：", os.path.exists(missing_path))         # False
# 规避 2：try/except 兜底（更推荐：exists 与 open 之间仍有竞争窗口）
try:
    with open(missing_path, "r", encoding="utf-8") as f:
        content = f.read()
except FileNotFoundError:
    content = ""
print("兜底后 content =", repr(content))                 # ''

# C++ 对比：
#     std::ifstream f(path);
#     if (!f) { std::cerr << "打开失败\n"; }   // ifstream 默认不抛异常，只设 fail 状态
#     // 要异常得先 f.exceptions(std::ios::failbit)；std::filesystem 才抛 filesystem_error。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 6】PermissionError：文件存在但没权限（附 OSError 家族）
# ------------------------------------------------------------------------------
# 文件操作异常家族（大多是 OSError 的子类）：
#     FileNotFoundError   路径不存在      PermissionError     权限不足
#     IsADirectoryError   把目录当文件开  NotADirectoryError  把文件当目录用
#     UnicodeDecodeError  编码不对（继承 ValueError，不属于 OSError）
locked_path = os.path.join(base, "py_study_demo_15_6_locked.txt")
with open(locked_path, "w", encoding="utf-8") as f:
    f.write("这是一份没有读权限的文件\n")
os.chmod(locked_path, 0o000)                 # 去掉权限，制造 PermissionError

# 错误写法（会崩，注释掉）：
#     with open(locked_path, "r", encoding="utf-8") as f: f.read()
#     # PermissionError: [Errno 13] Permission denied: '...'
try:
    with open(locked_path, "r", encoding="utf-8") as f:
        print(f.read())
except PermissionError as e:
    print("PermissionError ->", type(e).__name__, e)
    print("  提示用户：没有读取权限，请检查权限设置或换一个文件")
finally:
    os.chmod(locked_path, 0o644)             # 恢复权限，否则删不掉
    os.remove(locked_path)                   # 清理临时文件
print("清理完成：", not os.path.exists(locked_path))      # True

# 另外两个常见成员（会崩，注释掉）：
#     open(base, "r")                        # IsADirectoryError: [Errno 21] Is a directory
#     open(base + "/no_dir/x.txt", "w")       # FileNotFoundError（父目录不存在）
print("记住：OSError 是文件异常的总类，捕获它能一次兜住所有文件系统问题")

# C++ 对比：
#     std::ifstream f(path);  if (!f) { /* 只知道失败，原因要看 errno */ }
#     // C++ 靠 errno / std::error_code 区分原因，Python 用不同异常类型区分，
#     // 所以 Python 的 except 可以写得很精确，也更容易把提示语做对。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 7】把文件读写放进 try，用 with 保证关闭
# ------------------------------------------------------------------------------
# 分工：with 管「资源释放」，try 管「错误处理」，两者互补。
ok_path = os.path.join(base, "py_study_demo_15_6_data.txt")


def save_lines(path, lines):
    try:
        with open(path, "w", encoding="utf-8") as f:
            for line in lines:
                f.write(line + "\n")
        return True
    except OSError as e:                     # 统一兜住文件系统相关异常
        print("  保存失败：", type(e).__name__, "->", e)
        return False


def load_lines(path):
    try:
        with open(path, "r", encoding="utf-8") as f:
            return [line.rstrip("\n") for line in f]
    except FileNotFoundError:
        print("  文件不存在，返回空列表")
        return []
    except OSError as e:
        print("  读取失败：", type(e).__name__, "->", e)
        return []


print("保存：", save_lines(ok_path, ["张三 90", "李四 85"]))     # True
print("读取：", load_lines(ok_path))                             # ['张三 90', '李四 85']
print("读不存在的：", load_lines(ok_path + ".bak"))              # 文件不存在 -> []
os.remove(ok_path)

# C++ 对比：
#     std::ofstream f(p);
#     if (!f) return false;          // 用返回值表达失败
#     ...
#     return true;                   // 出作用域时析构自动关闭（RAII）
#     // Python 的 with 对应 C++ 的析构关闭；区别是错误用异常传，而不是返回值。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 8】tempfile：给临时数据找个安全的位置
# ------------------------------------------------------------------------------
# 为什么用它：不污染项目目录、文件名唯一、可以自动清理。
# 常用三件套：
#     tempfile.gettempdir()          系统临时目录
#     tempfile.NamedTemporaryFile()  有名字的临时文件（可自动删）
#     tempfile.TemporaryDirectory()  临时目录，with 结束时整个目录删除
print("临时目录：", base)
print("本节用 gettempdir + 自己拼名字：便于观察，但要自己删")

with tempfile.TemporaryDirectory() as tmpdir:
    demo = os.path.join(tmpdir, "a.txt")
    with open(demo, "w", encoding="utf-8") as f:
        f.write("临时内容\n")
    print("目录内文件：", os.listdir(tmpdir))           # ['a.txt']
    try:
        open(os.path.join(tmpdir, "nope.txt"), "r", encoding="utf-8")
    except FileNotFoundError as e:
        print("  临时环境里随便试错：", type(e).__name__)
print("出块后目录还在吗：", os.path.exists(tmpdir))     # False

# C++ 对比：
#     std::filesystem::temp_directory_path();   // 临时目录
#     std::tmpfile();                           // C 的临时文件句柄，进程结束自动删
#     // Python 的 TemporaryDirectory 用 with 管理生命周期，对应 C++ 的 RAII 析构删除。

print("=" * 72)
print("15.6.3 用户交互程序优化")
print("=" * 72)

# ------------------------------------------------------------------------------
# 【知识点 9】异常信息对用户友好：把技术错误翻译成「人话」
# ------------------------------------------------------------------------------
# 技术信息（str(e)）是给开发者看的；用户需要的是「我该做什么」——用字典做映射表。
USER_MESSAGES = {
    "FileNotFoundError": "找不到指定的文件，请确认路径是否正确。",
    "PermissionError": "没有权限访问这个文件，请检查权限设置。",
    "IsADirectoryError": "你选的是一个文件夹，请选择具体的文件。",
    "UnicodeDecodeError": "文件编码不是 UTF-8，请先转换编码再打开。",
}


def friendly_error(e):
    """把异常对象翻译成一句用户能看懂的话。"""
    name = type(e).__name__
    hint = USER_MESSAGES.get(name, "发生了未预期的问题，请稍后重试或联系管理员。")
    return f"{hint}（错误类型：{name}）"


try:
    open(os.path.join(base, "py_study_demo_15_6_none.txt"), "r", encoding="utf-8")
except OSError as e:
    print("给开发者：", e)
    print("给用户  ：", friendly_error(e))
    # 给用户：找不到指定的文件，请确认路径是否正确。（错误类型：FileNotFoundError）
print("规则：用户看提示，开发者看 traceback（写进日志），两者分开")

# C++ 对比：
#     // 做法相同：异常类型 -> 提示语的映射。C++ 通常在 catch 分支里直接写提示；
#     // Python 能拿到 type(e).__name__ 字符串，用字典查表更灵活、更易维护。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 10】区分「用户错误」与「程序 bug」：处理方式完全不同
# ------------------------------------------------------------------------------
# 用户错误（可预期）：路径错、格式错、余额不足
#     -> 捕获 + 提示 + 允许重试，只捕获具体类型
# 程序 bug（不可预期）：拼写、逻辑、None 未检查
#     -> 不要吞！让它崩并保留 traceback；若捕获必须「记录 + 重新抛出」
def process_user_file(path):
    try:
        with open(path, "r", encoding="utf-8") as f:
            return f.read()
    except (FileNotFoundError, PermissionError, IsADirectoryError) as e:
        print("  [用户错误]", friendly_error(e))       # 可预期 -> 提示即可
        return None
    # 其余异常不捕获：让它冒泡，真 bug 不会被伪装成「文件有问题」


def process_developer_data(data):
    try:
        return data["items"][0]["price"] * 2
    except KeyError:
        print("  [程序 bug] 数据结构不符合约定，记录后继续抛出")
        raise                                           # 重新抛出：不掩盖 bug


print("用户错误分支：", process_user_file("/no/such/file.txt"))     # None
print("程序 bug 分支：")
try:
    process_developer_data({})
except KeyError as e:
    print("  上层最终看到：", type(e).__name__, "->", e)

# C++ 对比：
#     // C++ 靠异常类型区分：业务异常自定义类，编程错误用 assert / terminate。
#     // 共识相同：不要用 catch(...) 把编程错误伪装成「外部原因」，
#     // 否则 bug 会变成「偶发、无法复现」，那才是最贵的 bug。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 11】记录日志的思路：给「以后排查」留证据
# ------------------------------------------------------------------------------
# 为什么不用 print：日志有级别、有时间、能落文件、能整体关掉，且不污染标准输出。
# 级别（低到高）：DEBUG < INFO < WARNING < ERROR < CRITICAL
log_path = os.path.join(base, "py_study_demo_15_6_app.log")
logging.basicConfig(
    filename=log_path,
    level=logging.INFO,
    format="%(levelname)s %(message)s",      # 简化格式，方便演示
    force=True,                              # 覆盖旧配置，避免重复 handler
)


def divide_and_log(a, b):
    try:
        logging.info("开始计算 %s / %s", a, b)
        return a / b
    except ZeroDivisionError:
        logging.exception("除零错误：a=%s b=%s", a, b)   # 自动把 traceback 写进日志
        return None


print("计算结果：", divide_and_log(10, 2))      # 5.0
print("计算结果：", divide_and_log(10, 0))      # None（同时记录一条带 traceback 的日志）

logging.shutdown()                              # 刷新并关闭文件，才能读到内容
with open(log_path, "r", encoding="utf-8") as f:
    log_lines = f.read().splitlines()
print("日志前 3 行：")
for line in log_lines[:3]:
    print("  |", line)
os.remove(log_path)

# 日志三条经验：
#     1) 记「上下文」而不只是「出错了」：参数、用户、文件路径；
#     2) 正常流程 INFO，可恢复问题 WARNING，真错误 ERROR + exception；
#     3) 日志里不要出现密码、身份证号等敏感信息（先脱敏）。
print("经验：日志记上下文、分级、脱敏；traceback 只进日志，不进用户界面")

# C++ 对比：
#     // C++ 标准库没有日志设施，常用 spdlog / glog / syslog。
#     // Python 的 logging 是标准库自带，加日志成本几乎为零，
#     // 但 level / sink / format 这些概念与 spdlog 是相通的。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 12】完整示例：一个「崩不掉」的成绩录入统计程序
# ------------------------------------------------------------------------------
# 三段式：解析（raise）-> 批量收集并记录失败 -> 统一展示。
def parse_score(raw):
    """把一条输入解析成 0~100 的成绩；非法则 raise ValueError（信息写清楚）。"""
    text = raw.strip()
    if not text:
        raise ValueError("空输入")
    try:
        score = float(text)
    except ValueError:
        raise ValueError(f"{raw!r} 不是数字") from None
    if not 0 <= score <= 100:
        raise ValueError(f"成绩必须在 0~100 之间，收到 {score}")
    return score


def collect(scores_raw):
    """返回 (有效成绩列表, 被跳过的记录列表)，一条坏数据不影响整批。"""
    valid, skipped = [], []
    for index, raw in enumerate(scores_raw, start=1):
        try:
            valid.append(parse_score(raw))
        except ValueError as e:
            skipped.append((index, raw, str(e)))
    return valid, skipped


def report(valid, skipped):
    print(f"  共 {len(valid) + len(skipped)} 条，有效 {len(valid)} 条，跳过 {len(skipped)} 条")
    for index, raw, reason in skipped:
        print(f"    第 {index} 条 {raw!r} 被跳过：{reason}")
    if not valid:
        print("  没有有效成绩，无法统计")
        return None
    average = sum(valid) / len(valid)
    print(f"  平均分 {average:.1f}，最高 {max(valid)}，最低 {min(valid)}")
    return average


raw_data = ["90", " 85 ", "abc", "", "120", "100", "60.5"]
print("开始处理成绩（模拟输入）：")
valid_scores, skipped_rows = collect(raw_data)
print("统计报告：")
report(valid_scores, skipped_rows)
# 结果：有效 4 条（90 / 85 / 100 / 60.5），跳过 3 条（'abc'、空、'120'）
#       平均分 83.9，最高 100.0，最低 60.5

# 「健壮」体现在四点：
#     1) parse_score 只负责一条数据的解析与校验，错了带原因 raise；
#     2) collect 逐条捕获，一条坏数据不中断整批；
#     3) report 只负责展示，不参与校验；
#     4) 被跳过的数据「带原因记录」，而不是静默丢弃。
print("结构：解析 raise -> 批量收集并记录 -> 统一展示（职责分离）")

# C++ 对比：
#     // 同样三段式：parseScore（抛异常）/ collect（逐条 try-catch 记录失败）/ report。
#     // 差异只在错误表达：C++ 可能用 std::optional 返回，Python 用异常更自然；
#     // 「不让单条数据影响整批」的思路完全一致。

print("=" * 72)
print("本节小结")
print("=" * 72)
print("1. 输入容错模板：while + try/except，成功才 break，失败提示后继续下一轮；")
print("2. 错误提示要具体：期望什么 + 收到什么 + 下一步怎么做，远胜「输入错误」四个字；")
print("3. 绝不要静默失败（except: pass / 只 return None），至少说一句或记一条日志；")
print("4. 循环必须有保险：限制重试次数、给默认值或允许退出，否则输入源异常时会死循环；")
print("5. FileNotFoundError 与 PermissionError 都是 OSError 的子类，可用父类统一兜住；")
print("6. with 负责关文件，try 负责处理错误；exists 判断存在竞争窗口，优先 try/except；")
print("7. tempfile.gettempdir / TemporaryDirectory 放临时数据：不污染项目目录、还能自动清理；")
print("8. 用户错误「提示 + 重试」，程序 bug「记录 + 重新抛出」；日志记上下文、分级、脱敏。")
