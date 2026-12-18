# -*- coding: utf-8 -*-
"""
================================================================================
第 13 章 函数进阶与模块基础
13.5 常用标准库入门
================================================================================
本节包含：
    13.5.1 math 模块
    13.5.2 random 模块
    13.5.3 datetime 模块

语法边界说明：
    本节只使用 math / random / datetime 三个标准库，全部是「函数调用」与
    「对象属性访问」，不引入新语法。
    为保证每次运行输出完全一致：所有随机数都用 random.seed() 固定种子，
    且在示例中显式说明「种子的值决定结果」。
    与「当前时间」相关的结果不可能固定，因此只演示「格式化后的形状」和
    「日期计算」，注释里不写死具体日期。
    本节不涉及文件读写（第 14 章）、try/except（第 15 章）、类（第 16 章）。
================================================================================
"""

print("=" * 72)
print("13.5.1 math 模块")
print("=" * 72)

# ------------------------------------------------------------------------------
# 【知识点 1】ceil 向上取整、floor 向下取整——和 int() / round() 完全不同
# ------------------------------------------------------------------------------
import math

print("math.ceil(3.2)   =", math.ceil(3.2))      # 4（向上取整）
print("math.floor(3.8)  =", math.floor(3.8))     # 3（向下取整）
print("math.ceil(-3.2)  =", math.ceil(-3.2))     # -3（向「大」的方向）
print("math.floor(-3.8) =", math.floor(-3.8))    # -4（向「小」的方向）

# 对照三者对同一个数的处理（负数才是坑）：
print("int(3.8)   =", int(3.8),   " int(-3.8)   =", int(-3.8))      # 3 -3（直接截断小数）
print("round(3.5) =", round(3.5), " round(2.5)  =", round(2.5))     # 4 2（银行家舍入）
print("round(-3.5)=", round(-3.5))                                  # -4（舍入到最近的偶数）

# 记忆：
#     int()   -> 砍掉小数部分（向 0 靠）
#     floor() -> 向 -∞ 靠；ceil() -> 向 +∞ 靠
#     round() -> 四舍六入五取偶（不是「四舍五入」，2.5 会变 2）

# C++ 对比：
#     #include <cmath>
#     std::ceil(3.2);  std::floor(3.8);  std::round(3.5);  std::trunc(3.8);
#     // 几乎一一对应：std::ceil/std::floor/std::round，C++11 起 std::round 也是
#     // 「四舍六入五取偶」；截断对应 std::trunc，Python 里则用 int()（注意 int()
#     // 也能截断字符串转数字，职责更杂）。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 2】sqrt 与 pow：和 ** 运算符的关系
# ------------------------------------------------------------------------------
print("math.sqrt(2)   =", math.sqrt(2))        # 1.4142135623730951
print("2 ** 0.5       =", 2 ** 0.5)             # 1.4142135623730951（结果相同）
print("math.pow(2, 10)=", math.pow(2, 10))      # 1024.0（pow 总是返回 float）
print("2 ** 10        =", 2 ** 10)              # 1024（int 的幂仍是精确整数）
print("math.pow(10, -2)=", math.pow(10, -2))    # 0.01
print("10 ** -2        =", 10 ** -2)            # 0.01

# 选择建议：
#   1) 求平方根用 math.sqrt（比 ** 0.5 更快、更明确）；
#   2) 整数幂、需要精确大整数时用 **（Python 的 int 是任意精度）；
#   3) 需要 float 结果、或参与浮点公式时用 math.pow。
# 注意：math.sqrt 不接受负数（会抛 ValueError），而 ** 0.5 会得到复数，本节不涉及。

# C++ 对比：
#     std::sqrt(2.0);  std::pow(2.0, 10);
#     // C++ 的 pow 同样返回 double，整数幂要用循环或 std::pow 再转回 int，
#     // 稍不注意就会踩「pow(2,10) 返回 1023.9999」之类的坑；
#     // Python 的 ** 对 int 精确运算，这点比 C++ 省心。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 3】fabs：总是返回 float 的绝对值
# ------------------------------------------------------------------------------
print("math.fabs(-3.5) =", math.fabs(-3.5))     # 3.5
print("abs(-3.5)       =", abs(-3.5))           # 3.5
print("math.fabs(-3)   =", math.fabs(-3))       # 3.0（float！）
print("abs(-3)         =", abs(-3))             # 3（int，类型保持不变）

