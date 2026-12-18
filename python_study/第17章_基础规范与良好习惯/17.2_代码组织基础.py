# -*- coding: utf-8 -*-
"""
================================================================================
第 17 章 基础规范与良好习惯
17.2 代码组织基础
================================================================================
本节包含：
    17.2.1 主流程与辅助函数分离
    17.2.2 模块职责划分
    17.2.3 避免重复代码

语法边界说明：
    本章是总结章，允许使用第 3~16 章的全部语法（函数、类、模块、异常、文件）。
    本节会用到：函数定义与默认参数、字典与列表、try/except、import 与
    if __name__ == "__main__"（第 13 章）、round / sum / len 等内置函数。
    为了不产生额外文件，本节不真的创建 utils.py / config.py / main.py，
    模块职责部分用「目录树 + 职责表 + 单向依赖图」的方式说明，
    循环导入的反例代码写在注释里（标注「不运行」），
    只把「函数内延迟 import」做成可运行的小例子。
    本节不使用测试框架、不使用装饰器（@classmethod / @staticmethod 除外）、
    不引入任何第三方库。
================================================================================
"""

print("=" * 72)
print("17.2.1 主流程与辅助函数分离")
print("=" * 72)

# ------------------------------------------------------------------------------
# 【知识点 1】反例：一条流水线从上写到下（改造前）
# ------------------------------------------------------------------------------
# 需求：给三个班做成绩报表（人数、平均分、及格率）。
# 这段代码能跑，但每条班级的统计逻辑都被抄了一遍。
class_a = [88, 59, 92, 47, 76, 100, 65]
class_b = [70, 71, 68, 90, 55]
class_c = [40, 45, 50]

# 班级 A
total_a, passed_a = 0, 0
for score in class_a:
    total_a += score
    if score >= 60:
        passed_a += 1
print("班级 A：人数", len(class_a),
      "平均分", round(total_a / len(class_a), 1),
      "及格率", round(passed_a / len(class_a) * 100, 1), "%")

# 班级 B
total_b, passed_b = 0, 0
for score in class_b:
    total_b += score
    if score >= 60:
        passed_b += 1
print("班级 B：人数", len(class_b),
      "平均分", round(total_b / len(class_b), 1),
      "及格率", round(passed_b / len(class_b) * 100, 1), "%")

# 班级 C 一模一样，只是变量名换了后缀……
# （为了不让本节太长，这里省略第三份，后面在知识点 3 里由函数统一处理）

# 这段代码的四个症状：
#   1) 三段逻辑相同，只是变量名不同 -> 改规则时要改三处（17.2.3 的重复代码）；
#   2) 平均分、及格率的算法被"埋"在打印语句里，无法单独复用、单独验证；
#   3) "读数据、算指标、拼文字、打印"四件事挤在一起，加个"最高分"要改三处。

# C++ 对比：
#     // C++ 里同样的流程通常会写成几个函数，因为 main 里堆几十行很难维护：
#     //   double average(const std::vector<int>& v);
#     //   double pass_rate(const std::vector<int>& v, int line = 60);
#     // 差异：C++ 需要先声明再使用（头文件），写函数有"额外成本"，
#     //       所以有教材倾向把逻辑全塞进 main；Python 定义函数几乎零成本。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 2】正例：把细节抽成函数，主流程只做编排
# ------------------------------------------------------------------------------
PASS_LINE = 60          # 及格线：抽成常量，别散落在判断里


def average(scores):
    """计算平均分：空列表返回 0.0，边界情况也由本函数负责。"""
    if len(scores) == 0:
        return 0.0
    return sum(scores) / len(scores)


def pass_rate(scores, line=PASS_LINE):
    """计算及格率：返回 0~100 的百分数（保留一位小数）。"""
    if len(scores) == 0:
        return 0.0
    passed = 0
    for score in scores:
        if score >= line:
            passed += 1
    return round(passed / len(scores) * 100, 1)


