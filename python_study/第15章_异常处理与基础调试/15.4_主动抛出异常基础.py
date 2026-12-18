# -*- coding: utf-8 -*-
"""
================================================================================
第 15 章 异常处理与基础调试
15.4 主动抛出异常基础
================================================================================
本节包含：
    15.4.1 raise
    15.4.2 输入校验
    15.4.3 业务规则保护初步

语法边界说明：
    本节主角是 raise 与 assert：把「我发现了错误」这件事主动说出来。
    自定义异常类需要 class（第 16 章），所以只做文字说明、不写 class 定义；
    本节用「内置异常 + 清晰的错误信息」达到同样效果。
    raise 的异常在文件里都用 try/except 接住，保证文件能完整跑完；
    真正会中断程序的那一行会注释掉并标明异常全名。
================================================================================
"""

print("=" * 72)
print("15.4.1 raise")
print("=" * 72)

# ------------------------------------------------------------------------------
# 【知识点 1】raise 一个异常实例：最常见、信息最清楚的写法
# ------------------------------------------------------------------------------
# 语法：raise 异常类型("错误信息")
# 效果：立刻中断当前流程，把这个异常抛给调用者（没人接就崩溃并打印 traceback）。
try:
    raise ValueError("年龄不能为负数：-5")
except ValueError as e:
    print("捕获到：", type(e).__name__, "|", e)         # ValueError | 年龄不能为负数：-5
    print("repr 形式：", repr(e))                       # ValueError('年龄不能为负数：-5')

# 关键理解：raise 之后同一层的代码不会执行——这就是「主动中断流程」。

# C++ 对比：
#     throw std::invalid_argument("年龄不能为负数：-5");
#     // 一对一对应：都是「构造异常对象并抛出」，但 C++ 抛的是「值」，
#     // Python 抛的是「对象引用」，且 raise 还能直接接受类（见知识点 2）。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 2】raise 一个异常类：Python 会自动帮你实例化
# ------------------------------------------------------------------------------
# raise ValueError        -> 等价于 raise ValueError()
# raise ValueError("信息") -> 等价于 raise ValueError("信息")
# 两种写法的区别只在「有没有错误信息」，不是「类 vs 实例」的语义差别。
try:
    raise ValueError                    # 没有信息
except ValueError as e:
    print("无参实例：", repr(e), "| args =", e.args)     # ValueError() | args = ()

try:
    raise KeyError("name")              # 有信息
except KeyError as e:
    print("有参实例：", repr(e), "| args =", e.args)     # KeyError('name') | args = ('name',)

# 实践建议：一定要带信息。
#     raise ValueError          # 看到的人会问「哪个值错了？期望什么？」
#     raise ValueError(f"年龄必须是 0~150 的整数，收到 {age}")
print("建议：永远写「带信息」的版本，报错信息是给未来的自己看的")

# C++ 对比：
#     throw std::invalid_argument();               // 无参构造
#     throw std::invalid_argument("信息");         // 带参构造
#     // C++ 里「抛类型」和「抛实例」的写法完全不同（throw T vs throw T{}），
#     // Python 的 raise T 会自动实例化，语法更短。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 3】主动中断流程：raise 让「继续算下去」变得不可能
# ------------------------------------------------------------------------------
# 对比两种写法：静默返回一个「看起来合法」的值 vs 立刻抛出。
def sqrt_silent(x):
    if x < 0:
        return -1.0          # 用 -1 表示「错了」——调用者可能忘了检查
    return x ** 0.5


def sqrt_strict(x):
    if x < 0:
        raise ValueError(f"sqrt 只接受非负数，收到 {x}")
    return x ** 0.5


print("静默版 sqrt_silent(-4) =", sqrt_silent(-4))        # -1.0（能被误当成结果用）
try:
    sqrt_strict(-4)
except ValueError as e:
    print("严格版 sqrt_strict(-4) ->", e)                 # sqrt 只接受非负数，收到 -4
print("严格版 sqrt_strict(9)   =", sqrt_strict(9))         # 3.0

# 核心差别：
#     静默版把「检查责任」推给调用者，忘了检查就会拿 -1.0 继续算，错误越滚越大；
#     raise 把「问题」当场暴露在出错的地方，定位成本最低。

