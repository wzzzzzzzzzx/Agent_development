# -*- coding: utf-8 -*-
"""
================================================================================
第 16 章 面向对象基础
16.5 类级别能力（类属性、类方法、静态方法）
================================================================================
本节包含：
    16.5.1 类属性
    16.5.2 类方法
    16.5.3 静态方法

语法边界说明：
    本节只讲「挂在类上、而不是挂在某个对象上」的三样东西：类属性、类方法、静态方法。
    装饰器只使用 @classmethod 与 @staticmethod 这两个（本章唯一允许的装饰器），
    @property 等其它装饰器不涉及，只在注释里提一句。
    不涉及元类、抽象基类、dataclass、多继承与 MRO（属进阶内容）；
    不涉及文件读写；异常只使用内置的 ValueError / TypeError。
================================================================================
"""

print("=" * 72)
print("16.5.1 类属性")
print("=" * 72)

# ------------------------------------------------------------------------------
# 【知识点 1】类属性：定义在类内、方法外，所有实例共享同一份
# ------------------------------------------------------------------------------
class Dog:
    species = "犬科"            # 类属性：写在方法外面
    legs = 4

    def __init__(self, name):
        self.name = name        # 实例属性：写在 __init__ 里

    def info(self):
        # 方法里读类属性：self.species 也能读到（会去类里找），但推荐 Dog.species
        return "{} 属于 {}，有 {} 条腿".format(self.name, Dog.species, Dog.legs)


d1 = Dog("旺财")
d2 = Dog("大黄")
print(d1.info())        # 旺财 属于 犬科，有 4 条腿
print(d2.info())        # 大黄 属于 犬科，有 4 条腿
print("类属性通过类访问：", Dog.species)        # 犬科
print("实例也能读到：", d1.species)             # 犬科
print("它们读的是同一份吗：", d1.species is Dog.species)    # True

# 关键区别：类属性属于「类」，所有实例共用一份，改类属性 = 全体可见（适合放共享常量、默认配置、计数器）；
# 实例属性属于「对象」，每个对象一份、互不影响（适合放每对象独有、会变化的数据）。

# C++ 对比：
#     class Dog {
#     public:
#         static std::string species;     // 类属性 -> C++ 的静态成员变量
#         int name;                       // 实例属性 -> 非静态成员
#     };
#     // C++ 的静态成员必须在类外定义一次；Python 直接在类体里赋值即可。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 2】实例赋值会「遮蔽」类属性，而不是修改它
# ------------------------------------------------------------------------------
print("改之前：d1 =", d1.species, " d2 =", d2.species, " Dog =", Dog.species)
# 改之前：d1 = 犬科  d2 = 犬科  Dog = 犬科

d1.species = "家犬"          # 注意：这是给 d1 新建了一个「实例属性」
print("d1.species =", d1.species)          # 家犬
print("d2.species =", d2.species)          # 犬科    ← 没变
print("Dog.species =", Dog.species)        # 犬科    ← 没变
print("d1 自己多了一份：", d1.__dict__)     # {'name': '旺财', 'species': '家犬'}
print("d2 没有：", d2.__dict__)             # {'name': '大黄'}

Dog.species = "Canidae"      # 这次才是真正改类属性
print("改类属性后 d1 =", d1.species)       # 家犬    ← 被自己的实例属性挡住了
print("改类属性后 d2 =", d2.species)       # Canidae ← 跟着变

# 属性查找顺序（简化版）：实例属性 -> 类属性 -> 父类属性。
# 所以「实例赋值」只是在本层加了一个同名属性，把上面的挡住了（shadow），并没有改到类。

# C++ 对比：
#     Dog::species = "Canidae";       // 改静态成员：影响所有对象
#     d1.name = "旺财";               // 改非静态成员
#     // C++ 里没有「给对象凭空加一个同名成员」这种操作，
#     // 所以「遮蔽」这个概念只有 Python 才有：类型是动态的，属性表是可生长的。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 3】头号坑：可变对象当类属性 = 所有对象共用一份
# ------------------------------------------------------------------------------
class BuggyCart:
    items = []                   # 类属性是列表 -> 全体共享

    def __init__(self, owner):
        self.owner = owner

    def add(self, x):
        self.items.append(x)     # 改的是那个共享列表


bc1 = BuggyCart("张三")
bc2 = BuggyCart("李四")
bc1.add("苹果")
bc2.add("香蕉")
print("bc1：", bc1.items)        # ['苹果', '香蕉']
print("bc2：", bc2.items)        # ['苹果', '香蕉']
print("共用一份：", bc1.items is bc2.items)     # True