def format_report(name, scores):
    """把一组分数格式化成一行报表文字：只负责"怎么说"。"""
    return (name + "：人数 " + str(len(scores))
            + " 平均分 " + str(round(average(scores), 1))
            + " 及格率 " + str(pass_rate(scores)) + "%")


def main():
    """主流程只做编排：读数据 -> 逐个生成报表。"""
    classes = {"A": class_a, "B": class_b, "C": class_c}
    for name in classes:
        print(format_report("班级 " + name, classes[name]))


main()
# 班级 A：人数 7 平均分 75.3 及格率 71.4%
# 班级 B：人数 5 平均分 70.8 及格率 80.0%
# 班级 C：人数 3 平均分 45.0 及格率 0.0%

# 现在每个函数都能单独调用、单独验证：
print("平均分单独用：", round(average([60, 70, 80]), 1))          # 70.0
print("及格率单独用：", pass_rate([50, 60, 90]))                  # 66.7
print("空列表安全：", average([]), pass_rate([]))                 # 0.0 0.0

# C++ 对比：
#     // C++ 的同一个流程会被拆到 .h/.cpp 里，main 里只剩调用：
#     //   int main() { for (auto& c : classes) std::cout << format_report(c) << "\n"; }
#     // 差异：Python 没有声明与实现分离，函数就写在同一文件里，
#     //       所以"函数顺序"有讲究：先定义的工具函数放上面，main 放最下面。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 3】怎么判断"主流程做到了只做编排"
# ------------------------------------------------------------------------------
# 一个可执行的检查：**主流程里每一行都应该是一个动词**。
#   差的 main：出现了 for 里套 if、出现了 +=、出现了 round(...)
#   好的 main：只有"取数据 / 调函数 / 打印"三类动作。
# 另一个检查：把 main() 用一句话念出来，句子里不该出现"并且"；
# format_report 内部虽调了两次计算，但对调用者仍是"一行报表"这一个概念。

def expand_report(name, scores):
    """加需求：报表里再加"最高分"。只改这一个函数就够。"""
    return format_report(name, scores) + " 最高分 " + str(max(scores))


print(expand_report("班级 A", class_a))
# 班级 A：人数 7 平均分 75.3 及格率 71.4% 最高分 100

# 对比流水账版本：这个需求要改三处，而且很可能改漏一处——结构决定改造成本。

# C++ 对比：
#     // C++ 里同样可以写 format_report 再包一层 expand_report，
#     // 但要改两处：头文件加声明、实现文件加定义。
#     // Python 只改一处（函数定义），调用方无感——这是动态语言的便利，
#     // 代价是没有编译器帮你检查调用处是否都改对了。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 4】辅助函数的三条放置约定
# ------------------------------------------------------------------------------
#   1) 顺序：常量 -> 工具函数 -> 业务函数 -> main()；调用者写在被调用者下面；
#   2) 命名：工具函数用动词（average / format_report），不要用 util1 / helper2；
#   3) 依赖：工具函数不读全局变量、不打印，只靠参数进、返回值出。
# 第 3 条最重要：函数一旦 print，调用者只能"看到"输出，无法复用也无法单独验证。


def average_pure(scores):
    """纯函数：只依赖参数，只通过 return 交付结果。"""
    return 0.0 if len(scores) == 0 else sum(scores) / len(scores)


def average_print(scores):
    """脏函数：只打印、不返回值，调用者拿不到结果，也不能再参与计算。"""
    print("  平均分是", round(average_pure(scores), 1))


value = average_pure([60, 80])
average_print([60, 80])                 # 只能看到输出
print("纯函数能参与后续计算：", round(value * 2, 1))     # 140.0

# C++ 对比：
#     // C++ 里"函数只返回值、不打印"几乎是默认习惯（cout 只出现在 UI 层），
#     // 因为返回值可以被单元测试断言。Python 脚本里常见 print 满天飞，
#     // 这是"脚本思维"和"工程思维"最常见的分界线。

print("=" * 72)
print("17.2.2 模块职责划分")
print("=" * 72)

