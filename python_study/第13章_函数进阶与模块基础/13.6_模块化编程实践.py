# -*- coding: utf-8 -*-
"""
================================================================================
第 13 章 函数进阶与模块基础
13.6 模块化编程实践
================================================================================
本节包含：
    13.6.1 拆分工具函数
    13.6.2 组织业务逻辑
    13.6.3 简单项目目录初步

语法边界说明：
    本节是「综合实践」，只把前面学过的东西重新组织：函数定义与调用、
    默认参数与关键字参数（13.1）、模块与 import 的概念（13.4）、
    字符串方法（第 5 章）、列表与推导式（第 8、9 章）、内置函数 sum / round。
    本节不涉及文件读写（第 14 章）、try/except（第 15 章）、类（第 16 章）；
    「目录树」用 print 画出来，不实际创建目录或读取文件。
    所有示例都在本文件内自包含，可单独运行。
================================================================================
"""

print("=" * 72)
print("13.6.1 拆分工具函数")
print("=" * 72)

# ------------------------------------------------------------------------------
# 【知识点 1】反例：一条流水线全塞在一个函数里
# ------------------------------------------------------------------------------
# 需求：把 ["张三:88", "李四:59", ...] 这样的文本记录变成「姓名 + 分数 + 等级」，
#       跳过非法记录，最后统计有效条数与平均分。
RAW_RECORDS = ["张三:88", "李四:59", "王五:92", "赵六:abc", "钱七:77"]


def process_scores_bad(raw):
    total = 0
    count = 0
    for item in raw:
        # 第 1 段：校验 + 拆字段
        if ":" not in item:
            print("  跳过非法记录：", item)
            continue
        name, score_text = item.split(":", 1)      # 字符串方法（第 5 章）
        score_text = score_text.strip()
        if not score_text.isdigit():
            print("  跳过非法记录：", item)
            continue
        score = int(score_text)
        if score < 0 or score > 100:
            print("  跳过越界记录：", item)
            continue
        # 第 2 段：算等级
        if score >= 90:
            level = "A"
        elif score >= 80:
            level = "B"
        elif score >= 60:
            level = "C"
        else:
            level = "D"
        # 第 3 段：累加
        total += score
        count += 1
        # 第 4 段：打印
        print("  " + name + "：" + str(score) + " 分，等级 " + level)
    if count == 0:
        print("  没有有效记录")
    else:
        print("  有效记录", count, "条，平均分", round(total / count, 1))


print("改造前：")
process_scores_bad(RAW_RECORDS)
#   张三：88 分，等级 B
#   李四：59 分，等级 D
#   王五：92 分，等级 A
#   跳过非法记录： 赵六:abc
#   钱七：77 分，等级 C
#   有效记录 4 条，平均分 79.0

# 问题不在「跑不通」，而在「改不动」：
#   - 「等级规则」写死在循环里，别处想复用只能复制粘贴；
#   - 「打印格式」和「统计逻辑」缠在一起，想换个输出格式必须动主逻辑；
#   - 想单独测试「等级判定」，得先准备好数据跑完整个流程。

# C++ 对比：
#     // 这就是 C++ 里常见的过程式 main()：读数据、算、打印一路写下来。
#     // C++ 尚且有编译器强制声明与定义分离，Python 没有任何强制，
#     // 所以「一个函数越写越长」在 Python 里更容易发生。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 2】拆出「工具区」：校验 / 计算 / 格式化 各司其职
# ------------------------------------------------------------------------------
# 工具函数（utility function）的特征：
#   1) 不依赖具体业务数据（参数传进来、结果返回出去），一个函数只做一件事，能单独验证；
#   2) 放在文件顶部的「工具区」，与「主流程」在物理上分开。
def parse_record(text):
    """校验 + 拆分：把 "张三:88" 解析成 (姓名, 分数)；非法输入返回 None。"""
    if ":" not in text:                     # 校验 1：格式
        return None
    name, score_text = text.split(":", 1)
    score_text = score_text.strip()         # 去空白（第 5 章）
    if not score_text.isdigit():            # 校验 2：必须是数字
        return None
    score = int(score_text)
    if score < 0 or score > 100:            # 校验 3：取值范围
        return None
    return name, score                      # 一次返回两个值（元组，第 9 章）


def score_level(score):
    """计算：分数 -> 等级。纯函数，同样的输入永远同样的输出。"""
    if score >= 90:
        return "A"
    if score >= 80:
        return "B"
    if score >= 60:
        return "C"
    return "D"


def average(values):
    """计算：平均值；空列表返回 0.0，边界情况在本函数内处理掉。"""
    if len(values) == 0:
        return 0.0
    return sum(values) / len(values)