class GoodCart:
    def __init__(self, owner):
        self.owner = owner
        self.items = []          # 实例属性：每次实例化都新建


gc1 = GoodCart("张三")
gc2 = GoodCart("李四")
gc1.items.append("苹果")
gc2.items.append("香蕉")
print("gc1：", gc1.items)        # ['苹果']
print("gc2：", gc2.items)        # ['香蕉']

# 规则：类属性只放「不可变」的共享值（字符串、数字、元组）。
# 列表/字典/set 这类可变容器一律放进 __init__，让每个对象各拿一份。

# C++ 对比：
#     static std::vector<std::string> items;   // 与 Python 类属性同病
#     // C++ 必须显式写 static 才会共享，所以不容易误用；
#     // Python 的类属性只差一行缩进（写在方法外），踩坑概率高得多。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 4】类属性的实用场景：共享计数器与常量表
# ------------------------------------------------------------------------------
class Student:
    count = 0                       # 计数器：所有实例共享
    school = "第一中学"              # 常量式的共享配置
    PASS_LINE = 60                  # 约定：全大写表示「不要改」

    def __init__(self, name, score):
        self.name = name
        self.score = score
        Student.count += 1          # 必须写类名；写 self.count += 1 是错的（见下）
        self.seq = Student.count    # 顺手给个序号

    def is_pass(self):
        return self.score >= Student.PASS_LINE

    def info(self):
        return "#{} {}（{}） {} 分 {}".format(
            self.seq, self.name, Student.school, self.score,
            "及格" if self.is_pass() else "不及格")


s1 = Student("小明", 88)
s2 = Student("小红", 95)
s3 = Student("小刚", 52)
print(s1.info())        # #1 小明（第一中学） 88 分 及格
print(s2.info())        # #2 小红（第一中学） 95 分 及格
print(s3.info())        # #3 小刚（第一中学） 52 分 不及格
print("一共创建了几个学生：", Student.count)      # 3

# 为什么必须写 Student.count += 1？
# 写成 self.count += 1 等价于 self.count = self.count + 1，
# 这是一次「赋值」，会在实例上新建 count 属性（遮蔽类属性），类里的计数器永远是 0。
print("s1 自己有没有 count：", "count" in s1.__dict__)     # False
print("所以类里的计数器才是 3，而不是 0：", Student.count)    # 3

# C++ 对比：
#     class Student {
#     public:
#         static int count;
#         Student(...) { ++count; }       // 直接改静态成员，没有「遮蔽」问题
#     };
#     // C++ 里 ++count 一定改的是那个静态成员（除非你有同名局部变量），
#     // Python 里 self.count += 1 会悄悄退化成「新建实例属性」，这是本节最阴的坑。

print("=" * 72)
print("16.5.2 类方法")
print("=" * 72)

# ------------------------------------------------------------------------------
# 【知识点 5】@classmethod：第一个参数是 cls（类本身），不是 self
# ------------------------------------------------------------------------------
class Temperature:
    unit = "C"                      # 类属性：当前使用的单位

    def __init__(self, value):
        self.value = value

    def show(self):
        return "{}{}".format(self.value, Temperature.unit)

    @classmethod
    def from_fahrenheit(cls, f):
        # cls 就是「调用这个方法的类」，这里用它来构造对象
        return cls((f - 32) * 5 / 9)

    @classmethod
    def set_unit(cls, unit):
        cls.unit = unit             # 通过 cls 改类属性


t = Temperature(100)
print("直接构造：", t.show())                  # 100C
f = Temperature.from_fahrenheit(212)
print("摄氏化后：", f.value)                    # 100.0
print("它也是 Temperature：", type(f).__name__)  # Temperature

Temperature.set_unit("F")
print("改单位后：", t.show())                   # 100F
print("类属性确实变了：", Temperature.unit)      # F

# 类方法的特点：
#   1) 用 @classmethod 装饰（本章唯一允许的装饰器之一）；
#   2) 第一个参数约定叫 cls，Python 自动传入「类」；
#   3) 既能读/改类属性，也能 cls(...) 造对象，但它拿不到任何实例数据。