# ------------------------------------------------------------------------------
# 【知识点 5】utils / config / main / data 各管什么
# ------------------------------------------------------------------------------
# 一个能长期维护的小项目，通常只需要四个角色：
print("""最小项目结构：
    score_app/
    ├── config.py    配置区：常量（及格线、等级阈值、输出格式），不含逻辑
    ├── utils.py     工具区：校验、计算、格式化等纯函数，不依赖业务
    ├── data.py      数据区：读数据、清洗数据，只和"数据源"打交道
    └── main.py      入口区：解析参数、调用上面三者、打印结果
""")

# 每个模块的判断标准（一句话）：
#     config.py：改了要重启才生效的"数字和字符串"，都放这里；
#     utils.py ：和业务无关、换个项目也能用的函数，放这里；
#     data.py  ：知道"数据从哪来"的唯一地方（文件/数据库/接口）；
#     main.py  ：知道"程序怎么跑起来"的唯一地方。

# 一个反例（常见）：把常量、工具函数、业务逻辑、print 全塞进 main.py，
# 结果 main.py 变成 800 行，谁都不敢改。

# C++ 对比：
#     // C++ 项目的骨架几乎一样，只是名字不同：
#     //   config.h（常量与编译选项）  utils.h/.cpp  data_loader.h/.cpp  main.cpp
#     // 差异：C++ 的数据区常常是一个 class（DataLoader），Python 小项目用模块级函数就够；
#     //       C++ 有链接期检查"谁依赖谁"，Python 的 import 错误只在运行时才暴露。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 6】一个模块只做一类事，并且依赖方向只能单向
# ------------------------------------------------------------------------------
# 单向依赖图（箭头表示 "A import B"，即 A 依赖 B）：
#
#     main.py  ──>  data.py  ──>  utils.py  ──>  config.py
#         └───────────────────────────┘
#
# 规矩：
#     · config.py 不 import 本项目任何模块（最底层）；
#     · utils.py 只 import config；
#     · data.py 可以 import utils / config；
#     · main.py 可以 import 全部；
#     · 绝不允许"下层反过来 import 上层"——这就是循环导入的根源。

# 可运行的例子：把"配置"和"工具"分层，config 里只有常量。
CONFIG_SCORE = {"pass_line": 60, "full_mark": 100}


def score_level(score):
    """utils 层：只读配置、只做计算，不关心数据从哪来。"""
    pass_line = CONFIG_SCORE["pass_line"]
    if score >= CONFIG_SCORE["full_mark"]:
        return "满分"
    if score >= pass_line:
        return "及格"
    return "不及格"


print("score_level(100) =", score_level(100))      # 满分
print("score_level(75)  =", score_level(75))       # 及格
print("score_level(50)  =", score_level(50))       # 不及格

# 如果反过来让 config.py 去 import utils.py（比如配置里要"校验及格线"），
# 依赖就成了双向的，循环导入随时可能爆。

# C++ 对比：
#     // C++ 用"前向声明 + 头文件包含"表达依赖，方向错了常常是链接错误或编译错误，
#     // 而且循环 include 会触发 #include guard 保护（结果是某个类不完整）。
#     // Python 的循环 import 通常表现为 ImportError: partially initialized module，
#     // 或者更糟——不报错但拿到的是"半个模块"，运行到某行才炸。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 7】循环导入的成因与三种规避办法
# ------------------------------------------------------------------------------
# 成因：a.py 顶部 import b，b.py 顶部又 import a，两者在"模块还没执行完"时互相要对方的东西。
# 反例（不运行，需要真的建两个文件）：
#     # a.py                        # b.py
#     import b                      import a          # 循环！
#     def foo(): return b.bar()     def bar(): return a.foo()
# 报错长这样：ImportError: cannot import name 'foo' from partially initialized module 'a'
#
# 三种规避办法：
#     1) 【首选】提取公共模块：把双方都要的东西挪到 c.py，让 a、b 都 import c；
#     2) 延迟导入：把 import 从文件顶部挪进函数内部，调用时才执行；
#     3) 只 import 模块，不 from 模块 import 名字（留到调用时再取属性）。
# 办法 2 的可运行演示（用标准库 math 模拟"用到时才导入"）：


