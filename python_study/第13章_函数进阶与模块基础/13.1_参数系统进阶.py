# -*- coding: utf-8 -*-
"""
================================================================================
第 13 章 函数进阶与模块基础
13.1 参数系统进阶
================================================================================
本节包含：
    13.1.1 默认参数
    13.1.2 关键字参数
    13.1.3 可变参数

语法边界说明：
    本节建立在前面的「函数定义 / 调用 / return」之上，不引入新的语句结构。
    用到的其它知识只有：字符串拼接与格式化（第 5 章）、列表与元组的字面量与
    下标（第 9 章）、字典的字面量与遍历（第 10 章）。
    本节不涉及文件读写（第 14 章）、try/except（第 15 章）、类（第 16 章）、
    装饰器与生成器。
    所有「会报错」的演示代码一律注释掉，并注明异常类型；
    注释里的期望输出都来自真实运行结果。
================================================================================
"""

print("=" * 72)
print("13.1.1 默认参数")
print("=" * 72)

# ------------------------------------------------------------------------------
# 【知识点 1】默认参数：给参数一个「不传就用它」的值
# ------------------------------------------------------------------------------
# 语法：def 函数名(参数=默认值, ...)
# 作用：让「大多数调用都用同一个值」的参数可以省略，调用处更短。
def greet(name, greeting="你好"):
    return greeting + "，" + name


print(greet("小明"))                    # 你好，小明（省略 greeting）
print(greet("小明", "早上好"))           # 早上好，小明（覆盖默认值）
print(greet("小明", greeting="晚上好"))  # 晚上好，小明（按名字传，见 13.1.2）

# C++ 对比：
#     std::string greet(const std::string& name,
#                       const std::string& greeting = "你好");
#     // 调用 greet("小明") / greet("小明", "早上好") 完全对应。
#     // 差异：C++ 的默认实参是「编译期在调用点补上的表达式」，
#     //       Python 的默认值是「def 执行时求值并保存下来的一个对象」（见知识点 3）。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 2】默认值必须放在「无默认值参数」的后面
# ------------------------------------------------------------------------------
def order(goods, count=1, note="无"):        # 必填在前，默认在后：正确
    return "下单：" + goods + " x" + str(count) + " 备注=" + note


print(order("苹果"))                # 下单：苹果 x1 备注=无
print(order("苹果", 3))             # 下单：苹果 x3 备注=无
print(order("苹果", 3, "加急"))      # 下单：苹果 x3 备注=加急

# 错误写法（取消注释后，整个文件在「编译阶段」就报语法错误）：
# def order_bad(goods, count=1, price):   # SyntaxError: non-default argument follows default argument
#     return goods

# 为什么不允许？位置实参是从左往右填的：order("苹果", 3) 里 3 只能填 count，
# 若 count 有默认值而 price 没有，解释器就无法判断 3 该给谁，于是定义时直接拒绝。
# 注意：这是 SyntaxError（语法错误），不是运行时异常，def 那一行根本编译不过。

# C++ 对比：
#     void f(int a, int b = 1, int c);      // 编译错误
#     void f(int a, int b = 1, int c = 2);  // 合法
#     // C++ 的规定一模一样：默认实参必须「从右往左连续给出」，原因也相同。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 3】默认值在「定义时」求值一次——全节最重要的一条
# ------------------------------------------------------------------------------
# def 语句执行时，默认值表达式就被算出来，结果挂在函数对象上；
# 以后每次调用都用「同一个已经算好的对象」，不会重新求值。
base = 10


def scale(x, k=base):
    return x * k


print("base=10 时 scale(3) ->", scale(3))          # 30
base = 100
print("base 改成 100 后 scale(3) ->", scale(3))    # 30（默认值不跟着变）

# C++ 对比：
#     int base = 10;
#     int scale(int x, int k = base) { return x * k; }
#     base = 100;
#     scale(3);      // 300！C++ 的默认实参在调用点求值，每次都读一次 base
#     // 记住：C++ 的默认实参是「表达式」（每次调用重算），
#     //       Python 的默认值是「对象」（定义时算一次）。可变默认值的坑由此而来。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 4】可变默认值的大坑：def f(x, lst=[]) 的列表只创建一次
# ------------------------------------------------------------------------------
def add_item_bad(item, bucket=[]):      # 危险！[] 只在 def 时创建一次
    bucket.append(item)                 # append 是第 9 章的列表方法
    return bucket


print("第 1 次：", add_item_bad("苹果"))     # ['苹果']
print("第 2 次：", add_item_bad("香蕉"))     # ['苹果', '香蕉']  ← 上次的结果还在
print("第 3 次：", add_item_bad("橘子"))     # ['苹果', '香蕉', '橘子']

