# -*- coding: utf-8 -*-
"""
================================================================================
第 16 章 面向对象基础
16.3 对象的创建与初始化
================================================================================
本节包含：
    16.3.1 实例化对象
    16.3.2 __init__()
    16.3.3 对象状态初始化

语法边界说明：
    本节聚焦「从类到对象」这一步：对象是怎么被造出来的、__init__ 到底何时执行、
    状态该在哪里初始化。封装（_ / __）、继承、类属性、@classmethod 分别留到
    16.4 与 16.5；@property 属进阶内容，本节只在注释里提一句。
    装饰器除 classmethod / staticmethod 外不使用，元类、抽象基类、dataclass 均不涉及。
    不涉及文件读写；__str__ / __repr__ 属于本章允许范围内，会重点演示。
================================================================================
"""

print("=" * 72)
print("16.3.1 实例化对象")
print("=" * 72)

# ------------------------------------------------------------------------------
# 【知识点 1】对象创建的三步：分配内存 -> 执行 __init__ -> 返回对象
# ------------------------------------------------------------------------------
# 用 print 把执行顺序打在屏幕上，顺序就是真相。
class Order:
    def __init__(self, no):
        print("  [2] __init__ 开始执行，正在把属性装到对象上")
        self.no = no
        print("  [3] 装好了，此刻对象的属性表：", self.__dict__)


print("[1] 准备实例化：Order('A1001')")
o = Order("A1001")
print("[4] 实例化返回，拿到对象，读到 no =", o.no)

# 输出顺序说明了三件事：
#   1) Python 先在堆上创建了一个空对象（属性表是空的 {}）；
#   2) 再把这个对象作为 self 传给 __init__，由 __init__ 往里装属性；
#   3) 最后把已经装好的对象返回给变量 o。
# 记住：__init__ 的返回值不是对象，对象是「第 1 步就造好」的那个，__init__ 只负责初始化。

# C++ 对比：
#     Order o("A1001");        // 分配 + 构造是一次性完成的
#     // C++ 的构造函数不同：对象的内存与构造是绑在一起的，构造函数执行完对象才算「存在」；
#     // Python 是先有对象、再调 __init__，所以 __init__ 里已经能 self.__dict__ 看到自己。
#     // 另外 Python 没有 new，也不需要 delete。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 2】同一类的多个对象互不影响
# ------------------------------------------------------------------------------
class Basket:
    def __init__(self, owner):
        self.owner = owner
        self.items = []                 # 每个对象各拿到一个「新的空列表」

    def add(self, item):
        self.items.append(item)

    def show(self):
        return "{} 的篮子：{}".format(self.owner, self.items)


b1 = Basket("张三")
b2 = Basket("李四")           # 两个对象各自新建了一个列表
print("b1.add 之前：", b1.show())      # 张三 的篮子：[]
print("b2.add 之前：", b2.show())      # 李四 的篮子：[]

b1.add("苹果")
b1.add("面包")
b2.add("牛奶")
print("b1 之后：", b1.show())          # 张三 的篮子：['苹果', '面包']
print("b2 之后：", b2.show())          # 李四 的篮子：['牛奶']
print("两个 items 是同一个列表吗：", b1.items is b2.items)     # False

# 关键：self.items = [] 这一行每次实例化都会执行一次，也就是每次新建一个列表。
# 如果把它写成类属性（写在方法外），就会变成所有对象共用一个列表（16.5.1 有反例）。

# C++ 对比：
#     std::vector<std::string> items;          // 非静态成员：每人一份（对应 self.items）
#     static std::vector<std::string> items;   // 静态成员：全体共享（对应类属性 items）

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 3】每次「类名()」都是一个新对象
# ------------------------------------------------------------------------------
w1 = Basket("王五")
w2 = Basket("王五")             # 参数一样，但仍然是两个不同的对象
print("w1 is w2：", w1 is w2, " id 不同：", id(w1) != id(w2))     # False  True
print("但内容可以相等：", w1.show() == w2.show())                # True

# 「参数相同」不等于「是同一个对象」。想复用对象就把它存进变量，
# 不要把「看起来一样」当成「就是同一个」。

# C++ 对比：
#     Basket w1("王五"), w2("王五");
#     &w1 == &w2   // false，同一个道理：值相等不代表地址相等

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 4】引用赋值：b = a 不会造新对象，两个名字指向同一个
# ------------------------------------------------------------------------------
class Wallet:
    def __init__(self, money=0):
        self.money = money

    def earn(self, n):
        self.money += n