def circle_area(radius):
    """把 import 放到函数里：只有真正调用时才加载 math。"""
    import math                 # 延迟导入：局部作用域，函数结束就释放名字
    return round(math.pi * radius * radius, 2)


print("circle_area(1.0) =", circle_area(1.0))       # 3.14
print("circle_area(2.0) =", circle_area(2.0))       # 12.57

# 注意：延迟导入是"止血"，不是"治本"。模块职责划分清楚了，
# 绝大多数循环导入会自然消失；靠延迟导入硬撑，说明分层本身有问题。

# C++ 对比：
#     // C++ 没有"导入时才执行"的概念，#include 是文本替换，由 #include guard 防重复。
#     // 循环依赖通常用"前向声明 + 指针/引用"或"拆出公共头文件"解决，
#     // 思路与 Python 的办法 1 完全一致：把共享部分下沉成独立单元。

print("=" * 72)
print("17.2.3 避免重复代码")
print("=" * 72)

# ------------------------------------------------------------------------------
# 【知识点 8】反例：同一段逻辑抄三份，改一处漏两处
# ------------------------------------------------------------------------------
# 需求：三种商品都按"满 300 打 9 折"算实付价。
# 第一版（复制粘贴）：
price_pen = 320
pay_pen = price_pen * 0.9 if price_pen >= 300 else price_pen

price_book = 350
pay_book = price_book * 0.9 if price_book >= 300 else price_book

price_cup = 280
pay_cup = price_cup * 0.9 if price_cup >= 300 else price_cup

print("钢笔：", pay_pen)      # 288.0
print("图书：", pay_book)     # 315.0
print("水杯：", pay_cup)      # 280

# 现在产品经理说："满 300 改成满 200，折扣改成 8.5 折。"
# 复制粘贴版只改了钢笔那一行：
price_pen = 320
pay_pen = price_pen * 0.85 if price_pen >= 200 else price_pen
print("改完钢笔：", pay_pen)      # 272.0
print("图书还是旧规则：", pay_book)    # 315.0
print("水杯还是旧规则：", pay_cup)     # 280
print("三种商品规则不一致 -> 典型的「改一处漏两处」")
# 272.0 / 315.0 / 280：三个数字看起来都正常，错误藏在"规则"里，很难被发现。

# C++ 对比：
#     // C++ 复制粘贴同样危险，但至少编译期能发现"变量名拼错"；
#     // 这里的问题不是语法错误，而是"业务规则不一致"，任何语言都只能靠重构避免。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 9】三次法则：写第三遍时就必须抽函数
# ------------------------------------------------------------------------------
# 「三次法则」（Rule of Three）：同样的逻辑第一次可以抄，第二次可以忍，
# 第三次出现时就必须抽成函数。理由：
#     · 抽得太早，可能抽象错（见知识点 10）；
#     · 抽得太晚，改一处漏两处的概率随副本数量线性上升。
#
# 抽的时候做两件事：**抽公共函数 + 参数化差异**。
DISCOUNT_THRESHOLD = 300
DISCOUNT_RATE = 0.9


def apply_discount(price, threshold=DISCOUNT_THRESHOLD, rate=DISCOUNT_RATE):
    """公共逻辑只写一遍；差异（阈值、折扣率）通过参数表达。"""
    if price >= threshold:
        return round(price * rate, 2)
    return round(price, 2)


prices = {"钢笔": 320, "图书": 350, "水杯": 280}
for name, price in prices.items():
    print(name, "原价", price, "实付", apply_discount(price))
# 钢笔 原价 320 实付 288.0
# 图书 原价 350 实付 315.0
# 水杯 原价 280 实付 280

