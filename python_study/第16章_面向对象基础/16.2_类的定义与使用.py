# -*- coding: utf-8 -*-
"""
================================================================================
第 16 章 面向对象基础
16.2 类的定义与使用
================================================================================
本节包含：
    16.2.1 类的基本语法
    16.2.2 属性与方法
    16.2.3 self 的含义

语法边界说明：
    本节只讲「定义一个类、造一个对象、读写它的属性和方法」这条主线。
    __init__ 的深入细节（参数校验、默认值、__str__）留到 16.3，
    封装（_ / __）与继承留到 16.4，类属性 / @classmethod / @staticmethod 留到 16.5。
    装饰器除 classmethod / staticmethod 外不用；@property、元类、抽象基类、
    dataclass 都不在本章范围，需要时只用注释提一句。
    不涉及文件读写，所有数据都在内存里现造现用。
================================================================================
"""

print("=" * 72)
print("16.2.1 类的基本语法")
print("=" * 72)

# ------------------------------------------------------------------------------
# 【知识点 1】最小的类：class 类名: + pass
# ------------------------------------------------------------------------------
# class 语句定义一个新的「类型」，类体靠缩进界定，结尾没有分号。
class Empty:
    pass                    # 类体不能空着，什么都不写就放一个 pass 占位


e = Empty()                 # 类名加括号 = 实例化，得到一个对象
print("实例化成功，类型是：", type(e).__name__)     # Empty
print("它是 Empty 的实例：", isinstance(e, Empty))  # True
print("空类也能造对象——因为 Python 的对象不要求预先声明成员")

# C++ 对比：
#     class Empty {};        // 注意结尾这个分号，忘了就是语法错误
#     // Python 的 class 结尾没有分号、没有 {}；对象还能「事后长出新属性」，
#     // 因为属性是运行时挂在对象上的（见知识点 5）。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 2】命名规范：类名用「大驼峰」，函数/变量用「小写下划线」
# ------------------------------------------------------------------------------
# Python 没有强制，但这是 PEP 8 的硬约定，IDE 与代码审查都会盯着：
#     类名    -> Student、BankAccount、HttpServer   （每个单词首字母大写）
#     函数/变量 -> get_name、average_score、student （全小写 + 下划线，12 章）
class student:              # 反面教材：类名小写开头
    pass


class Student:             # 正面写法
    pass


print("小写类名也能跑：", student.__name__)     # student
print("但推荐大驼峰：", Student.__name__)        # Student
# 原因很实际：读代码时「首字母大写」一眼就能区分「类型」和「变量/函数」。

# C++ 对比：
#     class Student {};   // C++ 的类名习惯也是大驼峰或 snake_case（看团队规范），
#     // 但 C++ 更常用「成员变量加 m_ 前缀」「类型名首字母大写」来区分层级；
#     // Python 靠大小写 + 下划线前缀（_name）表达同样的信息。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 3】类体里可以放什么：文档字符串、属性、方法
# ------------------------------------------------------------------------------
class Book:
    """一本书：这是类的文档字符串（docstring），建议每个类都写一行"""

    category = "未分类"          # 类属性：所有对象共享，16.5.1 详讲

    def __init__(self, title, price):
        # 实例属性：每个对象各有一份，在 __init__ 里创建
        self.title = title
        self.price = price

    def describe(self):
        # 方法：定义在类体里的函数，第一个参数固定是 self
        return "《{}》 ￥{:.2f}".format(self.title, self.price)

b = Book("Python 入门", 59.8)
print(b.describe())                 # 《Python 入门》 ￥59.80
print("类属性 category：", Book.category)      # 未分类
print("实例也能读到：", b.category)             # 未分类
print("类的说明：", Book.__doc__.strip())      # 一本书：这是类的文档字符串（docstring），建议每个类都写一行

# 类体的三种成员：
#   1) 文档字符串：紧跟 class 行的字符串，存在 Book.__doc__ 里；
#   2) 属性：写在方法外的是「类属性」（共享），写在 __init__ 里的是「实例属性」（独享）；
#   3) 方法：就是函数，只是第一个参数必须是 self（下面立刻讲）。

# C++ 对比：
#     class Book {
#     public:
#         static std::string category;      // 类属性 -> C++ 的 static 成员
#         std::string title; double price;  // 实例属性 -> 非静态成员
#         std::string describe() const;     // 方法 -> 成员函数
#     };
#     // 最大差异：C++ 的成员必须在这里「声明」，Python 的实例属性根本不在这里出现，
#     // 而是在 __init__ 里 self.title = ... 时才「长出来」。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 4】实例化：类名() 就是在「调用类」
# ------------------------------------------------------------------------------
# 语法：变量 = 类名(参数...)
# 括号里的参数会原样交给 __init__（除了 self，self 由 Python 自动填）。
b2 = Book("流畅的 Python", 128.0)
print("书名：", b2.title)          # 流畅的 Python
print("价格：", b2.price)          # 128.0