# 三次调用都没传 bucket，却共用同一个列表——因为它就是 def 那一行创建的那个对象。

# C++ 对比：
#     std::vector<std::string> add_item(std::string item,
#                                       std::vector<std::string> bucket = {});
#     // C++ 每次调用都会新建一个空 vector 作为实参，不会有这个问题。
#     // Python 的默认值跨调用共享，效果等价于 C++ 里把它写成
#     //   static std::vector<std::string> bucket = {};
#     // 也就是「所有调用共用同一个容器」。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 5】坑的证据：默认值就挂在函数对象上（__defaults__）
# ------------------------------------------------------------------------------
print("add_item_bad.__defaults__ =", add_item_bad.__defaults__)
# (['苹果', '香蕉', '橘子'],)   ← 默认值里那个列表被调用改掉了

# 这是「默认值是一个对象」的直接证据：append 就地修改，而不是换成新对象。

# C++ 对比：
#     // C++ 的默认实参只是源码文本，运行期看不见；反射（C++23 之前）也拿不到。
#     // Python 把它作为函数对象属性暴露出来，调试时很有用。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 6】正确写法：None 哨兵 + 函数体内新建
# ------------------------------------------------------------------------------
def add_item_good(item, bucket=None):       # None 不可变，安全
    if bucket is None:                      # 判断「调用者有没有传」
        bucket = []                         # 每次调用都新建一个列表
    bucket.append(item)
    return bucket


print("第 1 次：", add_item_good("苹果"))     # ['苹果']
print("第 2 次：", add_item_good("香蕉"))     # ['香蕉']  ← 干净的新列表

my_basket = ["西瓜"]                          # 调用者显式传入时，就沿用它的列表
print("传入自带列表：", add_item_good("葡萄", my_basket))   # ['西瓜', '葡萄']
print("原列表被就地修改：", my_basket)                      # ['西瓜', '葡萄']

# 固定套路（背下来）：
#     def f(x, lst=None):
#         if lst is None:
#             lst = []
#         ...

# C++ 对比：
#     // C++ 用「重载」表达这两种意图：
#     void add_item(std::string, std::vector<std::string>& bucket);  // 就地改调用者的
#     void add_item(std::string);                                    // 内部建空 vector
#     // Python 没有重载，于是用 None 哨兵在一个函数里表达两件事。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 7】哪些默认值安全？不可变对象随便用
# ------------------------------------------------------------------------------
def draw_line(width=10, ch="-", prefix=""):
    return prefix + ch * width


print(draw_line())                 # ----------
print(draw_line(5, "*"))           # *****
print(draw_line(ch="=", width=3))  # ===

# 安全：数字、字符串、布尔、None、元组（元组不可变，第 9 章）
# 危险：[]、{}、set()——它们会被就地修改
# 即使不在函数里修改可变默认值，也建议统一用 None，避免以后有人踩坑。

# C++ 对比：
#     // C++ 的默认实参 {} 每次调用都新建对象，天然隔离；
#     // 所以「默认值写容器」在 C++ 是常规写法，在 Python 是经典事故现场。

print("=" * 72)
print("13.1.2 关键字参数")
print("=" * 72)

# ------------------------------------------------------------------------------
# 【知识点 8】按名字传参，顺序可以打乱
# ------------------------------------------------------------------------------
def register(name, age, city="北京"):
    return name + "/" + str(age) + "/" + city


print(register("张三", 20))                          # 张三/20/北京
print(register(name="张三", age=20))                 # 张三/20/北京
print(register(age=20, name="李四"))                 # 李四/20/北京（顺序打乱）
print(register(city="广州", age=30, name="王五"))     # 王五/30/广州

# 关键字参数（keyword argument）：调用时写「参数名=值」，解释器按名字绑定，
# 不再依赖位置。规则的实质：
#     位置实参负责「按顺序填」，关键字实参负责「按名字补」。

# C++ 对比：
#     // C++ 没有关键字实参。想获得同等可读性只能用类型区分：
#     struct Name { std::string v; };
#     struct Age  { int v; };
#     void register_person(Name n, Age a);        // 参数一多就非常啰嗦
#     // C++20 的「指定初始化器」只对聚合体有效，不能用于函数实参。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 9】与位置参数混用的三条规则
# ------------------------------------------------------------------------------
print(register("赵六", city="深圳", age=28))     # 赵六/28/深圳

# 规则一：位置参数必须写在前面，关键字参数写在后面。
# register(name="赵六", 28)        # SyntaxError: positional argument follows keyword argument
# 规则二：同一个形参不能既按位置传、又按关键字传。
# register("赵六", 28, name="赵六")  # TypeError: register() got multiple values for argument 'name'
# 规则三：位置参数必须「从第一个形参开始连续填」，不能跳过中间的形参。
# register(age=28, "赵六")         # SyntaxError（与规则一同一原因）

