# -*- coding: utf-8 -*-
"""
================================================================================
第 14 章 文件操作
14.5 文件操作案例
================================================================================
本节包含：
    14.5.1 备忘录系统
    14.5.2 成绩文件管理
    14.5.3 简单日志记录

语法边界说明：
    本节是本章的收口，把 14.1~14.4 的知识串成三个小系统，只用：
    文件读写 + with + 列表/字典 + 字符串方法 + f-string + def + datetime。
    不使用 try/except（第 15 章）、不使用 class（第 16 章）。
    「文件不存在」「数据格式不对」统一靠 os.path.exists 与格式校验挡掉，不靠异常兜底。
    所有数据文件都在 tempfile.gettempdir() 下，案例结束即删除。
================================================================================
"""

import os
import tempfile
import datetime

base = tempfile.gettempdir()

print("=" * 72)
print("14.5.1 备忘录系统")
print("=" * 72)

# ------------------------------------------------------------------------------
# 【知识点 1】需求拆解：一个备忘录 = 一个文本文件 + 四个操作
# ------------------------------------------------------------------------------
# 四个功能正好覆盖文件操作的四种基本动作：
#     1) 整体写入（多条一次性写进文件）-> "w"      2) 读取全部并编号显示 -> "r"
#     3) 追加一条新备忘                -> "a"      4) 删除全部              -> os.remove
# 存储格式选最朴素的「一行一条」，人直接打开也能看懂，程序只需要 rstrip 和遍历。
memo_path = os.path.join(base, "py_study_demo_14_5_memo.txt")

# C++ 对比：
#     void memo_write_all(const fs::path& p, const std::vector<std::string>& items);
#     void memo_append(const fs::path& p, const std::string& item);
#     int  memo_show(const fs::path& p);   void memo_clear(const fs::path& p);
#     // 同样是「一个文件 + 几个函数」，区别只在「用 with 还是用析构」关闭。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 2】功能 1、2：整体写入 + 读取并编号显示
# ------------------------------------------------------------------------------
def memo_write_all(path, items):
    """把多条备忘整体写入文件（覆盖原有内容），返回写入条数。"""
    with open(path, "w", encoding="utf-8") as f:
        for item in items:
            f.write(item + "\n")        # 自己补换行，一行一条
    return len(items)


def memo_show(path):
    """读取全部备忘并编号显示，返回条数；文件不存在时返回 0。"""
    if not os.path.exists(path):
        print("   （还没有任何备忘）")
        return 0
    with open(path, "r", encoding="utf-8") as f:
        lines = [line.rstrip("\n") for line in f]      # 去掉行尾换行
    lines = [line for line in lines if line.strip()]   # 过滤空行（8.1 节推导式）
    for index, line in enumerate(lines, start=1):      # 编号从 1 开始
        print(f"   {index}. {line}")
    return len(lines)


# C++ 对比：
#     std::ofstream out(p);                                  // 默认 trunc
#     for (const auto& s : items) out << s << "\n";
#     // 读取侧：while (std::getline(in, line)) { ++i; cout << i << ". " << line; }
#     // getline 已经去掉了 \n，所以 C++ 版不需要 rstrip，这是最容易踩反的差异。

# ------------------------------------------------------------------------------
# 【知识点 3】功能 3、4：追加一条 + 删除全部
# ------------------------------------------------------------------------------
def memo_append(path, item):
    """追加一条备忘到文件末尾。"""
    with open(path, "a", encoding="utf-8") as f:       # a = 不清空，接在末尾
        f.write(item + "\n")


def memo_clear(path):
    """删除整个备忘文件，返回是否真的删了。"""
    if os.path.exists(path):
        os.remove(path)                 # 删文件（不是清空内容）
        return True
    return False


# 两种「清空」的区别：
#     os.remove(path)              -> 文件没了，下次写入重新创建
#     open(path, "w").close()      -> 文件还在，只是内容被清空
# 这里选「删文件」，语义是「一键清空备忘录」，更彻底。