def format_record(name, score, level):
    """格式化：把三样数据拼成一行展示文本。只负责「长什么样」。"""
    return "  " + name + "：" + str(score) + " 分，等级 " + level


# 每个工具函数都能单独调用、单独看懂：
print("parse_record('张三:88')  =", parse_record("张三:88"))       # ('张三', 88)
print("parse_record('赵六:abc') =", parse_record("赵六:abc"))      # None
print("score_level(85)          =", score_level(85))               # B
print("average([88, 59, 92])    =", round(average([88, 59, 92]), 1))   # 79.7
print("format_record(...)       =", format_record("张三", 88, "B"))

# C++ 对比：
#     // 对应 C++ 的「工具头文件」：utils.h 里放一堆纯函数，
#     // 声明与实现在同一文件（Python）或分开（C++）。
#     // Python 的这些函数天然是「模块级函数」，不需要 static / inline 之类的修饰，
#     // 想「只在本文件可见」就用下划线开头命名（如 _parse_record）。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 3】工具区的三条放置约定
# ------------------------------------------------------------------------------
#   1) 位置：放在文件顶部、主流程之前，读者一眼能看到「有哪些能力」；
#   2) 顺序：按使用顺序或按「校验 -> 计算 -> 格式化」排列，不按心情排列；
#   3) 命名：动宾结构（parse_record / score_level），内部辅助函数用 _ 开头。
#
# 为什么用 _ 开头？约定「模块内部用、不对外提供」；它不像 C++ 的 private 有强制力，
# 但所有 Python 程序员都遵守。
def _is_blank(text):
    """内部小工具：判断字符串是否为空或纯空白。下划线开头 = 模块私有。"""
    return text.strip() == ""


print("_is_blank('   ') =", _is_blank("   "))      # True
print("_is_blank('abc') =", _is_blank("abc"))      # False

# C++ 对比：
#     // C++ 用 static 函数或匿名 namespace 实现「文件内可见」；
#     // Python 的「_ 前缀」纯属约定，运行时仍可外部调用。
#     // 既然没有强制力，更要靠「工具区 + 命名」让边界清晰。

print("=" * 72)
print("13.6.2 组织业务逻辑")
print("=" * 72)

# ------------------------------------------------------------------------------
# 【知识点 4】改造前：主流程直接写成一长串步骤
# ------------------------------------------------------------------------------
# 这段代码把「取数据 -> 处理 -> 输出」全写在一起，一眼看不出有几个步骤。
def run_bad():
    raw = ["张三:88", "李四:59", "王五:92", "赵六:abc", "钱七:77"]
    scores = []
    for item in raw:
        record = parse_record(item)
        if record is None:
            print("  跳过非法记录：", item)
            continue
        scores.append(record[1])
    if len(scores) == 0:
        print("  没有有效记录")
        return
    for item in raw:
        record = parse_record(item)
        if record is not None:
            print(format_record(record[0], record[1], score_level(record[1])))
    print("  有效记录", len(scores), "条，平均分", round(average(scores), 1))


print("改造前（主流程一长串）：")
run_bad()
#   跳过非法记录： 赵六:abc
#   张三：88 分，等级 B
#   李四：59 分，等级 D
#   王五：92 分，等级 A
#   钱七：77 分，等级 C
#   有效记录 4 条，平均分 79.0

# 注意这里还有个隐藏问题：为了「先算完再打印」，居然把数据遍历了两遍。
# 原因正是「没有把步骤拆开」——只好靠重复劳动来凑顺序。

# C++ 对比：
#     // C++ 里同样常见「一个函数里写两遍 for」这种凑顺序的写法；
#     // 拆成「收集数据 -> 输出报告」两个函数后，两边都只遍历一次。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 5】改造后：主流程只做「编排」
# ------------------------------------------------------------------------------
# 编排层（orchestration）的职责：按顺序调用下层函数，自己不做具体计算。
def load_raw_records():
    """第 1 步：取数据。当前写死，第 14 章之后会换成读文件。"""
    return ["张三:88", "李四:59", "王五:92", "赵六:abc", "钱七:77"]


def collect_scores(raw):
    """第 2 步：校验并收集有效记录，返回 [(姓名, 分数), ...]。"""
    valid_records = []
    for item in raw:
        record = parse_record(item)
        if record is None:
            print("  跳过非法记录：", item)
            continue
        valid_records.append(record)
    return valid_records


