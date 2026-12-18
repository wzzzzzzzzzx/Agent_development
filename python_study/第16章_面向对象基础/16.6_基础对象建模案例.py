# -*- coding: utf-8 -*-
"""
================================================================================
第 16 章 面向对象基础
16.6 基础对象建模案例
================================================================================
本节包含：
    16.6.1 学生类设计
    16.6.2 商品类设计
    16.6.3 银行账户类设计

语法边界说明：
    本节是第 16 章的收口练习，只用本章讲过的能力：
    class、__init__、实例方法、__str__、继承、类属性、@classmethod / @staticmethod、
    try/except 与内置异常。
    不使用 @property（只用注释提一句）、不用其它装饰器、不用元类 / 抽象基类 / dataclass，
    不涉及文件读写与数据库，所有数据都在内存里现造现算。
================================================================================
"""

print("=" * 72)
print("16.6.1 学生类设计")
print("=" * 72)

# ------------------------------------------------------------------------------
# 【知识点 1】先设计，再写代码：属性与方法各是什么
# ------------------------------------------------------------------------------
# 需求：一个学生有姓名、学号、若干次成绩，需要能加成绩、算平均分与最高分、
#       判断是否及格，并且 print 出来要能看懂。
# 设计：
#   属性（状态）：name、sid、scores
#   方法（行为）：add_score、average、highest、is_pass、__str__
class Student:
    PASS_LINE = 60                  # 类属性：及格线（共享常量）

    def __init__(self, name, sid, scores=None):
        self.name = name
        self.sid = sid
        # 可变容器一律在 __init__ 里新建（16.3、16.5 的坑）
        self.scores = list(scores) if scores else []

    def add_score(self, score):
        if not isinstance(score, (int, float)):
            raise TypeError("成绩必须是数字：{!r}".format(score))
        if not 0 <= score <= 100:
            raise ValueError("成绩必须在 0~100：{}".format(score))
        self.scores.append(score)

    def average(self):
        # 边界：没有成绩时不能除零
        return sum(self.scores) / len(self.scores) if self.scores else 0.0

    def highest(self):
        return max(self.scores) if self.scores else None

    def is_pass(self):
        return self.average() >= Student.PASS_LINE

    def __str__(self):
        return "{}（{}） 成绩{} 平均{:.1f} 最高{} {}".format(
            self.name, self.sid, self.scores, self.average(), self.highest(),
            "及格" if self.is_pass() else "不及格")


# C++ 对比：
#     class Student {
#         static constexpr int PASS_LINE = 60;      // 类常量
#         std::string name, sid;
#         std::vector<double> scores;
#     public:
#         Student(std::string n, std::string s, std::vector<double> sc = {});
#     };
#     // 属性/方法的设计思路完全一致；差别仍是「属性在哪声明」：
#     // C++ 在类体里声明，Python 在 __init__ 里现造（所以设计文档更重要）。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 2】用多个对象演示：每个对象的状态各自独立
# ------------------------------------------------------------------------------
s1 = Student("小明", "2024001", [88, 92, 79])
s2 = Student("小红", "2024002")                 # 没有初始成绩
s3 = Student("小刚", "2024003", [58, 62, 55])

s1.add_score(95)                                # 只给小明加一次成绩
print(s1)       # 小明（2024001） 成绩[88, 92, 79, 95] 平均88.5 最高95 及格
print(s2)       # 小红（2024002） 成绩[] 平均0.0 最高None 不及格
print(s3)       # 小刚（2024003） 成绩[58, 62, 55] 平均58.3 最高62 不及格

print("小明平均分：", round(s1.average(), 2))    # 88.5
print("小红最高分（无成绩）：", s2.highest())     # None
print("小红及格吗：", s2.is_pass())              # False
print("两个学生的 scores 是同一个列表吗：", s1.scores is s2.scores)     # False

# 三个对象互不影响：加成绩只改自己那一份，及格判定各算各的。
# 边界情况（空成绩）也没有崩：average 返回 0.0、highest 返回 None，
# 这就是「设计时先想清楚空状态」的价值。

# C++ 对比：
#     Student s1("小明", "2024001", {88, 92, 79});
#     s1.addScore(95);
#     // 与 C++ 几乎逐行对应。注意 C++ 的 max() 对空 vector 是未定义行为，
#     // 所以「空成绩」这种边界在 C++ 里更需要提前判空（Python 里同样要，但不会崩得那么隐蔽）。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 3】非法数据要拦在门口：异常演示
# ------------------------------------------------------------------------------
for bad in [120, -5, "九十"]:
    try:
        s1.add_score(bad)
    except (ValueError, TypeError) as e:
        print("被拒绝 -> {}: {}".format(type(e).__name__, e))
