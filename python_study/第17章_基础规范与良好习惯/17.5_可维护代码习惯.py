# -*- coding: utf-8 -*-
"""
================================================================================
第 17 章 基础规范与良好习惯
17.5 可维护代码习惯
================================================================================
本节包含：
    17.5.1 函数短小清晰
    17.5.2 数据结构合理
    17.5.3 错误信息友好明确
    提交代码前的自查清单（本节末尾，用 print 逐条输出）

语法边界说明：
    本章是总结章，允许使用第 3~16 章的全部语法（函数、类、模块、异常、文件）。
    本节会用到：函数与默认参数、global 语句、字典/列表/元组/集合、try/except、
    字符串方法；不引入 collections.namedtuple 等进阶容器，只用四种内置容器。
    本节不使用测试框架、不使用装饰器（@classmethod / @staticmethod 除外）、
    不引入任何第三方库。
================================================================================
"""

print("=" * 72)
print("17.5.1 函数短小清晰")
print("=" * 72)

# ------------------------------------------------------------------------------
# 【知识点 1】函数长度：一屏放不下就该拆
# ------------------------------------------------------------------------------
# 经验值：**一个函数 30~40 行以内**（大约一屏），缩进不超过 3 层。
# 下面这个反例把「读数据、清洗、计算、格式化、打印」全塞进一个函数。
def report_bad():
    raw = ["张三:88", "李四:缺考", "王五:59", "赵六:100"]      # 1 读
    students = []
    for item in raw:                                            # 2 清洗
        parts = item.split(":")
        name = parts[0]
        text = parts[1]
        if text.isdigit():
            score = int(text)
        else:
            score = 0
        students.append((name, score))
    total = 0                                                   # 3 计算
    count = 0
    for name, score in students:
        if score >= 60:
            total += score
            count += 1
    if count == 0:
        average = 0.0
    else:
        average = total / count
    line = "及格人数：" + str(count) + " 平均分：" + str(round(average, 1))   # 4 格式化
    print(line)                                                 # 5 打印
    print("明细：" + str(students))


report_bad()
# 及格人数：2 平均分：94.0
# 明细：[('张三', 88), ('李四', 0), ('王五', 59), ('赵六', 100)]

# 函数长的四个信号（和 13.3 的判据一致）：
#   1) 需要用 `# 1 读` 这种注释"分节"——注释在喊"这里该拆函数"；
#   2) 局部变量超过 7 个、一屏看不完，读者要不停回查；
#   3) 想单独验证"平均分"这段，只能把整个函数跑一遍。

# C++ 对比：
#     // C++ 里长函数更常见，因为每拆一个函数都要动头文件：
#     //   void report();                          // report.h
#     //   void report() { ... 50 行 ... }         // report.cpp
#     // 差异：C++ 写函数有"声明成本"，Python 定义函数几乎零成本，
#     //       但正因如此，Python 更容易随手堆出一个 300 行的函数。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 2】拆法：每个函数一句话能说清，参数不超过 3~4 个
# ------------------------------------------------------------------------------
def parse_records(raw):
    """读数据 + 清洗：把 "姓名:分数" 转成 (姓名, 分数) 列表。"""
    records = []
    for item in raw:
        name, text = item.split(":")
        records.append((name, int(text) if text.isdigit() else 0))
    return records


def average_of_passed(records, pass_line=60):
    """计算：及格者平均分，没有及格者返回 0.0。"""
    passed = [score for name, score in records if score >= pass_line]
    if len(passed) == 0:
        return 0.0
    return sum(passed) / len(passed)


def format_summary(records, pass_line=60):
    """格式化：只负责把结果变成一行文字。"""
    count = len([s for name, s in records if s >= pass_line])
    return ("及格人数：" + str(count)
            + " 平均分：" + str(round(average_of_passed(records, pass_line), 1)))


def report():
    """主流程：读 -> 算 -> 说，三行编排。"""
    records = parse_records(["张三:88", "李四:缺考", "王五:59", "赵六:100"])
    print(format_summary(records))
    print("明细：" + str(records))