def print_report(records):
    """第 3 步：输出报告。只关心「怎么展示」，不关心数据从哪来。"""
    if len(records) == 0:
        print("  没有有效记录")
        return
    for name, score in records:                    # 元组解包（第 9 章）
        print(format_record(name, score, score_level(score)))
    scores = [score for _, score in records]       # 推导式（第 8 章）
    print("  有效记录", len(scores), "条，平均分", round(average(scores), 1))


def main():
    """主流程：读起来就是四句话，没有一行在做计算。"""
    raw = load_raw_records()        # 1. 取数据
    if len(raw) == 0:               # 2. 校验（整体为空就直接收工）
        print("没有数据")
        return
    records = collect_scores(raw)   # 3. 处理
    print_report(records)           # 4. 输出


print("改造后（主流程只做编排）：")
main()
#   跳过非法记录： 赵六:abc
#   张三：88 分，等级 B
#   李四：59 分，等级 D
#   王五：92 分，等级 A
#   钱七：77 分，等级 C
#   有效记录 4 条，平均分 79.0

# 输出与改造前完全一致，但结构变了：
#   数据只遍历一遍；每个函数都能单独调用；主流程 4 行看完。

# C++ 对比：
#     // 这就是 C++ 项目里的「main.cpp 只负责调用，业务在 service.cpp」的分层；
#     // Python 用一个 main() 配合 if __name__ == "__main__": main() 来模拟入口。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 6】编排层的三条规矩
# ------------------------------------------------------------------------------
#   1) 只调用、不计算：出现「算平均值」「判等级」就说明该抽取到下层；
#   2) 步骤要有名字：load_ / collect_ / print_ 一眼能看出阶段；
#   3) 顺序即文档：从上到下的调用顺序，就是业务流程的顺序。
#
# 验证有没有做到：主流程里应该几乎看不到 + - * / 和 if 细节，只剩调用与提前返回。
print("主流程的自我检查：一行里是不是只有「函数调用」和「提前返回」？")

# C++ 对比：
#     // C++ 里 main() 通常也保持 5~15 行，把逻辑放进 service / handler；
#     // 两边判断标准相同：一眼能看清「做了哪几件事、顺序如何」。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 7】加需求时，两种结构的差别就显出来了
# ------------------------------------------------------------------------------
# 新需求：统计 A 级有几个人。
def count_level(records, level):
    """新增的小工具：统计某个等级的人数。"""
    count = 0
    for _, score in records:
        if score_level(score) == level:
            count += 1
    return count


def main_v2():
    raw = load_raw_records()
    records = collect_scores(raw)
    print_report(records)
    print("  A 级人数：", count_level(records, "A"))     # A 级人数： 1


print("扩展需求后（只加了一个函数 + 一行调用）：")
main_v2()
#   ...（同上 6 行）
#   A 级人数： 1

# 如果换成改造前的写法，就必须钻进那个大循环里改：
#   要么在循环里再加一个计数器（越加越乱），
#   要么再遍历一遍数据（重复劳动）。
# 结构好的代码，扩展方式是「加函数」，而不是「改函数」。

# C++ 对比：
#     // 同样的道理：新增统计逻辑应该新增一个函数，而不是往 main 里加变量。
#     // 语言无关的设计原则，Python 只是因为没有编译期检查，更需要靠结构自律。

print("=" * 72)
print("13.6.3 简单项目目录初步")
print("=" * 72)

# ------------------------------------------------------------------------------
# 【知识点 8】一个最小可用项目的目录树
# ------------------------------------------------------------------------------
# 下面用 print 画出目录结构（本节不创建真实目录 / 文件，那是第 14 章的事）。
print("""score_app/
├── main.py          程序入口：只做编排，调用下面的模块
├── utils.py         工具区：校验、计算、格式化等纯函数
├── config.py        配置区：常量（分数范围、等级阈值、输出格式）
└── data/            数据目录：只放数据文件，不是模块
    ├── scores.txt   原始成绩数据（第 14 章才会真正读取）
    └── README.txt   数据说明：字段含义、更新日期
""")

# 三句话总结目录设计的思路：
#   1) 按「职责」分文件，不按「行数」分；
#   2) 每个文件都能用一句话说清它负责什么；
#   3) 数据（data/）与代码（*.py）分开，改数据不用碰代码。