# C++ 对比：
#     double sqrtSilent(double x) { if (x < 0) return -1.0; return std::sqrt(x); }
#     double sqrtStrict(double x) { if (x < 0) throw std::domain_error("..."); ... }
#     // 两种风格 C++ 也都有；C++ 标准库选择的是「返回 NaN / 抛异常」而不是 -1，
#     // 因为 -1 是合法值，容易被误用（这正说明「哨兵值」方案不可靠）。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 4】raise 与 return 错误码：两种错误处理风格
# ------------------------------------------------------------------------------
# 风格 A：返回错误码（C 风格），调用者「必须记得」检查返回值。
def withdraw_by_code(balance, amount):
    if amount <= 0:
        return -1, balance            # -1 表示参数错
    if amount > balance:
        return -2, balance            # -2 表示余额不足
    return 0, balance - amount        # 0 表示成功


code, remain = withdraw_by_code(100, 150)
print("错误码风格：code =", code, " remain =", remain)     # -2 100

# 风格 B：抛异常，调用者「必须处理」才能拿到结果。
def withdraw_by_raise(balance, amount):
    if amount <= 0:
        raise ValueError(f"取款金额必须为正数，收到 {amount}")
    if amount > balance:
        raise ValueError(f"余额不足：余额 {balance}，本次需要 {amount}")
    return balance - amount


try:
    remain = withdraw_by_raise(100, 150)
except ValueError as e:
    print("异常风格：", e)        # 余额不足：余额 100，本次需要 150
print("正常取款：", withdraw_by_raise(100, 30))            # 70

# 两种风格的取舍：
#     错误码：调用开销小、适合「频繁失败也算正常」的场景；缺点是容易被忽略（C 语言常见坑）。
#     异常  ：错误不会被静默忽略，代码主流程干净；缺点是有性能开销，且「控制流不直观」。
# 经验法则：真正的「异常情况」用异常；可预期的普通结果用返回值（如 dict.get）。

# C++ 对比：
#     // 错误码风格：int withdraw(int balance, int amount, int* out);
#     // 异常风格：  int withdraw(int balance, int amount);   // 失败时 throw
#     // C++ 项目里两种都在用（游戏引擎常用错误码以避免异常开销）；
#     // Python 没有「返回值必须检查」的编译期约束，所以更依赖异常暴露问题。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 5】重新抛出与「保留原因」：raise 不带参数 / raise ... from ...
# ------------------------------------------------------------------------------
# 1) raise 后面什么都不写 = 把「当前正在处理的异常」原样再抛出（常用于记录日志后上交）。
try:
    try:
        int("x")
    except ValueError:
        print("第一层：只记录，不处理")
        raise                     # 重新抛出同一个异常
except ValueError as e:
    print("第二层：接到的是同一个异常 ->", e)

# 2) raise 新异常 from 原异常：保留「原因链」，traceback 里会显示「直接原因」。
try:
    try:
        int("x")
    except ValueError as e:
        raise RuntimeError("解析配置失败") from e
except RuntimeError as e:
    print("新异常：", e, "| 直接原因：", e.__cause__)
    # 新异常： 解析配置失败 | 直接原因： invalid literal for int() with base 10: 'x'

# C++ 对比：
#     catch (...) { throw; }         // 重新抛出当前异常（对应裸 raise）
#     // C++11 起也能用 std::throw_with_nested 包装原因，但用的人很少；
#     // Python 的 raise ... from ... 是显式语法，traceback 会注明
#     // "The above exception was the direct cause of the following exception"。

print("=" * 72)
print("15.4.2 输入校验")
print("=" * 72)

# ------------------------------------------------------------------------------
# 【知识点 6】用 raise ValueError 拒绝非法输入：校验前置，主逻辑保持干净
# ------------------------------------------------------------------------------
# 思路：把「检查」抽到一个函数里，检查不过就 raise；
#       主逻辑里就不用到处写 if 判断，读起来像「正常流程」。
def validate_age(age):
    if not isinstance(age, int):
        raise TypeError(f"年龄必须是整数，收到 {type(age).__name__}")
    if age < 0:
        raise ValueError(f"年龄不能为负数，收到 {age}")
    if age > 150:
        raise ValueError(f"年龄不可能超过 150，收到 {age}")
    return age


