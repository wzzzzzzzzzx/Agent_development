# -*- coding: utf-8 -*-
"""
================================================================================
第 16 章 面向对象基础
16.4 封装、继承与多态入门
================================================================================
本节包含：
    16.4.1 封装思想
    16.4.2 继承基础
    16.4.3 鸭子类型与多态认知

语法边界说明：
    本节是三大特性的「入门」：只讲单继承（多继承与 MRO 属进阶），
    封装只讲 Python 的命名约定（_ 与 __）与 get/set 方法，不讲 @property 装饰器
    （只在注释里提一句）。装饰器除 classmethod / staticmethod 外不使用；
    元类、抽象基类（ABC）、dataclass 均不涉及；只用内置异常，不自定义异常类；
    也不涉及文件读写。
================================================================================
"""

print("=" * 72)
print("16.4.1 封装思想")
print("=" * 72)

# ------------------------------------------------------------------------------
# 【知识点 1】不封装会出什么事，封装又想解决什么
# ------------------------------------------------------------------------------
class NaiveAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance


na = NaiveAccount("张三", 1000.0)
na.balance = -99999              # 外部随手一改，余额成了负数，程序不吭声
print("余额被改成：", na.balance)          # -99999
na.balance = "很多钱"                     # 类型也能随便换
print("甚至变成字符串：", na.balance)      # 很多钱

# 三条硬理由说明为什么不该这样：
#   1) 不变式（余额 >= 0）被破坏，之后每个方法都不敢相信这个值；
#   2) 字段被十几处代码直接写，出 bug 时查不到源头；
#   3) 以后想把余额改存「分」，所有直接访问的地方都得改。
# 封装 = 把内部数据藏起来 + 只暴露受控的入口。

# C++ 对比：
#     class NaiveAccount { public: double balance; };   // 全 public，同样毫无保护
#     // C++ 的正确写法是 private 成员 + public 的 get/set；
#     // Python 没有 private 关键字，只能靠「命名约定 + 提供方法」达到同样效果。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 2】单下划线 _name：约定「内部用，别碰」
# ------------------------------------------------------------------------------
class Account:
    def __init__(self, owner, balance=0.0):
        self._owner = owner         # 约定：内部/子类可用，外部别碰
        self._balance = balance
        self._history = []

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("存款金额必须为正：{}".format(amount))
        self._balance += amount
        self._history.append(("存入", amount))
        return self._balance

    def get_balance(self):
        return self._balance


acc = Account("张三", 100.0)
acc.deposit(50)
print("余额：", acc.get_balance())          # 150.0
print("下划线属性照样能读：", acc._balance)  # 150.0 ← 能读，但「不该」读
acc._balance = -1                          # 也能改，Python 不拦
print("于是又能破坏它：", acc.get_balance())    # -1

# 单下划线的三重含义（PEP 8）：
#   1) 对人的约定：这是内部实现，外部不要依赖；2) from 模块 import * 不会导入它；
#   3) 运行期没有任何强制力，纯靠自觉与代码审查。

# C++ 对比：
#     class Account { protected: std::string owner; double balance; };
#     // C++ 的 protected 由编译器强制，Python 的 _ 只是「君子协定」。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 3】双下划线 __name：名称改写（name mangling）
# ------------------------------------------------------------------------------
class Vault:
    def __init__(self, code):
        self.__code = code          # 实际存成了 _Vault__code

    def check(self, guess):
        return guess == self.__code


v = Vault("8888")
print("校验：", v.check("8888"))        # True

try:
    print(v.__code)                    # 从外面直接访问不到
except AttributeError as e:
    print("AttributeError:", e)        # 'Vault' object has no attribute '__code'

print("它被改名成了：", [n for n in dir(v) if "code" in n])    # ['_Vault__code']
print("硬要访问也能拿到：", v._Vault__code)                    # 8888

# 规则：类体里所有「双下划线开头、非双下划线结尾」的名字都会变成 _类名__名字。
# 用途不是安全，而是：1) 避免子类无意中覆盖父类的内部属性；2) 明确告诉外部「别用」。
# 记住：Python 没有真正的私有，只有「越来越不方便」。