# C++ 对比：
#     class Temperature {
#     public:
#         static Temperature fromFahrenheit(double f) { return Temperature((f - 32) * 5 / 9); }
#         static void setUnit(std::string u) { unit = u; }
#     };
#     // 作用完全对应：不需要对象就能调用、能访问静态成员。
#     // 差别是 C++ 没有「cls」这个参数，静态成员函数里直接写类名即可。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 6】类方法的经典用法：替代构造器（from_xxx）
# ------------------------------------------------------------------------------
class Date:
    def __init__(self, year, month, day):
        self.year = year
        self.month = month
        self.day = day

    def __str__(self):
        return "{:04d}-{:02d}-{:02d}".format(self.year, self.month, self.day)

    @classmethod
    def from_string(cls, text):
        """'2026-12-18' -> Date(2026, 12, 18)"""
        parts = text.split("-")
        if len(parts) != 3:
            raise ValueError("日期格式必须是 YYYY-MM-DD：{}".format(text))
        year, month, day = [int(p) for p in parts]
        return cls(year, month, day)

    @classmethod
    def from_dict(cls, data):
        return cls(data["year"], data["month"], data["day"])


d1 = Date(2026, 12, 18)
d2 = Date.from_string("2026-12-18")
d3 = Date.from_dict({"year": 2026, "month": 12, "day": 18})
print("直接构造：", d1)         # 2026-12-18
print("从字符串：", d2)         # 2026-12-18
print("从字典：", d3)           # 2026-12-18

try:
    Date.from_string("2026/12/18")
except ValueError as e:
    print("ValueError:", e)     # 日期格式必须是 YYYY-MM-DD：2026/12/18

# 为什么用类方法而不是普通函数？
#   1) 归属清楚：Date.from_string 一眼看出它造的是 Date；
#   2) 支持继承：cls 会自动变成子类（下一知识点），普通函数做不到；
#   3) 校验与构造绑在一起，不会出现「用别的方式绕过校验」的入口。

# C++ 对比：
#     static Date fromString(const std::string& s);   // C++ 的「静态工厂方法」
#     // 这是 C++ 里也常用的写法（比如 std::chrono 的各种构造辅助函数）。
#     // 区别：C++ 的静态工厂返回 Date（写死类型），Python 的 cls 让它自动适配子类。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 7】cls 的威力：子类调用时 cls 是子类
# ------------------------------------------------------------------------------
class DateTime(Date):
    def __init__(self, year, month, day, hour=0):
        super().__init__(year, month, day)
        self.hour = hour

    def __str__(self):
        return "{} {:02d}:00".format(super().__str__(), self.hour)


print("父类调用：", Date.from_string("2026-01-02"))          # 2026-01-02
print("子类调用：", DateTime.from_string("2026-01-02"))      # 2026-01-02 00:00
print("子类调用返回的类型：", type(DateTime.from_string("2026-01-02")).__name__)   # DateTime
print("父类调用返回的类型：", type(Date.from_string("2026-01-02")).__name__)       # Date

# 同一个 from_string 方法，因为 cls 是「实际被调用的那个类」，
# 所以 DateTime.from_string 造出来的是 DateTime，而不是 Date。
# 这就是类方法比「写死类名的普通函数」高明的地方：天然支持继承扩展。

# C++ 对比：
#     // C++ 的静态成员函数没有「当前类」的概念，fromString 里只能写死 Date(...)；
#     // 想在 C++ 里实现「子类返回子类」，通常要用 CRTP（奇异递归模板）或工厂 + 虚函数，
#     // Python 用一个 cls 参数就解决了。

print("=" * 72)
print("16.5.3 静态方法")
print("=" * 72)

# ------------------------------------------------------------------------------
# 【知识点 8】@staticmethod：既不要 self 也不要 cls
# ------------------------------------------------------------------------------
class Validator:
    @staticmethod
    def is_valid_name(name):
        """校验姓名：非空字符串，长度 1~20"""
        return isinstance(name, str) and 1 <= len(name.strip()) <= 20

    @staticmethod
    def normalize(name):
        """去掉首尾空白并统一大小写（与任何对象状态无关）"""
        return name.strip().title()


print("小明 合法吗：", Validator.is_valid_name("小明"))     # True
print("空串合法吗：", Validator.is_valid_name(""))          # False
print("数字合法吗：", Validator.is_valid_name(123))         # False
print("规范化：", Validator.normalize("  alice "))          # Alice

# 静态方法的特点：定义时用 @staticmethod，参数表里没有 self / cls，
# 方法体里拿不到对象也拿不到类，本质上就是「恰好放在类命名空间里的普通函数」。
# 它存在的主要理由是「归属」：把和这个类强相关的工具函数收进类里，避免污染全局名字。