report()
# 及格人数：2 平均分：94.0
# 明细：[('张三', 88), ('李四', 0), ('王五', 59), ('赵六', 100)]

print("拆分后每个函数都能单独验证：")
print("  average_of_passed 结果：", average_of_passed([("张三", 88), ("王五", 59)]))
#   average_of_passed 结果： 88.0

# 参数数量的建议：**不超过 3~4 个**。超过时通常有两种解法：
#     1) 参数本身是一组相关数据 -> 打包成字典/元组一起传；
#     2) 函数在做多件事 -> 拆成多个函数（更常见）。
# 反例（不运行）：6 个参数的函数，调用处必须数位置——
#     make_tag_bad("stu-", "张三", 88, "B", "", True)    # 第三个 True 是啥？
def make_tag(name, score, level):
    """3 个参数：其余细节固化在函数内部。"""
    return "stu-" + name + "-" + str(score) + "-" + level


print("make_tag('张三', 88, 'B') =", make_tag("张三", 88, "B"))    # stu-张三-88-B

# C++ 对比：
#     // C++ 里参数过多常改用结构体打包：
#     //   struct TagOptions { std::string prefix, suffix; bool upper; };
#     //   std::string make_tag(const std::string& name, int score, const TagOptions& opt);
#     // 差异：C++ 有编译期检查，参数顺序写反往往类型不匹配会报错；
#     //       Python 参数都是"位置"，顺序错了不报错、只是结果奇怪，所以更要少参数。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 3】用返回值交付结果，不要偷偷改全局变量
# ------------------------------------------------------------------------------
# 反例：函数通过 global 修改外部变量——调用者看不出"哪里被改了"。
total_bad = 0


def add_to_total_bad(value):
    """反例：改全局变量，副作用隐藏在函数体里。"""
    global total_bad
    total_bad += value


add_to_total_bad(10)
add_to_total_bad(20)
print("改全局的结果：", total_bad)          # 30
# 问题：读代码只看得到"调了两次函数"，完全看不出 total_bad 会变。

# 正例：参数进、返回值出，同样的数据可以随意重算，不依赖调用顺序。
def add(total, value):
    return total + value


result = add(0, 10)
result = add(result, 20)
print("用返回值的结果：", result)           # 30

# 什么时候可以改全局/外部状态？
#     · 明确的"容器型"操作，如向列表里 append（调用处一眼能看出会被改）；
#     · 有明确命名的状态对象（第 16 章的类属性）；
#     · 其余情况一律优先 return。

# C++ 对比：
#     // C++ 里对应的是"输出参数"和"全局变量"：
#     //   void add_to_total(int v) { ::total += v; }      // 同样难追踪
#     //   int add(int total, int v) { return total + v; } // 同样更好
#     // 差异：C++ 还能用 const 修饰参数、用引用表达"会被改"；
#     //       Python 没有 const，所以"返回值交付"是唯一可靠的表达方式。

print("=" * 72)
print("17.5.2 数据结构合理")
print("=" * 72)

# ------------------------------------------------------------------------------
# 【知识点 4】用字典列表替代「一长串平行列表」
# ------------------------------------------------------------------------------
# 反例：名字和分数各存一个列表，靠"下标对齐"维持关系。
names = ["张三", "李四", "王五"]
scores = [88, 59, 92]
names.remove("李四")                 # 只删了名字，忘了删分数
print("名字：", names)               # ['张三', '王五']
print("分数：", scores)              # [88, 59, 92]
print("长度一致吗？", len(names) == len(scores))     # False
for i in range(len(names)):
    print("  ", names[i], "->", scores[i])
#   张三 -> 88
#   王五 -> 59          ← 王五的分数显示成了李四的 59

# 问题根源：**关系靠"下标相同"这个隐含约定维持**，任何一次增删都要同步改两个列表。