# C++ 对比：
#     class Vault { private: std::string code; };   // 编译器强制，外部访问直接编译失败
#     // Python 的 __ 只是改名，v._Vault__code 依然能取到——它防「误用」，不防「恶意」。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 4】get / set 方法：把「改状态」变成一次受控操作
# ------------------------------------------------------------------------------
class SafeAccount:
    def __init__(self, owner, balance=0.0):
        self._owner = owner
        self._balance = 0.0
        self.set_balance(balance)       # 初始化也走校验，保证对象一出生就合法

    def get_balance(self):
        return self._balance

    def set_balance(self, value):
        if not isinstance(value, (int, float)):
            raise TypeError("余额必须是数字")
        if value < 0:
            raise ValueError("余额不能为负：{}".format(value))
        self._balance = value

    def deposit(self, amount):
        self.set_balance(self._balance + amount)
        return self._balance

    def withdraw(self, amount):
        self.set_balance(self._balance - amount)
        return self._balance


sa = SafeAccount("李四", 500)
print("初始余额：", sa.get_balance())        # 500
print("存 200 后：", sa.deposit(200))        # 700
print("取 100 后：", sa.withdraw(100))       # 600

for bad in [-1, "一千"]:
    try:
        sa.set_balance(bad)
    except (ValueError, TypeError) as e:
        print("被拒绝 -> {}: {}".format(type(e).__name__, e))
# 被拒绝 -> ValueError: 余额不能为负：-1
# 被拒绝 -> TypeError: 余额必须是数字

try:
    sa.withdraw(99999)              # 600 - 99999 -> 负数 -> 被 set_balance 拦住
except ValueError as e:
    print("取款失败 ->", e)          # 取款失败 -> 余额不能为负：-99399
print("失败后余额没变：", sa.get_balance())     # 600

# 收益：所有修改都必须经过 set_balance，校验只写一遍；而且校验在赋值之前，
# 「失败的修改不会留下半个状态」。更好的做法是直接用业务方法名
# （deposit / withdraw 比裸的 set_balance 更能表达意图）。
# 进阶提示：@property 装饰器能让 acc.balance 这样的访问背后自动走 get/set，本章不展开。

# C++ 对比：
#     void set_balance(double v) { if (v < 0) throw std::invalid_argument("余额不能为负"); balance = v; }
#     // 完全一样的套路：private 成员 + public 的 get/set。C++ 里更常用「语义化方法 + 构造校验」。

print("=" * 72)
print("16.4.2 继承基础")
print("=" * 72)

# ------------------------------------------------------------------------------
# 【知识点 5】继承语法 class 子类(父类):，子类只写差异
# ------------------------------------------------------------------------------
class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        return "……（不会说话）"

    def intro(self):
        return "我是{}，我说{}".format(self.name, self.speak())


class Dog(Animal):              # Dog 继承 Animal，白拿 name 与 intro
    def speak(self):            # 重写父类方法
        return "汪汪"

    def fetch(self):            # 子类新增的方法
        return "{} 去捡球".format(self.name)


d = Dog("旺财")
print("d.name：", d.name)               # 旺财   ← 父类 __init__ 给的
print("d.intro()：", d.intro())         # 我是旺财，我说汪汪
print("d.fetch()：", d.fetch())         # 旺财 去捡球
print("d 是 Animal 吗：", isinstance(d, Animal))    # True

# 注意 intro：它写在父类里，却调到了子类的 speak。
# 父类代码里写 self.xxx()，实际执行哪个版本由「对象是谁」决定——这就是多态的基础。

# C++ 对比：
#     class Dog : public Animal {     // public 继承必须显式写出
#     public:
#         std::string speak() override { return "汪汪"; }
#     };
#     // Python 的 class Dog(Animal) 默认就是 public 继承，没有 private/protected 继承。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 6】super().__init__()：子类自己初始化时，先让父类干它的活
# ------------------------------------------------------------------------------
class Cat(Animal):
    def __init__(self, name, color):
        super().__init__(name)          # 先调父类构造，拿到 self.name
        self.color = color              # 再补自己的属性

    def speak(self):
        return "喵"


class GuideDog(Dog):
    def __init__(self, name, skill):
        super().__init__(name)          # 跨两层也一样：Dog 的构造又会调 Animal 的
        self.skill = skill

    def work(self):
        return "{} 正在执行任务：{}".format(self.name, self.skill)


c = Cat("咪咪", "橘色")
print("c.name =", c.name, " c.color =", c.color)     # 咪咪  橘色
print("c.intro()：", c.intro())                       # 我是咪咪，我说喵