# 一句话记忆：调用时「先位置、后关键字」，每个形参只能被赋值一次。

# C++ 对比：
#     // C++ 只接受位置实参，没有「混用规则」这回事；
#     // Python 的规则本质是：「位置填」与「名字补」两套绑定方式不能互相打架。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 10】关键字参数最大的好处：调用处能读懂意图
# ------------------------------------------------------------------------------
def create_task(title, urgent=False, notify=False, private=True):
    return title + " 紧急=" + str(urgent) + " 通知=" + str(notify) + " 私密=" + str(private)


print(create_task("写周报", True, False, True))                 # 全是 True/False，看不懂
print(create_task("写周报", urgent=True, notify=False, private=True))
print(create_task("发版", notify=True))                         # 其余用默认值

# 经验：布尔开关、配置项这类「值的含义看不出来」的参数，调用时一定要写名字。
# 附带好处：只改中间某个参数时不必把前面的参数全部抄一遍。

# C++ 对比：
#     // C++ 里 create_task("写周报", true, false, true) 同样难读，
#     // 常见对策是 enum class Urgent { Yes, No }; 让值自带含义，
#     // 或者改成「配置结构体 + 指定初始化器」。Python 用关键字参数解决。

print("=" * 72)
print("13.1.3 可变参数")
print("=" * 72)

# ------------------------------------------------------------------------------
# 【知识点 11】*args：把任意个位置参数收集成元组
# ------------------------------------------------------------------------------
def total(*args):
    print("  args 类型：", type(args).__name__, " 内容：", args)
    result = 0
    for x in args:                  # 遍历元组（第 9 章）
        result += x
    return result


print("total()          ->", total())             # 0，args 是空元组 ()
print("total(1, 2)      ->", total(1, 2))         # 3
print("total(1, 2, 3, 4)->", total(1, 2, 3, 4))   # 10

# 关键点：
#   1) 星号 * 是语法标记，参数名习惯写 args，但叫 *nums 也行；
#   2) 收集结果是「元组」：只读、可遍历、可 len；
#   3) 调用时传 0 个或 100 个都行，函数定义不用改。

# C++ 对比：
#     // C++ 有三种对应物，但都不能在运行时随意遍历：
#     // 1) 可变参数模板（编译期展开，类型可不同）：
#     //    template <typename... Ts> int total(Ts... xs) { return (xs + ...); }
#     // 2) std::initializer_list<int>（要求花括号、类型统一）：
#     //    int total(std::initializer_list<int> xs);
#     // 3) 老式 va_list（printf 风格，无类型安全，已不建议用）
#     // Python 的 *args 就是运行时的一个元组，写法最简，但没有类型检查。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 12】**kwargs：把任意个关键字参数收集成字典
# ------------------------------------------------------------------------------
def show_config(**kwargs):
    print("  kwargs 类型：", type(kwargs).__name__, " 内容：", kwargs)
    for key in kwargs:                       # 遍历字典拿键（第 10 章）
        print("   ", key, "=", kwargs[key])


print("调用 show_config(host='a', port=80)：")
show_config(host="a", port=80)
print("调用 show_config()：")
show_config()                                # 不传就是空字典 {}

# 关键点：
#   1) 只收集「关键字参数」，位置参数一个也接不住；
#   2) 结果是字典：键是参数名（字符串），值是实参；
#   3) 参数名习惯写 kwargs，同样可换成 **options。

# C++ 对比：
#     // C++ 没有「按名字收集实参」的能力，最接近的做法是
#     //   std::map<std::string, std::variant<...>> 手工传字典，
#     // 或者用一个配置结构体。**kwargs 是 Python 独有的灵活，代价是失去编译期检查。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 13】参数顺序规则：普通 -> 默认 -> *args -> **kwargs
# ------------------------------------------------------------------------------
def mixed(a, b=2, *args, **kwargs):
    print("  a =", a, " b =", b, " args =", args, " kwargs =", kwargs)


print("mixed(1, 3, 5, 7, x=9, y=10)：")
mixed(1, 3, 5, 7, x=9, y=10)
#   a = 1  b = 3  args = (5, 7)  kwargs = {'x': 9, 'y': 10}
#   1、3 填满 a、b；多出来的 5、7 进 args；带名字的全进 kwargs。
print("mixed(1)：")
mixed(1)            # a = 1  b = 2  args = ()  kwargs = {}

# 记忆：*args 是「位置参数吸收器」，必须排在普通参数之后；
#       **kwargs 是「关键字参数吸收器」，必须排最后（它是兜底）。