# 差异只有一条：math.fabs 一定返回 float，abs 保留原类型（int / float 都行）。
# 日常写 Python 通常直接用内置 abs；只有在「必须要 float」的数值代码里才用 fabs。

# C++ 对比：
#     std::fabs(-3.5) 返回 double；std::abs 有 int/long/double 多个重载。
#     // C++ 里 abs 的重载决议还可能因为「忘了 #include <cmath>」而只匹配到 int 版本，
#     // 这是 C++ 的经典坑；Python 的 abs 是单一内置函数，按值类型自动处理，没有这个问题。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 4】常量 pi / e，以及「不要手写 3.14」
# ------------------------------------------------------------------------------
print("math.pi =", math.pi)                     # 3.141592653589793
print("math.e  =", math.e)                      # 2.718281828459045
radius = 2
print("半径 2 的圆周长：", round(2 * math.pi * radius, 4))     # 12.5664
print("半径 2 的圆面积：", round(math.pi * radius ** 2, 4))    # 12.5664

# 规范：凡是涉及 π / e 的计算，一律用 math.pi / math.e，
# 手写 3.14 会引入精度误差，而且别人看不出那是 π。
# 注意：输出 float 时默认会带很多位小数，展示用 round() 截断（第 11 章内置函数）。

# C++ 对比：
#     // C++ 里 std::numbers::pi（C++20）或 M_PI（<cmath>，非标准扩展）。
#     // 老代码常见 #define PI 3.14159，与 Python 手写 3.14 是同一类问题。
#     // Python 的 math.pi 是永远可用的 float 常量，跨平台一致。

print("=" * 72)
print("13.5.2 random 模块")
print("=" * 72)

# ------------------------------------------------------------------------------
# 【知识点 5】random() 与 seed()：先固定种子，结果才可复现
# ------------------------------------------------------------------------------
import random

# 计算机里的「随机」是伪随机：给定同一个种子，产生的序列完全相同。
# 因此教学 / 测试代码必须先 seed，否则每次运行结果都不同，无法核对输出。
random.seed(2026)                   # 种子换成任意整数都行，换一个数结果全变
print("random() 连续三次：", random.random(), random.random(), random.random())
# 0.11911988496396309 0.5025157552312506 0.511822712773071
# 每次调用返回 [0.0, 1.0) 区间内的 float。

# C++ 对比：
#     // C++11 的正规写法：
#     std::mt19937 gen(2026);                                  // 种子
#     std::uniform_real_distribution<double> dist(0.0, 1.0);
#     double x = dist(gen);
#     // Python 的 random 内部同样是梅森旋转（Mersenne Twister），
#     // 只是把「引擎 + 分布」两件事合并成了一个模块，seed 之后直接调函数即可。
#     // 注意：C++ 的 std::rand()/srand() 质量差，和 Python 的 random 不是一回事。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 6】randint(a, b)：闭区间 [a, b] 上的整数
# ------------------------------------------------------------------------------
random.seed(2026)
print("randint(1, 10) 三次：", random.randint(1, 10), random.randint(1, 10), random.randint(1, 10))
# 2 6 9——注意两端都能取到（1 和 10 都可能出现）

# 对比 range 的「左闭右开」：range(1, 10) 不含 10，而 randint(1, 10) 含 10。
# 这是初学者最容易搞混的一处，写「掷骰子」时应该用 randint(1, 6) 而不是 randrange。
print("模拟掷骰子 3 次：", [random.randint(1, 6) for _ in range(3)])   # [5, 6, 1]

# C++ 对比：
#     std::uniform_int_distribution<int> dice(1, 6);   // 同样是闭区间 [1, 6]
#     int v = dice(gen);
#     // C++ 用 rand() % 6 + 1 会有「取模偏差」，Python 的 randint 内部已处理均匀性。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 7】choice 取一个、choices 取多个（可重复）
# ------------------------------------------------------------------------------
random.seed(2026)
colors = ["红", "绿", "蓝"]
print("choice(colors)          =", random.choice(colors))            # 红
print("choices(colors, k=4)    =", random.choices(colors, k=4))
# ['红', '蓝', '绿', '蓝']——注意有重复，且每次抽都可能不同
print("choices 带权重（红 80%）=", random.choices(colors, weights=[80, 10, 10], k=4))
# ['绿', '绿', '红', '红']——加权抽样：weights 越大越容易被选中，常用于「按概率掉落道具」