gd = GuideDog("小黑", "带路")
print(gd.work())                    # 小黑 正在执行任务：带路
print("还能调父类的方法：", gd.speak())     # 汪汪

# 为什么必须写 super().__init__(name)？
# 一旦子类自己定义了 __init__，父类的 __init__ 就不会自动执行，
# 而 self.name 是在父类 __init__ 里创建的——不调用就没有这个属性（知识点 11 演示后果）。

# C++ 对比：
#     Cat(std::string n, std::string col) : Animal(n), color(col) {}   // 初始化列表调基类构造
#     // C++ 是「必须」调（不写就调基类的默认构造，没有则编译失败）；
#     // Python 是「自觉」调，忘了不报错，直到访问缺失属性才炸。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 7】方法重写：完全替换，或在父类版本上叠加
# ------------------------------------------------------------------------------
class Puppy(Dog):
    def speak(self):
        return super().speak() + "（奶声奶气）"      # 叠加父类实现


class RobotDog(Dog):
    def speak(self):
        return "嘀——汪"                              # 完全替换


p = Puppy("豆豆")
r = RobotDog("机械汪")
print("Puppy.speak：", p.speak())          # 汪汪（奶声奶气）
print("RobotDog.speak：", r.speak())       # 嘀——汪
print("intro 仍然继承自父类：", p.intro(), "/", r.intro())
# intro 仍然继承自父类： 我是豆豆，我说汪汪（奶声奶气） / 我是机械汪，我说嘀——汪

# 重写规则：方法名相同即可，Python 不检查签名是否一致（要小心）。
# 想复用父类逻辑就 super().method()，想彻底换掉就直接写新实现。

# C++ 对比：
#     // C++ 里基类方法声明为 virtual，子类同名同签名方法才会覆盖；override 关键字可让编译器检查。
#     // Python 没有 override 检查：拼错名字不会报错，只会「新增一个方法」而原方法照旧生效。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 8】isinstance / issubclass：判断「是不是这种类型」
# ------------------------------------------------------------------------------
print("isinstance(d, Dog)：", isinstance(d, Dog))            # True
print("isinstance(d, Animal)：", isinstance(d, Animal))      # True  ← 子类对象也是父类类型
print("isinstance(d, object)：", isinstance(d, object))      # True
print("issubclass(Dog, Animal)：", issubclass(Dog, Animal))  # True
print("issubclass(Animal, Dog)：", issubclass(Animal, Dog))  # False
print("是 Dog 或 Cat 吗：", isinstance(d, (Dog, Cat)))        # True（元组可以一次判多个）

# isinstance 沿继承链向上查，所以子类对象同时属于子类与所有祖先类。
# 反例：子类不写 __init__ 也能用，因为构造是从父类继承来的——
class Bird(Animal):
    pass


bird = Bird("小黄")
print("bird.intro()：", bird.intro())     # 我是小黄，我说……（不会说话）

# C++ 对比：
#     dynamic_cast<Animal*>(ptr)          // 运行期类型检查，要求有多态基类
#     std::is_base_of_v<Animal, Dog>      // 编译期判断继承关系
#     // Python 的 isinstance / issubclass 都是运行期、且对鸭子类型友好；
#     // C++ 的 dynamic_cast 依赖 RTTI，成本更高，一般能用虚函数就不用它。

print("=" * 72)
print("16.4.3 鸭子类型与多态认知")
print("=" * 72)

# ------------------------------------------------------------------------------
# 【知识点 9】多态：同一个方法名，不同对象给出不同结果
# ------------------------------------------------------------------------------
class Duck:
    def __init__(self, name):
        self.name = name

    def speak(self):
        return "嘎嘎"


class Cow:
    def __init__(self, name):
        self.name = name

    def speak(self):
        return "哞——"


for a in [Dog("旺财"), Cat("咪咪", "橘色"), Duck("唐老鸭"), Cow("奶牛")]:
    print("  {} 说：{}".format(a.name, a.speak()))
#   旺财 说：汪汪
#   咪咪 说：喵
#   唐老鸭 说：嘎嘎
#   奶牛 说：哞——

# 循环里的代码只认「有个 speak() 方法」，不关心对象属于哪个类。
# 这就是多态：调用代码不变，行为由「实际是哪个对象」决定。