# C++ 对比：
#     std::ofstream out(p, std::ios::app);   // 追加必须显式 app，默认会 trunc
#     std::filesystem::remove(p);            // 对应 os.remove

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 4】跑一遍完整流程：写入 -> 显示 -> 追加 -> 显示 -> 删除
# ------------------------------------------------------------------------------
print("【1】首次写入 3 条备忘：", memo_write_all(memo_path, ["买牛奶", "给妈妈打电话", "复习文件操作"]))
# 【1】首次写入 3 条备忘： 3
print("【2】读取并编号显示：")
print("   共", memo_show(memo_path), "条")
#    1. 买牛奶 / 2. 给妈妈打电话 / 3. 复习文件操作 / 共 3 条

print("【3】追加 2 条后再显示：")
memo_append(memo_path, "交房租")
memo_append(memo_path, "预约体检")
memo_show(memo_path)
#    1. 买牛奶 ... 5. 预约体检

print("【4】再追加一条「纯空格」（验证空行过滤）：")
memo_append(memo_path, "   ")
print("   显示条数（空行被跳过）：", memo_show(memo_path))     # 5

print("【5】删除全部：")
print("   删除成功：", memo_clear(memo_path))                 # True
memo_show(memo_path)                                          # （还没有任何备忘）
print("   再删一次：", memo_clear(memo_path))                 # False（已经没了）

# C++ 对比：
#     // 流程完全一样，只是每个函数内部换成了 fstream。
#     // 共同点：所有操作都「以文件为唯一真相」，程序退出再启动，数据仍在。

print("=" * 72)
print("14.5.2 成绩文件管理")
print("=" * 72)

# ------------------------------------------------------------------------------
# 【知识点 5】需求拆解：写原始数据 -> 读并解析 -> 统计 -> 写另一个文件
# ------------------------------------------------------------------------------
# 一个典型的数据流小系统：
#     scores.csv --读--> [(姓名, 分数)] --统计--> report.txt
# 三个关键点：写入用「一行一条、逗号分隔」的 CSV 风格；读取按行 split 成元组；
# 统计结果写进另一个文件留存，而不是打印完就丢。
score_src = os.path.join(base, "py_study_demo_14_5_scores.csv")
score_report_path = os.path.join(base, "py_study_demo_14_5_report.txt")

score_lines = ["张三,88", "李四,92", "王五,79", "赵六,65", "钱七,95"]
with open(score_src, "w", encoding="utf-8") as f:
    f.writelines(line + "\n" for line in score_lines)
print("成绩文件已写入：", os.path.basename(score_src), "，共", len(score_lines), "行")
# 成绩文件已写入： py_study_demo_14_5_scores.csv ，共 5 行

# C++ 对比：
#     // C++ 对应「读 csv -> vector<pair<string,int>> -> 统计 -> ofstream 写报表」，
#     // 只是 split 要自己写：while (std::getline(ss, field, ',')) ...

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 6】读取并解析成 (姓名, 分数)：先校验再转换
# ------------------------------------------------------------------------------
def load_scores(path):
    """读取 csv 文件，返回 [(姓名, 分数), ...]；文件不存在返回空列表。"""
    rows = []
    if not os.path.exists(path):
        return rows
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()                        # 去掉行尾 \n 与首尾空格
            if line == "" or line.startswith("#"):     # 跳过空行与注释行
                continue
            parts = line.split(",")
            if len(parts) != 2:                        # 格式不对就跳过（本章不用 try）
                print("   跳过格式不正确的行：", repr(line))
                continue
            rows.append((parts[0].strip(), int(parts[1].strip())))
    return rows


records = load_scores(score_src)
print("解析出的记录数：", len(records))          # 5
for name, score in records:
    print(f"   {name} -> {score}")               # 张三 -> 88 ... 钱七 -> 95

# 关键：先判断 len(parts) 再 int()，脏数据就被挡在转换之前。
# 这就是「不用 try 也能防住格式错误」的写法——先校验、后转换。