# 被拒绝 -> ValueError: 成绩必须在 0~100：120
# 被拒绝 -> ValueError: 成绩必须在 0~100：-5
# 被拒绝 -> TypeError: 成绩必须是数字：'九十'
print("非法操作后成绩没有被污染：", s1.scores)     # [88, 92, 79, 95]

# 校验放在「唯一入口」（add_score）里，对象就不可能进入非法状态。
# 若允许外部直接 s1.scores.append(999)，这套保护就白做了——这就是封装的意义（16.4）。

# C++ 对比：
#     void addScore(double s) { if (s < 0 || s > 100) throw std::out_of_range("成绩越界"); scores.push_back(s); }
#     // 同样的「唯一入口 + 抛异常」策略。C++ 里 scores 若是 private，外部根本改不到，
#     // 这一层保护由编译器保证；Python 靠「不暴露 scores 的直接写入口」这种约定。

print("=" * 72)
print("16.6.2 商品类设计")
print("=" * 72)

# ------------------------------------------------------------------------------
# 【知识点 4】商品类：名称、单价、库存，构造时全部校验
# ------------------------------------------------------------------------------
class Product:
    def __init__(self, name, price, stock=0):
        if not isinstance(name, str) or not name.strip():
            raise ValueError("商品名必须是非空字符串")
        if not isinstance(price, (int, float)) or price < 0:
            raise ValueError("单价必须是非负数字：{!r}".format(price))
        if not isinstance(stock, int) or stock < 0:
            raise ValueError("库存必须是非负整数：{!r}".format(stock))
        self.name = name.strip()
        self.price = float(price)
        self.stock = stock

    def restock(self, count):
        """入库：增加库存"""
        if not isinstance(count, int) or count <= 0:
            raise ValueError("入库数量必须是正整数：{!r}".format(count))
        self.stock += count
        return self.stock

    def sell(self, count):
        """出库：库存不足时抛异常，且不改变任何状态"""
        if not isinstance(count, int) or count <= 0:
            raise ValueError("出库数量必须是正整数：{!r}".format(count))
        if count > self.stock:
            raise ValueError("库存不足：{} 只剩 {} 件，要卖 {} 件".format(
                self.name, self.stock, count))
        self.stock -= count
        return self.stock

    def total_value(self):
        """库存总价值 = 单价 × 库存"""
        return round(self.price * self.stock, 2)

    def discount(self, rate):
        """打折：rate 为折扣率，例如 0.8 表示八折"""
        if not isinstance(rate, (int, float)) or not 0 < rate <= 1:
            raise ValueError("折扣率必须在 (0, 1] 之间：{!r}".format(rate))
        self.price = round(self.price * rate, 2)
        return self.price

    def __str__(self):
        return "{} ￥{:.2f} 库存{} 总价值￥{:.2f}".format(
            self.name, self.price, self.stock, self.total_value())


p1 = Product("机械键盘", 399, 10)
p2 = Product("无线鼠标", 129.0, 25)
print(p1)       # 机械键盘 ￥399.00 库存10 总价值￥3990.00
print(p2)       # 无线鼠标 ￥129.00 库存25 总价值￥3225.00

# C++ 对比：
#     class Product {
#         std::string name_; double price_; int stock_;
#     public:
#         Product(std::string n, double p, int s = 0) : name_(std::move(n)), price_(p), stock_(s) {
#             if (p < 0 || s < 0) throw std::invalid_argument("单价/库存不能为负");
#         }
#     };
#     // 校验位置一致；C++ 通常还会把成员设为 private 并加 const 方法，
#     // Python 用 _name 约定 + 只暴露语义化方法来达到同样目的。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 5】入库、出库：失败时状态一点都不能变
# ------------------------------------------------------------------------------
print("入库前：", p1.stock, "件")          # 入库前： 10 件
print("入库 5 件后：", p1.restock(5))       # 15
print("卖掉 3 件后：", p1.sell(3))          # 12
print("当前库存：", p1.stock)               # 12

try:
    p1.sell(100)                           # 库存不够
except ValueError as e:
    print("卖出失败 ->", e)                 # 卖出失败 -> 库存不足：机械键盘 只剩 12 件，要卖 100 件
print("失败后库存没变：", p1.stock)          # 12

for bad in [0, -1]:
    try:
        p1.restock(bad)
    except ValueError as e:
        print("入库被拒绝 ->", e)
# 入库被拒绝 -> 入库数量必须是正整数：0
# 入库被拒绝 -> 入库数量必须是正整数：-1

# 关键在于「先检查、后修改」：所有 raise 都在 self.stock -= count 之前，
# 所以异常抛出时对象状态保持原样，不会出现「扣了一半」的脏数据。