# C++ 对比：
#     struct Animal { virtual std::string speak() const = 0; virtual ~Animal() = default; };
#     for (auto* a : animals) a->speak();     // 必须有共同基类 + 虚函数，通过虚表分派
#     // Python 不需要共同基类：只要有 speak 方法就能塞进同一个循环（下一知识点）。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 10】鸭子类型：不看血缘，只看「会不会这个动作」
# ------------------------------------------------------------------------------
# 「走起来像鸭子、叫起来像鸭子，那它就是鸭子。」
# Python 里就是：只要有 speak()，就能被同一段代码当作「会说话的东西」处理。
class Robot:
    def __init__(self, model):
        self.model = model

    def speak(self):
        return "嘀嘀嘀"


class Loudspeaker:
    def __init__(self, text):
        self.text = text

    def speak(self):
        return self.text


for x in [Dog("旺财"), Robot("R2"), Loudspeaker("全场安静")]:
    print("  ", x.speak())
#    汪汪
#    嘀嘀嘀
#    全场安静

# 这三个类的共同祖先只有 object，彼此没有任何继承关系，
# 但都能被同一个 for 循环处理——因为循环只依赖「speak 存在」。
# 代价：如果谁没有 speak，要到运行时才 AttributeError（所以测试很重要）。

# C++ 对比：
#     // C++ 是「名义类型系统」：多态必须显式继承 + 虚函数；
#     // 想做到「只看接口不看继承」，得用模板（编译期鸭子类型）：
#     template <class T> void shout(const T& x) { std::cout << x.speak(); }
#     // 模板在编译期检查「有没有 speak」，Python 在运行期检查——本质是同一个思路。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 11】错误示范 + 用 hasattr 做「协议判断」
# ------------------------------------------------------------------------------
class BadDog(Animal):
    def __init__(self, kind="狗"):
        self.kind = kind           # 忘了 super().__init__(name)，name 根本没被创建


bad = BadDog()
print("对象造出来了，kind =", bad.kind)        # 狗
try:
    print(bad.intro())                        # intro 里要用 self.name
except AttributeError as e:
    print("用的时候才炸 ->", e)                # 'BadDog' object has no attribute 'name'
print("可用 hasattr 自检：", hasattr(bad, "name"))     # False

# 排查清单：子类一旦自己写 __init__，第一行就该是 super().__init__(...)。


def describe(obj):
    # 优先用「协议」：有 speak 就让它说；确实需要区分类型时才用 isinstance
    if hasattr(obj, "speak"):
        return "会说话：" + obj.speak()
    if isinstance(obj, (int, float)):
        return "一个数字：{}".format(obj)
    return "不认识的对象：{}".format(type(obj).__name__)


print(describe(Dog("旺财")))     # 会说话：汪汪
print(describe(3.14))            # 一个数字：3.14
print(describe([1, 2]))          # 不认识的对象：list

# 经验：能用「有没有这个方法」就不用 isinstance，
# 否则每新增一种类型都得回来改 if 分支。

# C++ 对比：
#     // C++ 里对应的坏味道是「一串 dynamic_cast + if」；
#     // 正确做法同样是面向接口编程：定义虚函数，让对象自己决定行为。
#     // 而忘了调基类构造在 C++ 里是编译错误，比 Python 的「运行时才炸」更早暴露问题。

print("=" * 72)
print("本节小结")
print("=" * 72)
print("1. 封装 = 隐藏内部状态 + 只暴露受控入口；Python 靠 _name / __name 约定 + get/set 方法实现；")
print("2. 单下划线是「别碰」的君子协定，双下划线会被改名为 _类名__名字；都能绕过，但越来越不方便；")
print("3. 好接口优先业务动作（deposit / withdraw）而不是裸的 set_balance，校验只写一遍且失败不留半状态；")
print("4. 继承写 class 子类(父类):，子类只写差异，公共逻辑留在父类；不写 __init__ 就自动继承父类构造；")
print("5. 子类自定义 __init__ 时必须先 super().__init__(...)，否则父类属性不存在（运行时才报错）；")
print("6. 方法重写：想叠加父类行为用 super().方法()，想彻底替换就直接写同名方法；Python 不检查签名；")
print("7. isinstance 沿继承链判断、issubclass 判断类之间关系；能用「有没有这个方法」就别写类型判断；")
print("8. 鸭子类型 = 只看行为不看血缘：没有共同父类也能被同一段代码处理，代价是错误暴露在运行期。")