print("合法：validate_age(18) ->", validate_age(18))        # 18
for bad in [-5, 200, "18", 18.5]:
    try:
        validate_age(bad)
    except (TypeError, ValueError) as e:
        print(f"拒绝 {bad!r:<6}-> {type(e).__name__}: {e}")
# 拒绝 -5    -> ValueError: 年龄不能为负数，收到 -5
# 拒绝 200   -> ValueError: 年龄不可能超过 150，收到 200
# 拒绝 '18'  -> TypeError: 年龄必须是整数，收到 str
# 拒绝 18.5  -> TypeError: 年龄必须是整数，收到 float

# C++ 对比：
#     int validateAge(int age) { if (age < 0) throw std::invalid_argument("..."); return age; }
#     // C++ 的静态类型已挡住「'18'、18.5」，所以校验函数通常只查值域；
#     // Python 还要额外查类型，因为动态类型下参数可能是任何东西。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 7】校验函数的设计要点：单一职责 + 规范化 + 报错信息写清楚
# ------------------------------------------------------------------------------
# 要点 1：一个函数只校验一件事，别把「校验 + 业务 + 打印」混在一起。
# 要点 2：返回「规范化之后的值」（例如去空格、统一小写），而不是原样返回。
# 要点 3：报错信息包含三件事：哪个值 / 期望什么 / 实际收到什么。
def validate_username(name):
    if not isinstance(name, str):
        raise TypeError(f"用户名必须是字符串，收到 {type(name).__name__}")
    cleaned = name.strip()                     # 规范化：去掉首尾空白
    if not 3 <= len(cleaned) <= 12:
        raise ValueError(f"用户名长度必须是 3~12 个字符，收到 {len(cleaned)} 个：{cleaned!r}")
    if not cleaned.isalnum():
        raise ValueError(f"用户名只能包含字母和数字，收到 {cleaned!r}")
    return cleaned                             # 返回清洗后的结果


print("合法：", repr(validate_username("  Tom01  ")))       # 'Tom01'
for bad in ["ab", "this_name_is_too_long", "小明01", 123]:
    try:
        validate_username(bad)
    except (TypeError, ValueError) as e:
        print(f"拒绝 {bad!r:<22}-> {type(e).__name__}: {e}")

# 报错信息四步检查表：
#     1) 能看出「哪个值」出错了吗？（收到 …）   2) 能看出「期望什么」吗？（3~12 个字符）
#     3) 能看出「错在哪」吗？（长度不对 / 字符不合法）  4) 用户知道下一步该做什么吗？

# C++ 对比：
#     std::string validateUsername(const std::string& name) {
#         auto s = trim(name);
#         if (s.size() < 3) throw std::invalid_argument("用户名长度必须是 3~12");
#         return s;
#     }
#     // 设计思想一致；差异是 Python 用异常同时表达「类型错」与「值错」，
#     // C++ 的类型错根本走不到这个函数，只能在编译期被拦下。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 8】调用侧怎么写：校验失败只是「一次可处理的错误」，不是崩溃
# ------------------------------------------------------------------------------
# 校验函数负责「发现错误并 raise」，调用方负责「决定怎么处理」（重试 / 放弃 / 提示）。
def parse_age_input(raw):
    try:
        return validate_age(int(raw))      # 先转类型，再校验
    except ValueError as e:
        print("  输入有误，请重试 ->", e)   # 提示清楚，交给上层决定是否继续
        return None


# 用列表模拟用户输入（真正的「循环重试」交互在 15.6.1 节）
for raw in ["abc", "-3", "28"]:
    print(f"输入 {raw!r:<6}-> 结果 {parse_age_input(raw)}")
# 实际输出中「输入有误」那行会先打印（在 parse_age_input 内部），随后才是结果行：
# 'abc' -> None（转 int 失败）、'-3' -> None（校验失败）、'28' -> 28

# 注意分工：validate_age 只管「对不对」，parse_age_input 只管「错误怎么呈现」。
print("分工：校验函数 raise，调用方决定提示或放弃")