# 正例：一条记录就是一个字典，关系写在数据里，增删都是原子的。
students = [
    {"name": "张三", "score": 88},
    {"name": "李四", "score": 59},
    {"name": "王五", "score": 92},
]
students = [s for s in students if s["name"] != "李四"]
for student in students:
    print("  ", student["name"], "->", student["score"])
#   张三 -> 88
#   王五 -> 92

print("记录条数：", len(students))          # 2

# C++ 对比：
#     // C++ 里对应的正例是结构体数组，而不是两个并行数组：
#     //   struct Student { std::string name; int score; };
#     //   std::vector<Student> students;
#     // 差异：C++ 的 struct 是编译期固定字段，Python 的 dict 是运行期可增删；
#     //       两者都比"平行数组"安全，因为字段和值绑在一起。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 5】用元组表达「固定结构」：位置本身有含义
# ------------------------------------------------------------------------------
# 当一组值的**个数与顺序固定不变**时，元组比字典更轻、更快、更能表达"这是个整体"。
point = (10, 20)                      # 坐标：x, y
rgb = (255, 128, 0)                   # 颜色：r, g, b
range_pair = (1, 100)                 # 区间：起点, 终点

x, y = point                          # 解包：位置含义写在变量名上
r, g, b = rgb
low, high = range_pair
print("x =", x, " y =", y)             # x = 10  y = 20
print("r =", r, " g =", g, " b =", b)  # r = 255  g = 128  b = 0
print("区间：", low, "~", high)         # 区间： 1 ~ 100

# 元组的另一个好处：不可变、可哈希，能当字典的键（列表不行）。
print("(1, 1) 在不在这个字典里：", (1, 1) in {(0, 0): 0, (1, 1): 2})     # True

# 判断标准：
#     结构固定、字段少、主要靠位置区分 -> 元组（坐标、区间、一行记录）
#     字段多、需要按名字取、会增删  -> 字典
#     别用元组存"5 个以上、含义各不相同"的字段，那时下标 t[3] 谁也看不懂。

# C++ 对比：
#     // std::tuple<int, int> point{10, 20};  std::get<0>(point);
#     // 差异：C++ 靠下标模板取字段，std::pair 还是 first/second 这种没信息的名字；
#     //       Python 的 x, y = point 把含义写在变量名上，可读性更好。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 6】用集合表达「不重复的集合」，成员判断更快
# ------------------------------------------------------------------------------
visited = ["首页", "详情页", "首页", "购物车", "详情页"]
print("访问记录（有序、可重复）：", visited)          # ['首页', '详情页', '首页', '购物车', '详情页']
print("去重后（集合）：", sorted(set(visited)))        # ['详情页', '购物车', '首页']
print("独立页面数：", len(set(visited)))               # 3

# 典型用途 1：判断"是否访问过"——用 in 检查集合，比遍历列表快得多
print("访问过详情页吗？", "详情页" in set(visited))        # True

# 典型用途 2：求交集 / 差集（比双重循环清晰得多）
today = {"张三", "李四", "王五"}
yesterday = {"李四", "王五", "赵六"}
print("两天都来的：", sorted(today & yesterday))       # ['李四', '王五']
print("只在今天来的：", sorted(today - yesterday))      # ['张三']
print("来过的所有人：", sorted(today | yesterday))      # ['张三', '李四', '王五', '赵六']

# 四种内置容器的选型对照：
print("""容器选型对照：
    list  ：有序、可改、允许重复     -> 一堆同类数据（成绩列表、日志行）
    tuple ：有序、不可改、可哈希     -> 固定结构（坐标、RGB、区间）
    dict  ：键 -> 值、查找快         -> 按名字查（学生表、配置项）
    set   ：无序、不重复、成员快     -> 去重、是否存在、交并差
""")

# C++ 对比：
#     // C++ 里分别对应 std::vector / std::tuple / std::map / std::set：
#     //   std::set<std::string> seen;
#     //   seen.insert("首页");
#     // 差异：C++ 的 set 是"有序"的（红黑树），Python 的 set 是哈希表（无序但更快）；
#     //       C++ 有 unordered_set 才对标 Python 的 set。
#     // 另外 Python 的 dict 从 3.7 起保证插入顺序，C++ 的 unordered_map 不保证。