# C++ 对比：
#     void sell(int n) {
#         if (n > stock_) throw std::runtime_error("库存不足");   // 先检查
#         stock_ -= n;                                           // 后修改
#     }
#     // 这是「强异常安全」的基本写法，两种语言完全一致。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 6】总价值与打折：两个商品互不影响
# ------------------------------------------------------------------------------
print("p1 总价值：", p1.total_value())       # 4788.0
print("p2 总价值：", p2.total_value())       # 3225.0

print("p1 打八折后单价：", p1.discount(0.8))   # 319.2
print("p1 折后总价值：", p1.total_value())     # 3830.4
print("p2 完全没被影响：", p2.price, p2.total_value())     # 129.0 3225.0
print("p1 与 p2 是不同对象：", p1 is not p2)                # True

try:
    p1.discount(1.5)                        # 折扣率超过 1
except ValueError as e:
    print("打折被拒绝 ->", e)                # 打折被拒绝 -> 折扣率必须在 (0, 1] 之间：1.5

print("非法打折后单价没变：", p1.price)      # 319.2

# 注意 round 的使用：金额算完统一保留 2 位，避免 319.20000000000005 这种尾巴。
# 真正做金融计算要用 decimal 模块（进阶内容），本例只演示建模结构。

# C++ 对比：
#     double totalValue() const { return price * stock; }
#     void discount(double rate) {
#         if (rate <= 0 || rate > 1) throw std::invalid_argument("折扣率非法");
#         price = std::round(price * rate * 100) / 100;
#     }
#     // C++ 里同样要手动处理「保留两位」；浮点误差问题在两种语言里一模一样。

print("=" * 72)
print("16.6.3 银行账户类设计")
print("=" * 72)

# ------------------------------------------------------------------------------
# 【知识点 7】账户类：户名、余额、交易记录
# ------------------------------------------------------------------------------
class BankAccount:
    def __init__(self, owner, balance=0.0):
        if not isinstance(owner, str) or not owner.strip():
            raise ValueError("户名必须是非空字符串")
        self._owner = owner.strip()        # 内部数据用单下划线（16.4 的约定）
        self._balance = 0.0
        self._history = []                 # 交易记录：每笔一个元组
        if balance:                        # 开户就存钱，也走 deposit 的校验
            self.deposit(balance, note="开户存入")

    # ---------- 只读查询 ----------
    def get_owner(self):
        return self._owner

    def get_balance(self):
        return round(self._balance, 2)

    def get_history(self):
        return list(self._history)         # 返回副本，防止外部改内部记录

    # ---------- 写操作 ----------
    def deposit(self, amount, note="存款"):
        if not isinstance(amount, (int, float)):
            raise TypeError("金额必须是数字：{!r}".format(amount))
        if amount <= 0:
            raise ValueError("存款金额必须为正：{}".format(amount))
        self._balance += amount
        self._history.append((note, amount, self._balance))

    def withdraw(self, amount, note="取款"):
        if not isinstance(amount, (int, float)):
            raise TypeError("金额必须是数字：{!r}".format(amount))
        if amount <= 0:
            raise ValueError("取款金额必须为正：{}".format(amount))
        if amount > self._balance:
            raise ValueError("余额不足：当前 {:.2f}，需取 {:.2f}".format(self._balance, amount))
        self._balance -= amount
        self._history.append((note, -amount, self._balance))

    def print_history(self):
        if not self._history:
            print("  （暂无交易记录）")
            return
        print("  {} 的交易流水：".format(self._owner))
        for i, (note, amount, after) in enumerate(self._history, 1):
            print("    {}. {} {:>+9.2f}  余额 {:>9.2f}".format(i, note, amount, after))

    def __str__(self):
        return "{} 的账户，余额 ￥{:.2f}，共 {} 笔交易".format(
            self._owner, self._balance, len(self._history))


# C++ 对比：
#     class BankAccount {
#         std::string owner_; double balance_ = 0; std::vector<Record> history_;
#     public:
#         void deposit(double x);            // 声明在这里
#         double balance() const { return balance_; }
#     };
#     // 结构一致。差别：Python 用 _ 前缀表达「内部」，C++ 用 private；
#     // Python 的 get_history 返回 list(...) 副本，C++ 通常返回 const 引用避免拷贝，
#     // 但那样外部只读不改，安全性由 const 保证。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 8】存款、取款与异常路径
# ------------------------------------------------------------------------------
acc1 = BankAccount("张三", 1000)
acc2 = BankAccount("李四")              # 不存钱，余额 0
print(acc1)      # 张三 的账户，余额 ￥1000.00，共 1 笔交易
print(acc2)      # 李四 的账户，余额 ￥0.00，共 0 笔交易

acc1.deposit(500, note="工资")
acc1.withdraw(300)
print("张三余额：", acc1.get_balance())      # 1200.0

try:
    acc1.withdraw(99999)                    # 余额不足