# choice 要求序列非空，否则 IndexError（第 10 章讲过的边界问题同样适用）。

# C++ 对比：
#     std::discrete_distribution<int> pick({80, 10, 10});   // 加权
#     std::uniform_int_distribution<size_t> idx(0, colors.size() - 1);
#     // C++ 需要自己算下标再取元素，Python 的 choice / choices 直接吃序列，
#     // 这正是「标准库把手脚包好」的差别。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 8】shuffle：就地打乱，返回 None
# ------------------------------------------------------------------------------
random.seed(2026)
cards = [1, 2, 3, 4, 5, 6]
ret = random.shuffle(cards)
print("shuffle 的返回值：", ret)            # None（它不返回新列表！）
print("打乱后的 cards  ：", cards)          # [5, 2, 4, 6, 3, 1]

# 两个要点：
#   1) 就地修改（in-place），所以不能写 cards = random.shuffle(cards)，
#      那样 cards 会变成 None；
#   2) 只能用于「可变序列」（列表），元组不支持（第 9 章）。

# C++ 对比：
#     std::shuffle(v.begin(), v.end(), gen);   // 也是就地打乱、返回 void
#     // 语义一致。C++ 里忘传引擎会退回 std::random_shuffle（已废弃），
#     // Python 的 random.shuffle 用模块内部的全局随机源，不用显式传引擎。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 9】sample：不重复地抽 k 个
# ------------------------------------------------------------------------------
random.seed(2026)
print("sample(range(1, 11), 3) =", random.sample(range(1, 11), 3))    # [2, 6, 10]
print("sample 抽 5 个（1~5 的排列）：", random.sample(range(1, 6), 5))    # [2, 4, 3, 5, 1]

# 与 choices 的区别：
#     choices(...) -> 有放回抽样，可能重复，k 可以大于序列长度
#     sample(...)  -> 无放回抽样，不会重复，k 不能超过序列长度（否则 ValueError）
# 典型用途：抽奖不重复、随机分组、随机抽题。

# C++ 对比：
#     // C++ 标准库没有直接等价的 sample，通常先 std::shuffle 再取前 k 个，
#     // 或者用 std::sample（C++17，需要迭代器 + 引擎 + 输出迭代器，写起来长）。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 10】复现性：同一个种子 + 同样的调用顺序 = 同样的结果
# ------------------------------------------------------------------------------
random.seed(2026)
first = [random.randint(1, 100) for _ in range(3)]
random.seed(2026)
second = [random.randint(1, 100) for _ in range(3)]
print("同种子两次：", first, second, " 是否相同：", first == second)
# [16, 41, 65] [16, 41, 65]  是否相同： True

random.seed(7)
third = [random.randint(1, 100) for _ in range(3)]
print("换种子 seed(7)：", third)             # [42, 20, 51]

# 三条结论：
#   1) seed 相同 -> 序列相同，这就是「可复现随机」；
#   2) 换 seed -> 序列完全不同，所以正式项目常用系统时间做种子（本节为了可复现而不这么做）；
#   3) 调用顺序也参与决定结果：中途多调一次 random()，后面的序列全都会变。
#      因此「不要为了调试随手插入一次 random 调用」，否则测试结果会整体错位。

# C++ 对比：
#     gen.seed(2026);  // 重置引擎状态
#     // 与 Python 的 random.seed 语义一致：重置后从头产生同一串数。
#     // 差别：Python 的种子是模块级全局的（所有函数共用），
#     // C++ 的引擎是对象，可以同时存在多个互不干扰的随机源。

print("=" * 72)
print("13.5.3 datetime 模块")
print("=" * 72)

# ------------------------------------------------------------------------------
# 【知识点 11】三个核心类型：date / time / datetime
# ------------------------------------------------------------------------------
from datetime import date, datetime, time, timedelta