print("=" * 72)
print("17.5.3 错误信息友好明确")
print("=" * 72)

# ------------------------------------------------------------------------------
# 【知识点 7】错误信息三段式：做了什么、期望什么、实际什么
# ------------------------------------------------------------------------------
# 反例：只说"错误"两个字，等于什么都没说。
def parse_score_bad(text):
    if not text.isdigit():
        raise ValueError("错误")
    return int(text)


try:
    parse_score_bad("缺考")
except ValueError as error:
    print("反例的信息：", error)          # 反例的信息： 错误
# 看到"错误"，用户不知道该怎么办，开发者不知道该查哪里。

# 正例：三段式——【做了什么】+【期望什么】+【实际什么】
def parse_score(text):
    if not text.isdigit():
        raise ValueError("解析分数失败：期望 0~150 的纯数字，实际收到 "
                         + repr(text))
    score = int(text)
    if not 0 <= score <= 150:
        raise ValueError("解析分数失败：期望 0~150 的纯数字，实际收到 "
                         + str(score))
    return score


for raw in ["88", "缺考", "999"]:
    try:
        print("parse_score(", raw, ") =", parse_score(raw))
    except ValueError as error:
        print("parse_score(", raw, ") 失败：", error)
# parse_score( 88 ) = 88
# parse_score( 缺考 ) 失败： 解析分数失败：期望 0~150 的纯数字，实际收到 '缺考'
# parse_score( 999 ) 失败： 解析分数失败：期望 0~150 的纯数字，实际收到 999

# 三段式信息直接回答了三个问题：
#     做了什么？ -> 解析分数     期望什么？ -> 0~150 的纯数字
#     实际什么？ -> '缺考' / 999（用 repr 能看到引号，一眼区分字符串与数字）

# C++ 对比：
#     // C++ 里对应 std::invalid_argument("...")，信息同样要写清楚：
#     //   throw std::invalid_argument("parse_score: expected 0..150, got 999");
#     // 差异：C++ 的 what() 只是一个字符串，想带结构化字段要自己定义异常类；
#     //       Python 的异常也是对象，可以挂属性（第 16 章）来表达结构化信息。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 8】信息分层：给用户看「怎么办」，给开发者看「哪里错」
# ------------------------------------------------------------------------------
# 同一个错误，两类读者的需求完全不同：
#     用户：我该做什么？（输入 0~150 的数字）
#     开发者：哪个函数、哪个值、期望什么？（带函数名与原始值）
def parse_score_dev(text):
    """对内：信息尽量详细，方便排查。"""
    if not str(text).isdigit():
        raise ValueError("parse_score_dev: 期望纯数字字符串，实际收到 " + repr(text))
    return int(text)


def ask_score(text):
    """对外：把开发者信息翻译成用户能懂、能行动的话。"""
    try:
        return parse_score_dev(text)
    except ValueError as error:
        print("  [用户提示] 请输入 0~150 之间的数字，例如 88（刚才输入的是："
              + repr(text) + "）")
        print("  [开发日志] " + str(error))
        return None


print("第一次输入 88：", ask_score("88"))          # 第一次输入 88： 88
print("第二次输入 缺考：", ask_score("缺考"))
#   [用户提示] 请输入 0~150 之间的数字，例如 88（刚才输入的是：'缺考'）
#   [开发日志] parse_score_dev: 期望纯数字字符串，实际收到 '缺考'
# 第二次输入 缺考： None

# 分层的意义：用户不该看到 "parse_score_dev" 这种内部名字，开发者也不该只看到"输入有误"。