wa = Wallet(100)
wb = wa                         # 只是多了一个名字，没有新建对象
wb.earn(50)
print("wa.money：", wa.money)    # 150  ← 通过 wb 改，wa 也变了
print("wa is wb：", wa is wb)    # True

wc = Wallet(wa.money)           # 这才是真正的「复制一个」
wc.earn(1000)
print("wa.money 仍是：", wa.money)     # 150
print("wc.money：", wc.money)          # 1150

# 这是 Python 里最常见的一类 bug 来源：以为赋值是复制。
# 需要副本就必须显式构造一个新对象（或者用 copy 模块，属进阶内容）。

# C++ 对比：
#     Wallet& wb = wa;            // 引用：两个名字一个对象，等价于 wb = wa
#     Wallet wc = wa;             // 值拷贝：真正的新对象
#     // C++ 的 = 默认是值拷贝（浅拷贝），Python 的 = 永远是「多贴一个标签」。

print("=" * 72)
print("16.3.2 __init__()")
print("=" * 72)

# ------------------------------------------------------------------------------
# 【知识点 5】__init__ 的作用：初始化实例属性，且必须带 self
# ------------------------------------------------------------------------------
# 名字固定：两个下划线开头、两个下划线结尾，叫「魔法方法」，由 Python 自动调用，
# 不需要（也不应该）手动写 obj.__init__(...)。
class User:
    def __init__(self, name, age):
        self.name = name            # 属性在这里「诞生」
        self.age = age
        self.active = True          # 固定的初始状态也可以在这里直接给


u = User("小明", 18)
print("u.name =", u.name, " u.age =", u.age)     # 小明  18
print("属性表：", u.__dict__)       # {'name': '小明', 'age': 18, 'active': True}

# __init__ 里通常只做三件事：接参数、初始化属性、必要的校验。
# 不要在 __init__ 里做耗时操作（读网络、读大文件），否则「造一个对象」就变重了。

# C++ 对比：
#     class User {
#         std::string name; int age; bool active = true;
#     public:
#         User(std::string n, int a) : name(std::move(n)), age(a) {}   // 初始化列表
#     };
#     // C++ 构造函数名必须与类名相同、可重载多个；Python 一律叫 __init__，
#     // 靠默认参数 / 可变参数实现「一个方法应付多种写法」。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 6】参数用于区分对象：位置、关键字、默认值都能用
# ------------------------------------------------------------------------------
class Student:
    def __init__(self, name, sid, grade=1, scores=None):
        self.name = name
        self.sid = sid
        self.grade = grade
        self.scores = [] if scores is None else list(scores)

    def info(self):
        return "{}（{} 年级） 成绩：{}".format(self.name, self.grade, self.scores)


s1 = Student("小明", "2024001")                              # 用默认值
s2 = Student("小红", "2024002", grade=3)                      # 关键字参数
s3 = Student("小刚", "2024003", 2, [88, 92])                  # 位置参数
print(s1.info())    # 小明（1 年级） 成绩：[]
print(s2.info())    # 小红（3 年级） 成绩：[]
print(s3.info())    # 小刚（2 年级） 成绩：[88, 92]

# 参数规则与普通函数完全一样（12.3、13 章）：位置参数在前、默认参数在后，
# 关键字参数可以跳过中间参数。所以「构造对象」和「调函数」的心智模型是同一个。

# C++ 对比：
#     Student(std::string n, std::string id, int g = 1);   // 默认参数同理
#     Student s2("小红", "2024002", 3);
#     // C++ 不支持「按名字传参」（C++20 指定初始化器只针对聚合类型），
#     // 所以参数一多，C++ 常靠「命名构造函数」或 Builder 模式，Python 直接用关键字参数。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 7】__init__ 不应该 return：写了会 TypeError
# ------------------------------------------------------------------------------
class BadInit:
    def __init__(self):
        self.x = 1
        return 5            # 本意可能是想「返回对象」，这是错的


try:
    BadInit()
except TypeError as e:
    print("TypeError:", e)
    # TypeError: __init__() should return None, not 'int'

# 原因：对象在第 1 步就造好了，Python 只需要 __init__ 做初始化，
# 所以它强制要求返回 None（不写 return 就是返回 None）。别在 __init__ 里写 return self。

# C++ 对比：
#     // C++ 的构造函数没有返回类型，也就不能 return 任何值；
#     // Python 用「运行期检查」达到了同样的约束：返回非 None 立刻 TypeError。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 8】漏写 self 的两种典型报错
# ------------------------------------------------------------------------------
class ForgotSelf:
    def __init__(name):         # 漏了 self，name 被当成了「第一个参数」
        print("  这里其实想写 self.name = name")