print("date(2026, 12, 18)         =", date(2026, 12, 18))              # 2026-12-18
print("time(9, 30, 15)            =", time(9, 30, 15))                 # 09:30:15
print("datetime(2026, 12, 18, 9, 30) =", datetime(2026, 12, 18, 9, 30))  # 2026-12-18 09:30:00

# 三个类型的分工：
#     date     -> 只有年月日
#     time     -> 只有时分秒（微秒可选）
#     datetime -> 两者都有
# 取「现在」的两个入口：
today = date.today()
now = datetime.now()
print("今天（随运行时间变化）：", today)          # 形如 2026-12-18
print("此刻（随运行时间变化）：", now)             # 形如 2026-12-18 14:03:27.123456
print("today 的类型：", type(today).__name__, " now 的类型：", type(now).__name__)

# C++ 对比：
#     // C++20 之前：std::time(nullptr) + std::localtime，拿到的是 struct tm（C 风格）；
#     // C++20 起有 std::chrono::year_month_day / system_clock::now()。
#     // Python 的 date/time/datetime 是「有类型、能直接相减、能格式化」的对象，
#     // 比 struct tm 好用得多，这也是 Python 处理日期更省事的原因。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 12】从对象里取出年月日时分秒
# ------------------------------------------------------------------------------
print("today.year  =", today.year)          # 年份，如 2026
print("today.month =", today.month)         # 月份 1~12
print("today.day   =", today.day)           # 日 1~31
print("now.hour    =", now.hour)            # 0~23
print("now.minute  =", now.minute)          # 0~59
print("now.second  =", now.second)          # 0~59

# 这些属性都是「只读」的：想改日期必须构造新对象（如 today.replace(year=2027)），
# 不存在「就地改」的写法，这样避免了对象在多个地方被意外改动。

# C++ 对比：
#     // struct tm 的 tm_year 是「从 1900 年起的偏移」、tm_mon 是 0~11，
#     // 这两个「反直觉的基准」是 C/C++ 里最常见的日期 bug 来源。
#     // Python 直接用真实数值（month 是 1~12），不需要加减偏移。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 13】strftime：把日期格式化成字符串
# ------------------------------------------------------------------------------
print("now.strftime('%Y-%m-%d')            ->", now.strftime("%Y-%m-%d"))
print("now.strftime('%Y/%m/%d %H:%M:%S')   ->", now.strftime("%Y/%m/%d %H:%M:%S"))
print("now.strftime('%Y年%m月%d日 %H:%M')  ->", now.strftime("%Y年%m月%d日 %H:%M"))

# 常用格式符：
#     %Y 四位年份   %m 两位月份   %d 两位日期
#     %H 两位小时(24)  %M 分钟   %S 秒
#     %j 一年中的第几天（1~366）
#     %w 星期几（0=周日）
# 注意：不要用 %x / %c 这类「跟随系统区域设置」的格式符，跨机器结果可能不同。
print("固定日期做格式化演示：", date(2026, 12, 18).strftime("%Y/%m/%d 是当年第 %j 天"))
# 2026/12/18 是当年第 352 天

# C++ 对比：
#     // C++ 里 strftime(char*, size, "%Y-%m-%d", &tm) 来自 <ctime>，
#     // 需要自己准备缓冲区、检查返回值，格式符与 Python 完全相同（同一套 C 标准）。
#     // Python 只是把它包装成对象方法，直接返回 str，不用管内存。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 14】strptime：把字符串解析成 datetime
# ------------------------------------------------------------------------------
text = "2026-12-18 09:30:00"
parsed = datetime.strptime(text, "%Y-%m-%d %H:%M:%S")
print("解析结果：", parsed)                          # 2026-12-18 09:30:00
print("解析后能算差：", (parsed.date() - date(2026, 12, 1)).days, "天")   # 17 天

# 要点：
#   1) 第二个参数必须与字符串「逐字符对齐」，差一个空格都会失败
#      （格式不匹配会抛 ValueError，第 15 章才讲异常处理，这里只做说明）；
#   2) 解析出来的类型是 datetime，可以直接参与日期计算；
#   3) strftime 是「日期 -> 字符串」，strptime 是「字符串 -> 日期」，名字只差一个字母，
#      记忆法：f = format（格式化输出），p = parse（解析输入）。