# C++ 对比：
#     // C++ 的可变参数模板同样只能放最后：
#     //   template <typename... Ts> void f(int a, Ts... rest);
#     // 而且没法在可变参数之后再接普通参数，顺序约束的思路一致。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 14】典型用途：包装与转发（最常用的场景）
# ------------------------------------------------------------------------------
def sum_three(a, b, c):
    return a + b + c


def logged_call(func, *args, **kwargs):
    print("  [日志] 调用", func.__name__, "参数", args, kwargs)
    result = func(*args, **kwargs)      # 原样转发（拆包，见知识点 15）
    print("  [日志] 返回", result)
    return result


print("包装后调用：")
total_value = logged_call(sum_three, 1, 2, 3)
print("拿到结果：", total_value)

# logged_call 不需要知道 sum_three 有几个参数——*args / **kwargs 让它
# 「原样接住、原样转交」，这叫参数透传。框架与装饰器（后续章节）都靠它。

# C++ 对比：
#     // C++ 的等价物是可变参数模板 + 完美转发：
#     //   template <typename F, typename... Ts>
#     //   auto logged_call(F f, Ts&&... xs) { return f(std::forward<Ts>(xs)...); }
#     // 思路一致：C++ 在编译期展开，Python 在运行时打包成元组 / 字典。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 15】拆包调用：f(*列表) 与 f(**字典)
# ------------------------------------------------------------------------------
# * 在「定义」处是收集，在「调用」处是展开，一定要分清。
nums = [4, 5, 6]
print("sum_three(*nums) ->", sum_three(*nums))       # 15，等价 (4, 5, 6)

pairs = {"a": 1, "b": 2, "c": 3}
print("sum_three(**pairs) ->", sum_three(**pairs))   # 6，等价 a=1, b=2, c=3
# 键必须能对上形参名，否则：
# sum_three(**{"a": 1, "b": 2, "d": 3})   # TypeError: got an unexpected keyword argument 'd'

# C++ 对比：
#     // C++17 的 std::apply 能做「tuple 展开成实参」：
#     //   std::apply(sum_three, std::make_tuple(4, 5, 6));
#     // 但 C++ 没有「把 map 展开成具名实参」的语法，因为实参没有名字可用。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 16】常见坑
# ------------------------------------------------------------------------------
def no_mutate(*args):
    # args.append(1)      # AttributeError: 'tuple' object has no attribute 'append'
    return len(args)


def to_list_demo(*args):
    items = list(args)      # 想改就先转成列表（第 9 章的类型转换）
    items.append(999)
    return items


print("坑 1：*args 是元组、只读；转成列表后才能改：", to_list_demo(1, 2))   # [1, 2, 999]
print("      原元组不受影响，len(args) =", no_mutate(1, 2))                # 2

# 坑 2：以为 **kwargs 能接位置参数
def only_kwargs(**kwargs):
    return len(kwargs)


# only_kwargs(1, 2)   # TypeError: only_kwargs() takes 0 positional arguments but 2 were given
print("坑 2：**kwargs 只接关键字参数，传位置参数会 TypeError")

# 坑 3：*args 之后的带默认值参数，只能按关键字传
def tricky(a, *args, note="默认"):
    return str(a) + str(args) + note


print("坑 3：", tricky(1, 2, 3, note="按名字传"))     # 1(2, 3)按名字传
# tricky(1, 2, 3, "位置传")   # TypeError: tricky() takes 1 positional argument but 4 were given

# C++ 对比：
#     // C++ 的 tuple 同样不能 push_back，道理一样：类型决定了能力。
#     // C++ 在编译期就报错，Python 要运行到那一行才报错。

print("=" * 72)
print("本节小结")
print("=" * 72)
print("1. 默认参数让常用调用省略实参；默认值必须写在无默认值参数之后，否则 SyntaxError（C++ 同样规定）；")
print("2. Python 的默认值在 def 执行时求值一次并保存在函数对象上，C++ 的默认实参在调用点求值——这是差异的根源；")
print("3. 所以 def f(x, lst=[]) 的列表被所有调用共享（等价于 C++ 的 static 容器），正确写法是 None 哨兵；")
print("4. 关键字参数按名字绑定：顺序可乱、可跳过中间参数、调用处意图清晰，C++ 没有这个特性；")
print("5. 混用规则：位置实参在前、关键字实参在后，同一形参不能重复赋值，位置实参不能跳着填；")
print("6. *args 收位置参数成元组，**kwargs 收关键字参数成字典，顺序为 普通->默认->*args->**kwargs；")
print("7. 最常见的用途是包装转发 func(*args, **kwargs)；* 在定义处是收集、在调用处是展开；")
print("8. 坑：改 *args（元组只读）、给 **kwargs 传位置参数、在 *args 后面用位置方式传带默认值的参数。")