# C++ 对比：
#     int age;
#     if (!(std::cin >> age)) { std::cin.clear(); std::cin.ignore(); }   // 输入失败是「流状态」
#     try { age = validateAge(age); } catch (const std::invalid_argument& e) { ... }
#     // C++ 的输入失败靠流状态，校验失败靠异常；
#     // Python 两者都是异常（int() 抛 ValueError），所以一个 try 就够了。

print("=" * 72)
print("15.4.3 业务规则保护初步")
print("=" * 72)

# ------------------------------------------------------------------------------
# 【知识点 9】业务规则 1：余额不足时抛异常
# ------------------------------------------------------------------------------
# 业务规则不是「程序错误」，而是「这个操作不允许」。用异常表达最自然。
account = {"owner": "小明", "balance": 100}


def withdraw(acc, amount):
    if not isinstance(amount, (int, float)):
        raise TypeError(f"取款金额必须是数字，收到 {type(amount).__name__}")
    if amount <= 0:
        raise ValueError(f"取款金额必须大于 0，收到 {amount}")
    if amount > acc["balance"]:
        raise ValueError(f"余额不足：当前余额 {acc['balance']}，需要 {amount}")
    acc["balance"] -= amount
    return acc["balance"]


for amount in [30, 500, 0, -10, "50"]:
    try:
        print(f"取款 {amount!r:<5}-> 余额 {withdraw(account, amount)}")
    except (TypeError, ValueError) as e:
        print(f"取款 {amount!r:<5}-> 被拒绝：{e}")
print("最终账户：", account)          # {'owner': '小明', 'balance': 70}

# C++ 对比：
#     void withdraw(Account& acc, double amount) {
#         if (amount > acc.balance) throw std::runtime_error("余额不足");
#         acc.balance -= amount;
#     }
#     // 完全一致。C++ 里常把「余额不足」定义成自定义异常类型以便精确 catch，
#     // Python 则需要 class（见知识点 11）。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 10】业务规则 2：年龄非法、库存为负
# ------------------------------------------------------------------------------
# 规则 1：注册年龄必须在 18~60 之间（业务约束，不是「类型」问题）。
def register_adult(age):
    if not isinstance(age, int):
        raise TypeError(f"年龄必须是整数，收到 {type(age).__name__}")
    if not 18 <= age <= 60:
        raise ValueError(f"注册年龄必须在 18~60 之间，收到 {age}")
    return f"注册成功：{age} 岁"


try:
    print(register_adult(25))            # 注册成功：25 岁
    register_adult(17)
except ValueError as e:
    print("拒绝：", e)                    # 注册年龄必须在 18~60 之间，收到 17

# 规则 2：库存不能为负（出库前必须检查，否则账实不符）。
inventory = {"apple": 5}


def take_stock(item, qty):
    if item not in inventory:
        raise KeyError(f"商品不存在：{item!r}")
    if not isinstance(qty, int) or qty <= 0:
        raise ValueError(f"出库数量必须是正整数，收到 {qty!r}")
    if inventory[item] < qty:
        raise ValueError(f"库存不足：{item} 只剩 {inventory[item]}，需要 {qty}")
    inventory[item] -= qty
    return inventory[item]


for item, qty in [("apple", 2), ("apple", 10), ("pear", 1), ("apple", 0)]:
    try:
        print(f"出库 {item} x{qty} -> 剩余 {take_stock(item, qty)}")
    except (KeyError, ValueError) as e:
        print(f"出库 {item} x{qty} -> 失败：{type(e).__name__}: {e}")
print("库存现状：", inventory)           # {'apple': 3}

# 共同点：先检查所有前置条件，再修改状态。
#         「检查 → 修改」之间不要插入别的可能失败的操作，否则会改一半留一半。
print("原则：先校验所有前置条件，全部通过再修改状态")