try:
    ForgotSelf("小明")
except TypeError as e:
    print("构造时报错 -> TypeError:", e)
    # TypeError: ForgotSelf.__init__() takes 1 positional argument but 2 were given

# 解释：定义时只声明了 1 个参数（name），但调用 ForgotSelf("小明") 时
# Python 会先塞一个 self 进来，一共 2 个参数 -> 「多给了一个」。
# 看到 "takes 1 positional argument but 2 were given"，第一反应就该是「漏写 self」。

# 另一种类似报错：方法里忘了写 self.，见 16.2.3 知识点 12（NameError）。

# C++ 对比：
#     // C++ 的构造函数天然知道自己在构造哪个对象，不存在「漏写 this」的问题；
#     // Python 因为 self 是显式参数，才会出现这类「参数个数对不上」的报错。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 9】没有 __init__ 也能实例化
# ------------------------------------------------------------------------------
class Plain:
    pass


p = Plain()
print("没有 __init__ 也能造对象：", type(p).__name__)      # Plain

# 没有 __init__ 时，Python 会沿着继承链找到 object.__init__（什么都不做），
# 所以对象创建成功，但属性表是空的：此时任何属性访问都会 AttributeError。
try:
    print(p.value)
except AttributeError as e:
    print("AttributeError:", e)     # 'Plain' object has no attribute 'value'

# C++ 对比：
#     class Plain {};   // 编译器自动生成默认构造函数，成员未初始化（内置类型是随机值）
#     // Python 里「没有属性」是明确的 AttributeError，不会读到垃圾值——这点比 C++ 安全。

print("=" * 72)
print("16.3.3 对象状态初始化")
print("=" * 72)

# ------------------------------------------------------------------------------
# 【知识点 10】默认值策略：默认参数 + None 哨兵
# ------------------------------------------------------------------------------
# 原则：能给出合理默认值的参数就设默认值，让调用方只写「和默认不同」的部分。
class Config:
    def __init__(self, host, port=8080, retries=3, tags=None):
        self.host = host
        self.port = port
        self.retries = retries
        # 列表/字典这类可变对象不要直接当默认值，用 None 做哨兵，进来再新建
        self.tags = [] if tags is None else list(tags)

    def show(self):
        return "{}:{} retries={} tags={}".format(self.host, self.port, self.retries, self.tags)


c1 = Config("localhost")
c2 = Config("example.com", 443, 5, ["web", "prod"])
print(c1.show())    # localhost:8080 retries=3 tags=[]
print(c2.show())    # example.com:443 retries=5 tags=['web', 'prod']

c1.tags.append("debug")
print("c1 加了 tag：", c1.tags)     # ['debug']
print("c2 没被牵连：", c2.tags)     # ['web', 'prod']

# C++ 对比：
#     Config(std::string h, int p = 8080, std::vector<std::string> t = {});
#     // C++ 默认参数每次调用都重新构造 vector，天然没有「共享默认值」问题；
#     // Python 默认参数只在「定义时」求值一次，可变默认值会被所有调用共享（下面的坑）。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 11】在 __init__ 里做校验：不合法就别让对象诞生
# ------------------------------------------------------------------------------
class Product:
    def __init__(self, name, price, stock=0):
        if not isinstance(name, str) or not name.strip():
            raise ValueError("商品名必须是非空字符串")
        if not isinstance(price, (int, float)):
            raise TypeError("价格必须是数字")
        if price < 0:
            raise ValueError("价格不能为负数：{}".format(price))
        self.name = name.strip()
        self.price = float(price)
        self.stock = stock

    def show(self):
        return "{} ￥{:.2f} 库存 {}".format(self.name, self.price, self.stock)


print(Product("键盘", 199).show())      # 键盘 ￥199.00 库存 0
print(Product("鼠标", 89.5, 10).show()) # 鼠标 ￥89.50 库存 10

for bad_args in [("", 10), ("耳机", -1), ("耳机", "贵")]:
    try:
        Product(*bad_args)
    except (ValueError, TypeError) as e:
        print("构造被拒绝 -> {}: {}".format(type(e).__name__, e))
# 依次输出：ValueError: 商品名必须是非空字符串 / ValueError: 价格不能为负数：-1
#          TypeError: 价格必须是数字

# 这是「构造函数校验」的最大价值：保证「存活下来的对象一定是合法状态」，
# 之后所有方法都不用再防御性地检查 price 是不是负数。