# 关键认知：类是可调用的（callable）。函数调用是「执行函数体、返回 return 的值」；
# 类名() 是「造一个新对象并返回它」（跟 __init__ 的 return 无关，16.3 细讲）。
print("类能被调用吗：", callable(Book))        # True
print("两次实例化是同一个对象吗：", b is b2)    # False

# C++ 对比：
#     Book b2("流畅的 Python", 128.0);   // 栈对象，构造完就在这儿
#     auto p = std::make_unique<Book>("流畅的 Python", 128.0);   // 堆对象
#     // Python 没有「栈/堆」的选择，Book(...) 统一返回一个堆对象的引用，
#     // 也没有 new / delete，生命周期由引用计数决定。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 5】Python 允许「事后给对象加属性」，但这不是好习惯
# ------------------------------------------------------------------------------
b2.discount = 0.8               # 凭空给这一个对象加了个属性
print("b2.discount：", b2.discount)         # 0.8
print("b 有 discount 吗：", hasattr(b, "discount"))    # False

# 为什么它不是好习惯：
#   1) 只看类定义根本不知道对象有哪些属性，可读性差；
#   2) 打错字不会报错，只会在后面某处莫名其妙地 AttributeError，且团队协作时无人知晓此字段。
# 正确做法：所有实例属性都在 __init__ 里一次性声明齐。

# C++ 对比：
#     // C++ 完全不允许：b2.discount = 0.8; 直接编译失败，因为类里没有这个成员（静态类型的保护）。
#     // Python 把这份自由留给了你，代价是「属性是否存在」变成运行期问题（__slots__ 可限制，属进阶）。

print("=" * 72)
print("16.2.2 属性与方法")
print("=" * 72)

# ------------------------------------------------------------------------------
# 【知识点 6】实例属性：在 __init__ 里用 self.xxx = ... 创建
# ------------------------------------------------------------------------------
class Account:
    def __init__(self, owner, balance):
        self.owner = owner          # 户名
        self.balance = balance      # 余额

    def show(self):
        return "{} 的余额：{:.2f}".format(self.owner, self.balance)


acc = Account("张三", 1000.0)
print(acc.show())                   # 张三 的余额：1000.00
print("对象自己的属性表：", acc.__dict__)      # {'owner': '张三', 'balance': 1000.0}

# __dict__ 是对象内部存属性的地方（了解即可）：属性本质就是「一个个键值对」，
# 这也解释了为什么属性能在运行时随便长出来——其实是往这个字典里塞键。

# C++ 对比：
#     class Account {
#         std::string owner; double balance;
#     public:
#         Account(std::string o, double b) : owner(o), balance(b) {}   // 初始化列表
#     };
#     // C++ 的成员在类体里声明、在构造函数的初始化列表里赋值；
#     // Python 没有「声明」这一步，self.owner = owner 这一行同时完成「创建 + 赋值」。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 7】方法的第一个参数必须是 self
# ------------------------------------------------------------------------------
class Counter:
    def __init__(self):
        self.value = 0

    def add(self, n):               # 第一个参数 self 必不可少
        self.value += n             # 想改「自己的」数据，必须通过 self

    def get(self):
        return self.value


c = Counter()
c.add(3)
c.add(5)
print("c.value：", c.get())         # 8

# 为什么 add 定义时写了 (self, n)，调用时只写 c.add(3)？
# 因为调用 c.add(3) 时，Python 自动把 c 作为第一个参数塞进去，
# 等价于 Counter.add(c, 3)。这就是「绑定方法」的含义。

# C++ 对比：
#     class Counter {
#         int value = 0;
#     public:
#         void add(int n) { value += n; }   // this 隐式，不用写
#     };
#     // C++ 成员函数里写 value 就等于 this->value；Python 没有隐式 this，必须 self.value。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 8】访问方式：对象.属性 读、对象.属性 = 值 写、对象.方法()
# ------------------------------------------------------------------------------
print("读属性：", acc.owner)            # 张三
acc.balance = 2000.0                   # 写属性：直接赋值
print("写属性后：", acc.show())          # 张三 的余额：2000.00
print("调方法：", acc.show())            # 张三 的余额：2000.00
print("方法也返回值：", type(acc.show()).__name__)     # str

# 三种访问形式：对象.属性 读、对象.属性 = 值 写（直接覆盖、无校验，16.4 讲怎么防）、
# 对象.方法(参数) 调（括号不能省，省了就只是拿到一个方法对象）。