# C++ 对比：
#     std::string line;
#     while (std::getline(in, line)) {
#         auto pos = line.find(',');
#         if (pos == std::string::npos) continue;      // 同样的「先校验」
#         rows.push_back({line.substr(0, pos), std::stoi(line.substr(pos + 1))});
#     }
#     // C++ 的 std::stoi 遇到非数字抛 invalid_argument，Python 的 int("abc") 抛 ValueError。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 7】统计：手写循环求总分/平均分/最高/最低/及格率
# ------------------------------------------------------------------------------
def summarize(rows):
    """对 [(姓名, 分数)] 做统计，返回字典；空列表提前返回，避免除以 0。"""
    if not rows:
        return {"人数": 0}
    total = 0
    best_name, best_score = rows[0]
    worst_name, worst_score = rows[0]
    passed = 0
    for name, score in rows:
        total += score
        if score > best_score:                  # 手写比较，不引入 lambda
            best_name, best_score = name, score
        if score < worst_score:
            worst_name, worst_score = name, score
        if score >= 60:
            passed += 1
    return {
        "人数": len(rows), "总分": total, "平均分": total / len(rows),
        "最高分": best_score, "最高分姓名": best_name,
        "最低分": worst_score, "最低分姓名": worst_name,
        "及格人数": passed, "及格率": passed / len(rows) * 100,
    }


stats = summarize(records)
print("人数 / 总分 / 平均分：", stats["人数"], stats["总分"], f"{stats['平均分']:.2f}")
# 5 419 83.80
print("最高分 / 最低分：", stats["最高分"], stats["最高分姓名"],
      "/", stats["最低分"], stats["最低分姓名"])
# 95 钱七 / 65 赵六
print("及格人数 / 及格率：", stats["及格人数"], f"{stats['及格率']:.1f}%")
# 5 100.0%

# 排名：把 (分数, 姓名) 放进列表，sorted 默认按元组第一个元素（分数）比较，
# reverse=True 变成从高到低——这样就不需要写 key=lambda。
ranked = sorted([(score, name) for name, score in records], reverse=True)
print("按分数排名：")
for i, (score, name) in enumerate(ranked, start=1):
    print(f"   {i}. {name} {score}")
#    1. 钱七 95 / 2. 李四 92 / 3. 张三 88 / 4. 王五 79 / 5. 赵六 65

# C++ 对比：
#     std::sort(v.begin(), v.end(), [](auto& a, auto& b){ return a.second > b.second; });
#     // C++ 要写比较器；Python 用「元组默认比较 + reverse」就能免掉 lambda。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 8】把统计结果写进另一个文件（报表），再读回验证
# ------------------------------------------------------------------------------
def write_report(path, stats, rows):
    """把统计结果写成一份可读的报表文件，返回写入的行数。"""
    out_lines = [
        "# 成绩统计报告",
        "统计时间：" + datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "-" * 32,
        f"人数：{stats['人数']}", f"总分：{stats['总分']}",
        f"平均分：{stats['平均分']:.2f}",
        f"最高分：{stats['最高分']}（{stats['最高分姓名']}）",
        f"最低分：{stats['最低分']}（{stats['最低分姓名']}）",
        f"及格率：{stats['及格率']:.1f}%",
        "-" * 32, "明细：",
    ]
    for i, (name, score) in enumerate(rows, start=1):
        out_lines.append(f"{i}. {name} {score}")
    with open(path, "w", encoding="utf-8") as f:      # 报表用 "w"：每次重新生成
        f.writelines(line + "\n" for line in out_lines)
    return len(out_lines)


print("报表已写入，共", write_report(score_report_path, stats, records), "行")   # 16 行
with open(score_report_path, "r", encoding="utf-8") as f:
    report_text = f.read()
print("报表内容（第 2 行是运行时刻，会变）：")
for line in report_text.splitlines():
    print("   ", line)
#    # 成绩统计报告 / 统计时间：2026-12-18 14:xx:xx / --------------------------------
#    人数：5 / 总分：419 / 平均分：83.80 / 最高分：95（钱七） / 最低分：65（赵六）
#    及格率：100.0% / -------------------------------- / 明细： / 1. 张三 88 ...