# C++ 对比：
#     Product(std::string n, double p) {
#         if (p < 0) throw std::invalid_argument("价格不能为负数");
#     }
#     // 思路完全一致：构造函数里检查、用异常拒绝非法对象。区别是 C++ 的类型检查在编译期
#     // 就拦掉一部分（"贵" 传不进 double），Python 的类型检查必须自己写 isinstance。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 12】头号坑：可变对象当类属性 / 当默认参数，会被所有对象共享
# ------------------------------------------------------------------------------
class BadCart:
    items = []                  # 类属性：所有对象共用这一个列表！

    def __init__(self, owner):
        self.owner = owner

    def add(self, x):
        self.items.append(x)    # 注意：append 是「改列表内容」，改的是那个共享列表


bc1 = BadCart("张三")
bc2 = BadCart("李四")
bc1.add("苹果")
bc2.add("香蕉")
print("bc1.items：", bc1.items, " bc2.items：", bc2.items)   # 两个都是 ['苹果', '香蕉']
print("是同一个列表吗：", bc1.items is bc2.items)   # True

# 正确写法：把可变容器放进 __init__，让每个对象各拿一份新的。
class GoodCart:
    def __init__(self, owner):
        self.owner = owner
        self.items = []         # 实例属性：每次实例化都新建

    def add(self, x):
        self.items.append(x)


gc1 = GoodCart("张三")
gc2 = GoodCart("李四")
gc1.add("苹果")
gc2.add("香蕉")
print("gc1.items：", gc1.items)     # ['苹果']
print("gc2.items：", gc2.items)     # ['香蕉']

# 为什么 BadCart 会共享？self.items 在实例上找不到时，会去类里找（属性查找顺序），
# 找到类属性后 append 改的就是那一个列表；只有 self.items = ... 这种「赋值」才新建实例属性。
# 同样的坑也存在于函数默认参数 def f(acc=[])（13 章），根因都是「定义时只求值一次」。

# C++ 对比：
#     static std::vector<std::string> items;   // 与 Python 类属性同病：所有人共享
#     // C++ 不会误用 static（必须显式写），Python 的类属性写起来太自然，所以更容易踩。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 13】__str__ 与 __repr__：让 print 出来的东西可读
# ------------------------------------------------------------------------------
class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __str__(self):
        # 给「人」看：print(obj)、str(obj)、"{}".format(obj) 都走这里
        return "({}, {})".format(self.x, self.y)

    def __repr__(self):
        # 给「开发者」看：repr(obj)、以及「列表里打印元素」时走这里
        return "Point(x={}, y={})".format(self.x, self.y)


pt = Point(1, 2)
print("print(pt)：", pt)                # (1, 2)
print("str(pt)：", str(pt))             # (1, 2)
print("repr(pt)：", repr(pt))           # Point(x=1, y=2)
print("放进列表：", [pt, Point(3, 4)])   # [Point(x=1, y=2), Point(x=3, y=4)]

# 只写 __str__ 不写 __repr__ 时，列表里的元素仍然显示成 <Point object at 0x...>；
# 两个都写最保险：__str__ 面向用户，__repr__ 面向调试（只有能力写一个时，优先 __repr__）。

# C++ 对比：
#     std::ostream& operator<<(std::ostream& os, const Point& p) {
#         return os << "(" << p.x << ", " << p.y << ")";
#     }
#     // C++ 靠重载输出运算符，Python 靠实现 __str__ / __repr__ 这两个「魔法方法」，地位类似。

print("=" * 72)
print("本节小结")
print("=" * 72)
print("1. 实例化三步：先造空对象、再把对象作为 self 传给 __init__、最后返回对象；")
print("2. __init__ 只负责初始化，返回值必须是 None，写 return 非 None 会 TypeError；")
print("3. 每次「类名()」都是一个新对象；b = a 只是多一个名字，两个名字共用同一个对象；")
print("4. __init__ 必须带 self（漏写会报 takes 1 positional argument but 2 were given），调用时则不传 self；")
print("5. 构造参数与普通函数规则一致：位置、关键字、默认值都能用，用来区分不同对象；")
print("6. 默认值策略：不可变值可直接当默认值，可变容器用 None 哨兵，在 __init__ 里新建；")
print("7. 可变对象当类属性会被所有实例共享（append 污染全体），容器一律在 __init__ 里初始化；")
print("8. __init__ 里可用 ValueError / TypeError 拒绝非法对象；__str__ 面向 print，__repr__ 面向调试。")