# C++ 对比：
#     // C++ 里对应 std::get_time / strptime（POSIX），同样传格式串，
#     // 但返回的是 struct tm，还要自己转成时间点；C++20 的 chrono 提供了
#     // std::chrono::parse，写法才接近 Python。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 15】timedelta：日期加减与日期差
# ------------------------------------------------------------------------------
start = date(2026, 1, 1)
end = date(2026, 12, 18)
diff = end - start
print("两个 date 相减：", diff)                     # 351 days, 0:00:00
print("相差天数：", diff.days)                      # 351
print("差的类型：", type(diff).__name__)            # timedelta

print("100 天后：", start + timedelta(days=100))    # 2026-04-11
print("3 周前：  ", end - timedelta(weeks=3))       # 2026-11-27
print("2 小时 30 分后：", datetime(2026, 1, 1, 8, 0) + timedelta(hours=2, minutes=30))
# 2026-01-01 10:30:00

# timedelta 支持的单位：days / weeks / hours / minutes / seconds / milliseconds。
# 注意：
#   1) 「日期差」用 date 相减得到 timedelta，再取 .days；
#   2) datetime 相减得到的 timedelta 拆开是 days + seconds，所以「总秒数」用
#      total_seconds()；
d1 = datetime(2026, 1, 1, 8, 0, 0)
d2 = datetime(2026, 1, 1, 20, 30, 0)
print("同一天内相差：", d2 - d1)                    # 12:30:00
print(".seconds =", (d2 - d1).seconds,
      " total_seconds() =", (d2 - d1).total_seconds())   # 45000 45000.0

# C++ 对比：
#     // C++ 用 std::chrono::duration 表达「时长」：
#     //   auto diff = sys_days{2026y/12/18} - sys_days{2026y/1/1};
#     //   diff.count()  // 天数
#     // 语义与 timedelta 对应，但 C++ 的类型要区分 hours / days / seconds，
#     // 混用会编译报错；Python 统一用 timedelta，灵活但少了编译期检查。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 16】综合小例：算「今天是本年第几天、30 天后是哪天」
# ------------------------------------------------------------------------------
def describe_today():
    """用当前日期做一次日期计算；不打印具体日期，只打印形状与差值。"""
    day = date.today()
    week_later = day + timedelta(days=30)
    return day.strftime("%Y-%m-%d") + " -> 30 天后 " + week_later.strftime("%Y-%m-%d")


print("今天以及 30 天后：", describe_today())
# 形如 2026-12-18 -> 30 天后 2027-01-17（具体值随运行日期变化，不做固定）

# 这里体现的套路：取当前时间（date.today）-> 日期计算（+ timedelta）-> 格式化输出
# （strftime）。三件事互相独立，正好可以按 13.3 节的「四段法」拆成小函数。

# C++ 对比：
#     // 同一个需求在 C++ 里：time(nullptr) -> localtime -> tm_mday 相加
#     // -> mktime 归一化 -> strftime 输出，中间还要处理 tm 结构体。
#     // Python 三行就够，这是标准库抽象层次更高带来的直接收益。

print("=" * 72)
print("本节小结")
print("=" * 72)
print("1. math 的 ceil/floor 是「向 ±∞ 取整」，int() 是「截断向 0」，round() 是「四舍六入五取偶」；")
print("2. math.sqrt 求平方根、math.pow 返回 float 幂，整数精确幂用 ** 更好；")
print("3. math.fabs 一定返回 float，内置 abs 保留原类型；π / e 一律用 math.pi / math.e，别手写 3.14；")
print("4. random 是伪随机：random.seed(n) 之后序列完全可复现，教学与测试必须 seed；")
print("5. randint(a, b) 是闭区间（两端都能取到），与 range 的左闭右开不同；")
print("6. choice 取一个、choices 可重复且有 weights、sample 无放回、shuffle 就地打乱并返回 None；")
print("7. datetime 有 date / time / datetime 三种类型；当前时间用 date.today() / datetime.now()，")
print("   比 C++ 的 struct tm 友好（月份就是 1~12，没有 1900 偏移）；")
print("8. strftime 日期->字符串、strptime 字符串->日期；日期加减与差值都用 timedelta，日期差取 .days。")