except ValueError as e:
    print("取款失败 ->", e)                  # 取款失败 -> 余额不足：当前 1200.00，需取 99999.00
print("失败后余额没变：", acc1.get_balance())     # 1200.0
print("失败的那笔没有写进流水：", len(acc1.get_history()))    # 3

try:
    acc2.withdraw(1)                        # 0 元账户取 1 元
except ValueError as e:
    print("李四取款失败 ->", e)              # 李四取款失败 -> 余额不足：当前 0.00，需取 1.00

for bad in [0, -100]:
    try:
        acc1.deposit(bad)
    except ValueError as e:
        print("存款被拒绝 ->", e)
# 存款被拒绝 -> 存款金额必须为正：0
# 存款被拒绝 -> 存款金额必须为正：-100

try:
    BankAccount("")                         # 非法户名
except ValueError as e:
    print("开户被拒绝 ->", e)                # 开户被拒绝 -> 户名必须是非空字符串

# 观察「强异常安全」：每笔失败的交易都既不改变余额、也不写入流水，
# 所以「余额 = 流水各笔之和」这个不变式永远成立。

# C++ 对比：
#     void withdraw(double x) {
#         if (x > balance_) throw std::runtime_error("余额不足");
#         balance_ -= x; history_.push_back({-x, balance_});
#     }
#     // 一致：先校验、再改状态、最后记账。异常安全的关键就是「校验必须在任何修改之前」。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 9】一个完整的小型演练：查询 + 打印流水 + 汇总
# ------------------------------------------------------------------------------
acc1.deposit(200, note="报销")
acc1.withdraw(50, note="午饭")
acc2.deposit(88.8)

print("---------- 流水 ----------")
acc1.print_history()
#   张三 的交易流水：
#     1. 开户存入  +1000.00  余额   1000.00
#     2. 工资   +500.00  余额   1500.00
#     3. 取款   -300.00  余额   1200.00
#     4. 报销   +200.00  余额   1400.00
#     5. 午饭    -50.00  余额   1350.00
acc2.print_history()
#   李四 的交易流水：
#     1. 存款    +88.80  余额     88.80

print("---------- 汇总 ----------")
total = 0.0
for acc in [acc1, acc2]:
    print("  {}  余额 {:>9.2f}  交易 {} 笔".format(
        acc.get_owner(), acc.get_balance(), len(acc.get_history())))
    total += acc.get_balance()
print("  两个账户总余额：{:.2f}".format(total))
#   张三  余额   1350.00  交易 5 笔
#   李四  余额     88.80  交易 1 笔
#   两个账户总余额：1438.80

# 自检：用「流水求和」验证「余额」没有算错——这是对象设计里最值得写的一种断言。
for acc in [acc1, acc2]:
    checksum = sum(item[1] for item in acc.get_history())
    print("  {} 余额与流水一致：{}".format(acc.get_owner(), round(checksum, 2) == acc.get_balance()))
#   张三 余额与流水一致：True
#   李四 余额与流水一致：True

print("---------- 设计小结 ----------")
print("1) 属性私有化（_xxx），只暴露 get / 语义化方法，外部改不到内部状态；")
print("2) 每个写操作都先校验再修改，失败时余额与流水都不变（强异常安全）；")
print("3) 查询方法返回副本（get_history 用 list(...)），防止外部绕过封装改内部数据；")
print("4) 交易记录用「(说明, 金额, 余额快照)」三元组，既能打印流水，也能做对账自检。")

# C++ 对比：
#     // C++ 里同样的设计会用 private + const 方法：
#     const std::vector<Record>& history() const { return history_; }   // 只读引用
#     // const 让外部「看得到但改不了」，比 Python 的「返回副本」更省内存；
#     // Python 的 list(...) 是深一层的列表拷贝，代价小、写法直观，是常见折中。
#     // 另外 C++ 若用 operator<< 打印，等价于本节的 __str__ + print_history。

print("=" * 72)
print("本节小结")
print("=" * 72)
print("1. 建模第一步是「设计」：先列出属性（状态）与方法（行为），再动手写 class；")
print("2. 构造里统一校验（类型 + 取值），让对象一出生就合法，后续方法就不用反复防御；")
print("3. 凡是「改状态」的方法都要「先校验、后修改」，异常时对象状态保持原样；")
print("4. 可变容器（成绩列表、交易记录）必须在 __init__ 里新建，绝不能写成类属性；")
print("5. 边界情况要提前想：空成绩列表不能除零、最高分返回 None、0 元账户不能取款；")
print("6. __str__ 让对象能被直接 print，输出里带关键状态，调试与演示都省事；")
print("7. 查询类方法返回副本（list(...)）而不是内部引用，避免外部绕过封装改数据；")
print("8. 三个案例的共同套路：私有属性 + 语义化方法 + 构造校验 + 异常拒绝非法操作 + __str__。")