# C++ 对比：
#     // C++ 里常用"错误码 + 日志"分层：UI 层拿错误码查文案，日志层打 what()。
#     //   enum class ParseError { NotNumber, OutOfRange };
#     // 差异：C++ 倾向于用枚举/错误码做分层（不依赖字符串），
#     //       Python 小项目直接用两条 print（用户提示 + 开发日志）就够。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 9】常见坏信息对照表
# ------------------------------------------------------------------------------
# 一句话原则：错误信息里不能出现"这里""上面""某个"这类指代词，必须能被单独复制搜索。
bad_messages = [
    "错误",
    "失败了",
    "输入不合法",
    "参数错误",
]
good_messages = [
    "解析分数失败：期望 0~150 的纯数字，实际收到 '缺考'",
    "保存第 3 条记录失败：期望 name 字段非空，实际是空字符串",
]
print("坏信息（说了等于没说）：")
for message in bad_messages:
    print("  ×", message)
print("好信息（可直接定位）：")
for message in good_messages:
    print("  √", message)

# C++ 对比：
#     // C++ 里 e.what() 的内容是"实现自由"，标准库异常信息常常很模糊：
#     //   std::stoi("abc") -> "stoi"      // 只有函数名，没有输入值
#     //   std::stoi("99999999999999999999") -> "stoi"
#     // 差异：Python 的 int("abc") 会给完整信息：
#     //   ValueError: invalid literal for int() with base 10: 'abc'
#     // 这就是"标准库的报错质量"差异——Python 自带的信息更友好。

print("=" * 72)
print("提交代码前的自查清单")
print("=" * 72)

# ------------------------------------------------------------------------------
# 【知识点 10】十项自查：每条都能用「是/否」回答
# ------------------------------------------------------------------------------
checklist = [
    "命名是否统一（变量/函数 snake_case、类 PascalCase、常量全大写）",
    "布尔变量是否用 is_/has_/can_ 开头，能被 if 直接读通",
    "每个函数是否在一屏内、只做一件事、参数不超过 3~4 个",
    "是否有靠 global 偷偷改状态的函数（应改为返回值）",
    "同一段逻辑是否出现了 3 次以上（应抽函数并参数化）",
    "嵌套是否超过 3 层（应用守卫式提前 return）",
    "是否有裸 except 或 except Exception: pass",
    "错误信息是否包含「做了什么 / 期望什么 / 实际什么」",
    "是否处理了空列表、空字符串、0、负数这些边界",
    "是否跑过一遍「正常 + 边界 + 错误输入」的用例",
]

print("提交前请逐条确认（共 " + str(len(checklist)) + " 条）：")
for index, item in enumerate(checklist, 1):
    print("  [ ] " + str(index) + ". " + item)

print("全部打勾再提交；有任意一条打不上勾，就先改代码，不要留给「下次再说」。")

# C++ 对比：
#     // C++ 团队通常把这类清单固化成工具：clang-format（格式）、clang-tidy（反模式）、
#     // cppcheck（静态检查），提交前由 CI 自动跑。
#     // 差异：Python 侧对应工具是 black（格式）、ruff / flake8（风格）、mypy（类型）。
#     // 工具能替代"格式类"清单项，但替代不了"职责是否单一""信息是否友好"这类判断。

print("=" * 72)
print("本节小结")
print("=" * 72)
print("1. 函数控制在 30~40 行内、缩进不超 3 层，出现「分节注释」就是该拆的信号；")
print("2. 参数不超过 3~4 个：多了就打包成结构，或者说明这个函数在做多件事；")
print("3. 用返回值交付结果，不要用 global 偷改状态，副作用必须让调用者看得见；")
print("4. 一条记录用一个字典，别用「平行列表 + 下标对齐」，错位是迟早的事；")
print("5. 结构固定、字段少用元组（坐标/RGB/区间），字段多、要按名字取用字典；")
print("6. 去重、判存在、交并差用集合，语义清楚且比列表遍历快；")
print("7. 错误信息三段式：做了什么 + 期望什么 + 实际什么，禁止只说「错误」；")
print("8. 用户看「怎么办」、开发者看「哪里错」，两层信息分开输出；提交前照清单自查。")