# 小结：原始 csv 只读不改，报表每次重新生成（幂等），两个文件各司其职。
# C++ 对比：
#     out << std::fixed << std::setprecision(2) << avg << "\n";   // 格式化要手动设
#     // Python 的 f"{avg:.2f}" 更简短，且不用管流状态（setprecision 会一直生效）。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 9】边界：空文件 / 不存在的文件都不能崩
# ------------------------------------------------------------------------------
empty_path = os.path.join(base, "py_study_demo_14_5_empty.csv")
open(empty_path, "w", encoding="utf-8").close()      # 造一个空文件

print("空文件解析结果：", load_scores(empty_path))     # []
print("空数据的统计：", summarize([]))                 # {'人数': 0}
print("不存在的文件：", load_scores(os.path.join(base, "py_study_demo_14_5_none.csv")))   # []

# 每个函数都先处理「没有数据」的分支，主流程就不用 try 兜底；
# summarize 对空列表提前 return，避免了 sum/0 的 ZeroDivisionError。
# C++ 对比：
#     // 空 vector 求平均在 C++ 里是「除以 0」——整数除法是未定义行为，比异常更危险。

os.remove(empty_path)
os.remove(score_src)
os.remove(score_report_path)

print("=" * 72)
print("14.5.3 简单日志记录")
print("=" * 72)

# ------------------------------------------------------------------------------
# 【知识点 10】日志格式与写日志：'a' 追加 + 固定格式 + 时间戳
# ------------------------------------------------------------------------------
# 日志文件两条铁律：1) 用 "a" 追加，绝不覆盖（流水账只增不改）；
#                   2) 一行一条、格式固定，人能看、程序也能解析。
# 本案例格式：[2026-12-18 09:30:00] [INFO] 程序启动
#              ^时间戳              ^等级   ^消息
log_path = os.path.join(base, "py_study_demo_14_5_app.log")


def make_log_line(level, message, when=None):
    """拼一行日志。when 传 datetime 对象；不传就用当前时间。"""
    if when is None:
        when = datetime.datetime.now()
    return f"[{when.strftime('%Y-%m-%d %H:%M:%S')}] [{level}] {message}"


def log_append(path, level, message, when=None):
    """追加一行日志到文件（"a" 模式）。"""
    with open(path, "a", encoding="utf-8") as f:
        f.write(make_log_line(level, message, when) + "\n")


# 演示：前 5 条用「固定时间」让输出可复现，最后 1 条用真实当前时间
t0 = datetime.datetime(2026, 12, 18, 9, 30, 0)
log_append(log_path, "INFO", "程序启动", t0)
log_append(log_path, "INFO", "加载配置文件 config.ini", t0)
log_append(log_path, "WARNING", "配置项 timeout 缺失，使用默认值 30s", t0)
log_append(log_path, "ERROR", "连接数据库失败：timeout", t0)
log_append(log_path, "ERROR", "重试第 1 次失败", t0)
log_append(log_path, "INFO", "服务已就绪")       # 不传 when，用当前时间

with open(log_path, "r", encoding="utf-8") as f:
    for line in f:
        print("   ", line.rstrip("\n"))
#    [2026-12-18 09:30:00] [INFO] 程序启动
#    [2026-12-18 09:30:00] [WARNING] 配置项 timeout 缺失，使用默认值 30s
#    [2026-12-18 09:30:00] [ERROR] 连接数据库失败：timeout
#    [运行时刻的真实时间] [INFO] 服务已就绪