# C++ 对比：
#     acc.owner;              // 读
#     acc.balance = 2000;     // 写（若 balance 是 private 则不允许）
#     acc.show();             // 调
#     // 语法几乎一样，但 C++ 的访问控制会在编译期挡住非法写入，Python 不会。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 9】每个对象的属性是独立的
# ------------------------------------------------------------------------------
a1 = Account("张三", 1000.0)
a2 = Account("李四", 50.0)
print("a1：", a1.show())        # 张三 的余额：1000.00
print("a2：", a2.show())        # 李四 的余额：50.00

a1.balance = 9999.0             # 只改 a1
print("改 a1 之后：")
print("  a1：", a1.show())      # 张三 的余额：9999.00
print("  a2：", a2.show())      # 李四 的余额：50.00   ← 没被影响

# 原因：self.balance 在每次 __init__ 执行时都给「当前这个对象」新建一份键值对，
# 两个对象各自有一份，天然隔离。

# C++ 对比：
#     Account a1("张三", 1000), a2("李四", 50);
#     a1.balance = 9999;      // 同理每人一份；写成 static 就变成共享（对应 Python 类属性）

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 10】访问不存在的属性：AttributeError
# ------------------------------------------------------------------------------
try:
    print(a1.id_card)               # Account 里根本没有这个属性
except AttributeError as e:
    print("AttributeError:", e)
    # AttributeError: 'Account' object has no attribute 'id_card'

# 与「不存在的字典键」对比：一个是 KeyError，一个是 AttributeError，别记混。
try:
    print({"owner": "张三"}["id_card"])
except KeyError as e:
    print("KeyError:", e)           # KeyError: 'id_card'

# 判断属性存在与否，用 hasattr（第 10 章学过 dir/type，这里是配套工具）：
print("有 owner 吗：", hasattr(a1, "owner"))        # True
print("有 id_card 吗：", hasattr(a1, "id_card"))    # False
print("取属性（带默认值）：", getattr(a1, "id_card", "未登记"))    # 未登记

# C++ 对比：
#     // C++ 里访问不存在的成员是编译错误，不存在「运行期 AttributeError」；
#     // Python 的 hasattr / getattr / setattr 相当于「运行期反射」，C++ 要类似能力成本高得多。

print("=" * 72)
print("16.2.3 self 的含义")
print("=" * 72)

# ------------------------------------------------------------------------------
# 【知识点 11】self 就是「当前这个对象」本身
# ------------------------------------------------------------------------------
class Marker:
    def __init__(self, name):
        self.name = name

    def who(self):
        # 把方法内部看到的 self 的 id 返回出去，与外面的对象 id 比较
        return id(self)

    def rename(self, new_name):
        # 方法内部改的 self.name，就是改「调用它的那个对象」的 name
        self.name = new_name
        return self


m1 = Marker("m1")
m2 = Marker("m2")
print("m1.who() == id(m1)：", m1.who() == id(m1))       # True
print("m2.who() == id(m2)：", m2.who() == id(m2))       # True
print("m1.who() 与 m2.who() 不同：", m1.who() != m2.who())   # True

m1.rename("改名了")
print("m1.name：", m1.name)        # 改名了
print("m2.name：", m2.name)        # m2   ← 没被动过

# 一句话：self 没有魔法，它就是「调用这个方法时，点号左边那个对象」。
# m1.who()  -> who 里的 self 是 m1
# m2.who()  -> who 里的 self 是 m2

# C++ 对比：
#     struct Marker {
#         std::string name;
#         Marker* who() { return this; }        // this 是隐式参数
#         Marker& rename(std::string n) { name = n; return *this; }
#     };
#     // C++ 的 this 是「指向当前对象的指针」（Marker*，用 -> 访问成员），
#     // Python 的 self 是「当前对象本身的引用」，直接 self.name 访问，类型就是 Marker。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 12】为什么 self 必须显式写：方法里没有「隐式成员作用域」
# ------------------------------------------------------------------------------
class NoSelf:
    def __init__(self):
        self.value = 1

    def bad(self):
        # 下面这行如果去掉 self，Python 会去「全局」找 value，而不是找对象的属性
        # return value          # NameError: name 'value' is not defined
        return self.value       # 正确写法


print("必须写 self.value：", NoSelf().bad())     # 1

class Leaky:
    def __init__(self):
        self.name = "小明"

    def show_all(self):
        return name                 # 漏写 self，这里会 NameError


try:
    # 用一个「漏写 self」的方法演示报错
    Leaky().show_all()
except NameError as e:
    print("NameError:", e)          # NameError: name 'name' is not defined