# C++ 对比：
#     class Validator {
#     public:
#         static bool isValidName(const std::string& n);   // 静态成员函数
#     };
#     Validator::isValidName("小明");
#     // 与 Python 的 @staticmethod 完全对应：不需要对象、没有 this。
#     // 区别只是 C++ 的静态成员函数默认就能访问其它静态成员，Python 的静态方法连类都摸不到。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 9】把校验逻辑放进类里，构造时复用
# ------------------------------------------------------------------------------
class Person:
    MAX_NAME_LEN = 20                 # 类常量

    def __init__(self, name, age):
        # 复用静态方法做校验，避免把同一套规则抄两遍
        if not Person.is_valid_name(name):
            raise ValueError("姓名不合法：{!r}".format(name))
        if not isinstance(age, int) or not 0 <= age <= 150:
            raise ValueError("年龄不合法：{!r}".format(age))
        self.name = Person.normalize(name)
        self.age = age

    @staticmethod
    def is_valid_name(name):
        return isinstance(name, str) and 1 <= len(name.strip()) <= Person.MAX_NAME_LEN

    @staticmethod
    def normalize(name):
        return name.strip()

    def __str__(self):
        return "{}（{} 岁）".format(self.name, self.age)


print(Person("  小明  ", 18))        # 小明（18 岁）
for bad in [("", 20), ("小明", 200)]:
    try:
        Person(*bad)
    except ValueError as e:
        print("被拒绝 ->", e)
# 被拒绝 -> 姓名不合法：''
# 被拒绝 -> 年龄不合法：200

# 这样组织的收益：校验规则只有一份，构造与外部检查都能用，
# 而且规则和它服务的类放在一起，读代码时不用满项目找。

# C++ 对比：
#     static bool isValidName(const std::string& n);   // 同理，静态工具函数 + 构造里复用
#     // C++ 更常见的做法是把它做成自由函数放进 namespace；
#     // Python 没有「类内私有命名空间」之外的强约束，所以两种写法都常见。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 10】三种方法怎么选：一张表说清
# ------------------------------------------------------------------------------
#   定义形式                         第一个参数    能访问实例？  能访问类？  典型用途
#   def m(self):                     self         能            通过类名     操作对象数据
#   @classmethod def m(cls):         cls          不能          能           替代构造器、改类属性
#   @staticmethod def m():           无           不能          不能         纯工具函数（校验/转换）
print("实例方法：需要读写 self.xxx 时用")
print("类方法：需要用到「类本身」（造对象、改类属性、支持继承）时用")
print("静态方法：逻辑与类相关、但不需要对象也不需要类时用")

# 判断顺序建议：
#   1) 需要 self 的数据 -> 实例方法；
#   2) 需要 cls 或要提供另一个构造入口 -> 类方法；
#   3) 纯粹的工具逻辑 -> 静态方法（也可以干脆写成模块级函数）。

class Demo:
    kind = "demo"

    def instance_method(self):
        return "实例方法，self.type = " + type(self).__name__

    @classmethod
    def class_method(cls):
        return "类方法，cls.kind = " + cls.kind

    @staticmethod
    def static_method():
        return "静态方法，拿不到 self / cls"


dm = Demo()
print(dm.instance_method())          # 实例方法，self.type = Demo
print(dm.class_method())             # 类方法，cls.kind = demo
print(Demo.class_method())           # 类方法，cls.kind = demo   ← 类也能直接调
print(Demo.static_method())          # 静态方法，拿不到 self / cls
print(dm.static_method())            # 静态方法，拿不到 self / cls

# 注意：类方法/静态方法虽然能通过实例调用，但那样写会让人误以为它依赖实例数据，
# 建议一律用「类名.方法()」的写法，语义更清楚。

# C++ 对比：
#     // C++ 只有两种：成员函数（有 this）与静态成员函数（没有 this）。
#     // Python 多了一个「类方法」，它对应 C++ 里「需要知道当前类型的静态函数」，
#     // C++ 要实现同样效果得靠 CRTP 或模板，语法成本高得多。

print("=" * 72)
print("本节小结")
print("=" * 72)
print("1. 类属性写在类内、方法外，属于类、全体实例共享；实例属性写在 __init__ 里，每个对象一份；")
print("2. 实例给同名属性赋值只会「遮蔽」类属性（新建实例属性），改类属性必须写「类名.属性 = 值」；")
print("3. 在方法里写 self.count += 1 会悄悄变成新建实例属性，类里的计数器永远不动；")
print("4. 类属性只放不可变的共享值（常量、默认配置、计数器），列表/字典必须放进 __init__；")
print("5. @classmethod 的第一个参数是 cls（类本身），能读改类属性、也能 cls(...) 造对象；")
print("6. 类方法最常见的用途是「替代构造器」：Date.from_string / from_dict，归属清晰且能复用校验；")
print("7. cls 会随调用者变化，所以子类调用父类的类方法时造出来的是子类对象，天然支持继承；")
print("8. @staticmethod 无 self 也无 cls，是「放在类里的普通函数」；选择顺序：实例 -> 类 -> 静态。")