# 改规则时只改一处（常量或函数默认值）：
print("促销规则：", apply_discount(320, threshold=200, rate=0.85))     # 272.0
print("会员额外折扣：", apply_discount(320, rate=0.8))                  # 256.0

# 判断"该不该抽"的辅助信号：同一段代码里出现了两条以上相同的语句，
# 而且这些语句**会一起变化**，那就是重复代码；
# 如果只是长得像但将来各自独立演化，硬抽反而会制造耦合。

# C++ 对比：
#     // C++ 里通常单独立即抽函数（因为内联优化让性能顾虑较小），
#     // 并且常用函数模板 + 默认参数表达差异，思路一致：
#     //   double apply_discount(double price, double threshold = 300, double rate = 0.9);
#     // 差异：C++ 的默认参数写在头文件里，改默认值要重新编译所有调用方；
#     //       Python 的默认参数在函数定义时求值一次（可变默认值是个坑，见第 13 章）。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 10】过度抽象：一个函数塞六个开关参数
# ------------------------------------------------------------------------------
# 抽函数抽过头的典型症状：参数列表变成"功能开关清单"。
def render_report(records, mode="text", with_header=True, upper=False,
                  sep=",", limit=None, sort_key=None):
    """反例：7 个参数，其中 5 个是布尔/模式开关——调用处必须背文档。"""
    rows = list(records)
    if sort_key is not None:
        rows.sort(key=sort_key)
    if limit is not None:
        rows = rows[:limit]
    lines = []
    if with_header:
        lines.append("名称" + sep + "分数")
    for name, score in rows:
        line = name + sep + str(score)
        lines.append(line.upper() if upper else line)
    if mode == "text":
        return "\n".join(lines)
    return lines


data = [("张三", 88), ("李四", 59)]
print(render_report(data))
# 名称,分数
# 张三,88
# 李四,59
print(render_report(data, upper=True, limit=1))
# 名称,分数
# 张三,88

# 问题：调用处 `render_report(data, "csv", False, True, ";", 10, key)` 里出现
# 一串"看不懂的 True/False"，读者必须回去数位置——这叫"抽象泄漏"。
# 更好的做法：拆成两个小函数，各自把参数固化。


def render_text(records):
    return "\n".join(name + "," + str(score) for name, score in records)


def render_csv(records):
    return "\n".join(name + ";" + str(score) for name, score in records)


print(render_text(data))
# 张三,88
# 李四,59
print(render_csv(data))
# 张三;88
# 李四;59

# 判断标准：**抽象应该减少调用方的知识，而不是增加**。
# 如果为了复用 3 行代码，引入了 5 个没人记得住的开关，那不如各写一份。

# C++ 对比：
#     // C++ 里的对应症状是"布尔参数函数"：
#     //   void save(const Data& d, bool binary, bool append, bool compress);
#     // 调用处 save(d, true, false, true) 完全不可读，
#     // 现代 C++ 用强类型枚举（enum class）代替布尔开关，Python 则倾向直接拆函数。

print("=" * 72)
print("本节小结")
print("=" * 72)
print("1. 主流程只做编排：一行一个动词，细节全部下沉成函数，main() 念出来不该有「并且」；")
print("2. 辅助函数要纯：参数进、返回值出，不打印、不读全局变量，才能单独复用与验证；")
print("3. 模块按角色分工：config（常量）/ utils（纯函数）/ data（数据来源）/ main（入口）；")
print("4. 依赖只能单向：config <- utils <- data <- main，下层反过来 import 上层就是循环导入；")
print("5. 循环导入三种解法：提取公共模块（首选）、函数内延迟导入、只 import 模块不 import 名字；")
print("6. 重复代码用「三次法则」判断：第三次出现就抽函数，并把差异参数化；")
print("7. 过度抽象同样是坏味道：抽象应减少调用方要记住的东西，而不是加一堆开关参数；")
print("8. 结构决定改造成本：函数化之后加「最高分」只需改一处，流水账版本要改三处且容易漏。")