# 关键：Python 的方法不像 C++ 那样「自动把成员名解析成 this->成员」，
# 它按「局部 -> 闭包 -> 全局 -> 内置」的作用域规则找名字（12.4 节），
# 所以 self.name 必须写全，否则你拿到的是全局变量或者直接 NameError。

# C++ 对比：
#     void show_all() { return name; }        // 合法：自动理解为 this->name
#     // Python 没有这种「成员作用域优先」的规则，因此必须 self.name。
#     // 好处是「这个变量从哪儿来」一目了然，坏处是每个属性访问都要多打 5 个字符。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 13】调用时不用传 self；硬传反而报错
# ------------------------------------------------------------------------------
class Greeter:
    def hello(self):
        return "你好"


g = Greeter()
print("正常调用：", g.hello())          # 你好

try:
    g.hello(g)                          # 多传了一个参数（以为要传 self）
except TypeError as e:
    print("TypeError:", type(e).__name__, "->", e)
    # TypeError: TypeError -> Greeter.hello() takes 1 positional argument but 2 were given

# 也就是说：定义时写 (self)、调用时不写，Python 自动完成「把对象塞进第一个参数」；
# 反过来若定义时漏了 self（写成 def hello():），调用时就会因为「多出一个参数」而报错。

# C++ 对比：
#     g.hello();       // this 自动传入，调用处看不到
#     // 完全一致：C++ 也从不显式传 this。区别只在「定义处」：
#     // C++ 的 this 由编译器隐式声明，Python 的 self 必须你在参数表里写出来。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 14】self 只是个参数名，技术上可以改（但千万别改）
# ------------------------------------------------------------------------------
class Weird:
    def hello(me):              # 把 self 改名成 me，语法完全合法
        return "仍然能跑"

    def other(this=None):       # 甚至叫 this 也行
        return "看起来像 C++，但不推荐"


w = Weird()
print(w.hello())                # 仍然能跑
print(w.other())                # 看起来像 C++，但不推荐
# 能跑是因为：self 只是「第一个位置参数」，名字随意；
# 但所有 Python 程序员都默认它叫 self，改成别的名字会被当成错误示范。

# C++ 对比：
#     // C++ 的 this 是关键字，不可能改名，也不在参数表里出现。
#     // Python 的 self 是「约定」，不是关键字——这是 Python「语法少、约定多」的典型体现。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 15】self 与 C++ this 的差异速查
# ------------------------------------------------------------------------------
#   ┌────────────────┬──────────────────────────┬────────────────────────────┐
#   │                │ Python self              │ C++ this                   │
#   ├────────────────┼──────────────────────────┼────────────────────────────┤
#   │ 出现位置        │ 方法参数表第一个         │ 关键字，隐式存在            │
#   │ 类型            │ 当前对象本身（引用）     │ 指向当前对象的指针          │
#   │ 访问成员        │ self.name                │ this->name 或直接 name      │
#   │ 调用时是否传    │ 不传（自动绑定）         │ 不传（自动传入）            │
#   │ 会不会为空      │ 几乎不会（除非手动传 None）│ 静态函数里没有 this        │
#   └────────────────┴──────────────────────────┴────────────────────────────┘
print("记忆：self = 当前对象；定义时写，调用时不写；访问自己的属性必须带 self.")

# 补充：@staticmethod 既不收 self 也不收 cls，本质是「放在类里的函数」，对应 C++ 静态成员函数
# （同样没有 this）——详见 16.5.3。

# C++ 对比：
#     class A { public: static void f(); };   // 静态成员函数，没有 this
#     // Python 用 @staticmethod 表达同一个意思：方法体内拿不到对象，只能靠参数。

print("=" * 72)
print("本节小结")
print("=" * 72)
print("1. 定义类：class 类名:（大驼峰、缩进类体、没有分号、空类体用 pass 占位）；")
print("2. 类体里可以放文档字符串、类属性、方法；类名加括号就是实例化，返回一个对象；")
print("3. 实例属性在 __init__ 里用 self.xxx = ... 创建，每个对象各有一份，互不影响；")
print("4. 方法的第一个参数必须是 self，访问自己的数据一律写 self.xxx，不能省略；")
print("5. 调用时不用传 self（obj.method(3) 等价于 Class.method(obj, 3)），硬传会 TypeError；")
print("6. self 只是约定名而非关键字，可以改名，但不要改；它和 C++ 的 this 是同一个角色；")
print("7. Python 允许事后给对象加属性，但会让「对象有哪些字段」变得不可知，应在 __init__ 里声明齐；")
print("8. 访问不存在的属性报 AttributeError（不是 KeyError），可用 hasattr / getattr 做安全检查。")