# C++ 对比：
#     // 同样的「前置条件检查 + 修改」模式；C++ 里更常用前置条件断言
#     // （assert / Expects）表达「内部约定」，用异常表达「业务拒绝」。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 11】自定义异常类：本章不写 class，但要先知道它长什么样
# ------------------------------------------------------------------------------
# 为什么需要？因为调用者往往要「只处理某一类业务错误」：
#     except ValueError:              # 太宽：分不清是「余额不足」还是「年龄非法」
#     except InsufficientBalance:     # 精确：只想处理余额问题
# 自定义异常类的写法（第 16 章学完 class 就能写），大致是这样：
#     class InsufficientBalance(ValueError):
#         """余额不足。继承 ValueError，这样老的 except ValueError 也能接住。"""
#     # 然后在函数里： raise InsufficientBalance(f"余额不足：{balance}")
#     # 调用侧：     except InsufficientBalance as e: ...
# 关键约定：1) 继承 Exception（或更具体的 ValueError）而不是 BaseException；
#           2) 异常名以 Error 结尾更符合习惯；3) 类名 + 信息构成「可编程的错误标识」。
# 本节用「内置异常 + 写清楚的信息」代替它，效果够用，只是无法精确捕获。
print("自定义异常类：class InsufficientBalance(ValueError)，具体写法见第 16 章")
print("本章替代方案：内置异常 + 明确的错误信息（信息里写清是哪条业务规则）")

# C++ 对比：
#     struct InsufficientBalance : std::runtime_error {
#         explicit InsufficientBalance(const std::string& m) : std::runtime_error(m) {}
#     };
#     // C++ 里自定义异常是常规做法（几乎每个项目都有），
#     // 因为 catch 只能按类型区分；Python 同样靠类型区分，所以第 16 章之后也应这么写。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 12】assert：开发期的「自检」，不是用户输入的检查工具
# ------------------------------------------------------------------------------
# assert 条件, 信息 —— 条件为假时抛 AssertionError。
# 正确用途：检查「程序内部一定成立」的假设（不变量），属于「我的代码写错了」这一类。
def average(nums):
    assert len(nums) > 0, "average 的输入不能是空列表（调用方保证非空）"
    return sum(nums) / len(nums)


print("average([80, 90]) =", average([80, 90]))         # 85.0
try:
    average([])
except AssertionError as e:
    print("AssertionError ->", e)        # average 的输入不能是空列表（调用方保证非空）

# 不该用的三个场景：
#     1) 校验用户输入 —— 用 raise ValueError（assert 会被 -O 优化掉，全部消失）；
#     2) 校验外部数据（文件内容、网络响应）—— 同上，进了生产环境可能被关掉；
#     3) 用它控制正常流程 —— assert 失败意味着「代码有 bug」，不是「用户做错了」。
print("要点：assert 会被 python3 -O 全部移除，绝不能用于输入校验")

# 对比一下 raise：即使加了 -O 也一定报错，这才是「校验」该用的手段。
def check_raise(n):
    if n <= 0:
        raise ValueError(f"n 必须为正数，收到 {n}")
    return n


try:
    check_raise(0)
except ValueError as e:
    print("raise 版即使 -O 也一定报错 ->", e)

# C++ 对比：
#     #include <cassert>
#     assert(v.size() > 0 && "输入不能为空");
#     // 两者命运相同：C++ 用 -DNDEBUG 关掉，Python 用 -O 关掉。
#     // 所以 assert 只适合「开发期自检」，不能承担生产环境的输入校验。

print("=" * 72)
print("本节小结")
print("=" * 72)
print("1. raise 用于主动报错：raise 异常类型(\"信息\") 是最常用的形式，raise 类型 会自动实例化；")
print("2. raise 之后的同层代码不会执行——这正是「主动中断流程」的价值；")
print("3. 与 return 错误码相比，异常不会被静默忽略，但开销更大：异常情况用异常，普通结果用返回值；")
print("4. 裸 raise 重新抛出当前异常；raise 新异常 from 原异常 能保留原因链（e.__cause__）；")
print("5. 输入校验函数：单一职责、返回规范化后的值、错误信息写清「收到的值 / 期望 / 原因」；")
print("6. 校验函数负责 raise，调用方负责 try/except 与重试，两边职责不要混；")
print("7. 业务规则（余额不足 / 年龄非法 / 库存为负）用异常表达最自然，先校验全部前置条件再改状态；")
print("8. 自定义异常类需要 class（第 16 章）；assert 只做开发期自检，会被 -O 移除，绝不能校验用户输入。")