# C++ 对比：
#     // C++ 项目通常是 include/ + src/ + data/，并且还需要 CMakeLists.txt；
#     // Python 项目没有构建脚本这一层，目录结构本身就是「工程结构」，
#     // 所以目录命名与划分在 Python 里更重要。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 9】每个文件的职责与「谁能 import 谁」
# ------------------------------------------------------------------------------
# config.py   ：只放常量，不 import 本项目任何模块   —— 最底层，谁都能依赖它
# utils.py    ：import config（用到阈值 / 范围）      —— 中间层
# main.py     ：import utils、import config           —— 最上层，只被别人运行
# data/       ：不是 Python 模块，不会被 import，只能被「读取」
# 依赖方向必须单向：main -> utils -> config
#
# 把这些常量从函数里搬到 config 的收益：改阈值只改一处，不用满项目搜 90 / 60。
MIN_SCORE = 0
MAX_SCORE = 100
LEVEL_A = 90
LEVEL_B = 80
LEVEL_C = 60


def score_level_v2(score):
    """用「配置常量」代替魔法数字（真实项目里这些常量应放在 config.py）。"""
    if score >= LEVEL_A:
        return "A"
    if score >= LEVEL_B:
        return "B"
    if score >= LEVEL_C:
        return "C"
    return "D"


print("用常量判等级：", [score_level_v2(s) for s in [95, 85, 70, 30]])   # ['A', 'B', 'C', 'D']
print("分数范围常量：", MIN_SCORE, "~", MAX_SCORE)

# C++ 对比：
#     // C++ 里对应「config.h 里 constexpr」或编译期常量 / 配置文件；
#     // Python 的模块级变量就是全局常量（约定全大写），没有 const 强制力，
#     // 靠「命名全大写 + 约定不改」来保证。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 10】循环导入：为什么会发生，怎么避免
# ------------------------------------------------------------------------------
# 如果 utils.py 里写了 import main，而 main.py 里又写了 import utils，
# 就形成环：main -> utils -> main。
# Python 不会在语法上禁止，但执行时会拿到「只初始化了一半」的模块，典型报错：
#     AttributeError: partially initialized module 'main' has no attribute 'xxx'
#     (most likely due to a circular import)
#
# 避免的三条思路：
#   1) 分层单向依赖：main -> utils -> config，下层永远不 import 上层；
#   2) 把两边都要用的东西抽到第三个模块（如 config.py 或 common.py）；
#   3) 把 import 语句移到函数内部（临时办法，能跑但会失去「依赖一眼可见」的好处）。
print("循环导入的判断：把 import 关系画成箭头，如果出现环，就一定有设计问题")

# C++ 对比：
#     // C++ 用「前向声明 + 头文件保护」解决循环 #include，
#     // 但循环依赖本身仍然是设计问题，只是编译器帮你挡住了「重复包含」。
#     // Python 的 import 是运行期行为，所以环会变成「半初始化模块」这种更难懂的报错。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 11】再往上一步：目录 + __init__.py = 包（先知道有这回事）
# ------------------------------------------------------------------------------
# 当 utils.py 长到上千行、功能明显分成几块时，可以把它变成目录（包）：
#     score_app/
#     ├── main.py
#     └── utils/
#         ├── __init__.py      标识「这是一个包」
#         ├── parse.py         解析相关
#         └── report.py        输出相关
# 使用方式：
#     from utils.parse import parse_record
#     from utils.report import format_record
#
# 本节不实际建包（避免额外文件），只需要记住：
#     单个 .py 文件  = 模块
#     含 __init__.py 的目录 = 包，包里的模块可以再分层
print("模块 -> 包：单文件装不下时，把文件变成目录，用 __init__.py 标识")

# C++ 对比：
#     // 对应 C++ 的 namespace 嵌套（utils::parse::parse_record）与子目录组织；
#     // Python 的层级来自「目录结构」，C++ 的层级来自「namespace 声明」，
#     // 前者更直观，后者更灵活（同一命名空间可跨文件）。

print("=" * 72)
print("本节小结")
print("=" * 72)
print("1. 一个函数塞进「校验 + 计算 + 打印」就一定会「跑得通但改不动」，先按职责拆开；")
print("2. 工具函数放文件顶部「工具区」：不依赖业务数据、一个函数一件事、能单独调用验证；")
print("3. 工具函数命名用动宾结构（parse_record / score_level），模块内部辅助函数用 _ 开头；")
print("4. 主流程只做编排：load_（取数据）-> collect_（处理）-> print_（输出），自己不做计算；")
print("5. 编排层的三条规矩：只调用不计算、步骤要有名字、调用顺序就是业务流程顺序；")
print("6. 加需求时，好的结构是「加一个函数 + 加一行调用」，坏的结构是「钻进大循环里改」；")
print("7. 最小项目结构：main.py（入口）/ utils.py（工具）/ config.py（常量）/ data/（数据），依赖单向 main -> utils -> config；")
print("8. 循环导入（A import B 且 B import A）会得到「半初始化模块」报错，靠分层单向依赖或抽公共模块解决。")