# strftime 格式符：%Y 四位年 %m 月 %d 日 %H 时(24h) %M 分 %S 秒。
# C++ 对比：
#     std::time_t t = std::time(nullptr); std::tm tm = *std::localtime(&t);
#     std::strftime(buf, sizeof(buf), "%Y-%m-%d %H:%M:%S", &tm);
#     // 格式符完全一样（C++20 可用 std::format("{:%Y-%m-%d %H:%M:%S}", ...)）。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 11】解析日志并统计各等级条数
# ------------------------------------------------------------------------------
def parse_log_line(line):
    """把一行日志拆成 (时间, 等级, 消息)；格式不对返回 None。"""
    # 用 "] "（方括号 + 空格）最多切 3 段：
    #     ["[2026-12-18 09:30:00", "[ERROR", "连接数据库失败：timeout"]
    parts = line.rstrip("\n").split("] ", 2)
    if len(parts) != 3:
        return None
    return (parts[0].lstrip("["), parts[1].lstrip("["), parts[2])


def log_summary(path):
    """统计日志里各等级的条数，返回 (总条数, {等级: 条数})。"""
    counts = {}
    total = 0
    if not os.path.exists(path):
        return 0, counts
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            parsed = parse_log_line(line)
            if parsed is None:
                continue
            level = parsed[1]
            total += 1
            counts[level] = counts[level] + 1 if level in counts else 1
    return total, counts


total, counts = log_summary(log_path)
print("日志总条数：", total)                        # 6
print("各等级条数：")
for level in sorted(counts):                        # sorted 让输出顺序稳定
    print(f"   {level:<8}{counts[level]}")
#    ERROR   2 / INFO    3 / WARNING 1
print("占比检查：", sum(counts.values()) == total)     # True

# C++ 对比：
#     std::map<std::string,int> counts;          // 天然有序，等价于 dict + sorted
#     ++counts[level];                           // map 用 [] 不存在会插入 0
#     // Python 的 dict 直接 counts[level] 会 KeyError，所以要先判断或 counts.get。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 12】按等级筛选（推导式）+ 日志轮转思路
# ------------------------------------------------------------------------------
with open(log_path, "r", encoding="utf-8") as f:
    error_lines = [line.rstrip("\n") for line in f if "[ERROR]" in line]
print("只有 ERROR 的行：", len(error_lines), "条")     # 2 条
for line in error_lines:
    print("   ", line)
#    [2026-12-18 09:30:00] [ERROR] 连接数据库失败：timeout
#    [2026-12-18 09:30:00] [ERROR] 重试第 1 次失败
if error_lines:
    print("最后一条 ERROR 的时间：", parse_log_line(error_lines[-1])[0])
    # 2026-12-18 09:30:00

# 日志只增不改，长期运行会撑爆磁盘，工程上三条常见策略：
#     按天切分（app-2026-12-18.log）/ 按大小滚动（超过 10MB 改名归档）/ 定期删除。
# 真实项目交给 logging 模块的 RotatingFileHandler，不用手写。
print("按天切分的文件名形如：", "app-" + datetime.datetime.now().strftime("%Y-%m-%d") + ".log")

# C++ 对比：
#     // C++ 也要自己实现轮转，或者用 spdlog 的 rotating_file_sink。
#     // 结论一致：轮转是框架该干的事，别手写。

os.remove(log_path)
print("日志文件已删除：", os.path.exists(log_path))     # False

print("=" * 72)
print("本节小结")
print("=" * 72)
print("1. 备忘录系统 = 四种基本动作：整体写入('w')、读取显示('r')、追加('a')、删除(os.remove)；")
print("2. 存储格式越简单越好：一行一条，人打开能看懂，程序只需 rstrip + 遍历；")
print("3. 编号显示用 enumerate(lines, start=1)，跳过空行用推导式过滤；")
print("4. 成绩管理是「csv 原始数据 -> 解析成元组列表 -> 统计 -> 写另一份报表」的数据流；")
print("5. 解析文本要先校验（空行、split 长度）再 int 转换，不用 try 也能挡住脏数据；")
print("6. 统计函数要处理空数据分支，否则空列表求平均会除以 0；")
print("7. 日志用 'a' 追加 + 固定格式 [时间] [等级] 消息，时间戳由 datetime.strftime 生成；")
print("8. 日志分析靠「逐行遍历 + 解析 + 字典计数」，字典累加前先判断 key 是否存在。")
