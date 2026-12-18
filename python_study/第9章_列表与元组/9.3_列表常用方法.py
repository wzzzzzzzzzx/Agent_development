# -*- coding: utf-8 -*-
"""
================================================================================
第 9 章 列表与元组
9.3 列表常用方法
================================================================================
本节包含：
    9.3.1 append()、extend()、insert()（区别与返回值 None 的坑）
    9.3.2 remove()、pop()、clear()（按值删 vs 按索引删、pop 的返回值）
    9.3.3 count()、index()、reverse()（原地反转 vs 切片反转）

语法边界说明：
    本节只使用第 3~8 章语法，全部围绕「列表方法」展开。
    9.2 节已用运算符 / 语句（+=、del、切片赋值）实现增删改，本节补充「方法」的写法；
    集合与字典属第 10 章，enumerate / zip / sorted / reversed 等内置函数属第 11 章，
    def / class / import 属第 12~17 章，本文件一律不出现（reversed 用切片代替）。
    会抛异常的行一律注释掉，并在行尾写明异常类型。
================================================================================
"""

print("=" * 72)
print("9.3.1 append()、extend()、insert()")
print("=" * 72)

# ------------------------------------------------------------------------------
# 【知识点 1】append()：末尾追加一个对象
# ------------------------------------------------------------------------------
# 调用形式：列表名.方法名(参数)，与第 5 章的字符串方法（s.upper()）一个套路。
tasks = ["写作业"]
tasks.append("打篮球")
tasks.append("看书")
print("任务清单：", tasks)          # ['写作业', '打篮球', '看书']

# 关键特征：「只加一个对象」，参数是什么就整个塞什么
stack = []
stack.append(1)
stack.append([2, 3])               # 塞进去的是「一个列表」
print("stack =", stack)            # [1, [2, 3]]
print("长度：", len(stack))        # 2（不是 3）

# 「空列表 + append 收集结果」是最常见的模式
squares = []
for x in range(1, 5):
    squares.append(x * x)
print("收集平方：", squares)        # [1, 4, 9, 16]

# C++ 对比：
#     std::vector<int> stack;
#     stack.push_back(1);              // push_back 返回 void
#     // Python 的 append 返回 None，C++ 的 push_back 返回 void，都是「没有值」，
#     // 但 None 是真实的返回值对象，所以 print(lst.append(x)) 不报错、只打印 None。
#     // 另外 C++ 的 push_back 只有一个参数且类型固定，Python 可以塞任意对象。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 2】extend()：把可迭代对象里的元素逐个追加
# ------------------------------------------------------------------------------
a = [1, 2]
a.extend([3, 4])                   # 列表 -> 追加两个元素
print("extend([3, 4])： ", a)      # [1, 2, 3, 4]
a.extend((5, 6))                   # 元组也是可迭代对象（9.5 节讲元组）
print("extend((5, 6))： ", a)      # [1, 2, 3, 4, 5, 6]
a.extend("ab")                     # 字符串 -> 逐字符追加
print("extend('ab')：   ", a)      # [1, 2, 3, 4, 5, 6, 'a', 'b']
a.extend(range(2))                 # range -> 追加 0、1
print("extend(range(2))：", a)     # [1, 2, 3, 4, 5, 6, 'a', 'b', 0, 1]

# append 与 extend 的对照 —— 本小节最需要记住的一组
left = [1, 2]
left.append([3, 4])
print("append 一个列表：", left)   # [1, 2, [3, 4]]   长度 3
right = [1, 2]
right.extend([3, 4])
print("extend 一个列表：", right)  # [1, 2, 3, 4]     长度 4

# C++ 对比：
#     std::vector<int> a{1, 2};
#     a.insert(a.end(), more.begin(), more.end());     // 等价 extend
#     // C++ 必须给出「迭代器区间」，Python 只要一个可迭代对象。
#     // C++ 往 vector<int> 里插字符串会编译失败；Python 能插进去，
#     // 列表于是变成混合类型，这既是灵活也是隐患（错误推迟到运行时）。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 3】insert()：在指定下标「之前」插入
# ------------------------------------------------------------------------------
queue = ["B", "C"]
queue.insert(0, "A")               # 插到最前面
print("insert(0, 'A')：  ", queue)     # ['A', 'B', 'C']
queue.insert(2, "X")               # 插到下标 2 之前，原元素后移
print("insert(2, 'X')：  ", queue)     # ['A', 'B', 'X', 'C']
queue.insert(-1, "Y")              # 负数下标：插到最后一个元素之前
print("insert(-1, 'Y')： ", queue)     # ['A', 'B', 'X', 'Y', 'C']
queue.insert(100, "Z")             # 越界不报错，等价追加到末尾
print("insert(100, 'Z')：", queue)     # ['A', 'B', 'X', 'Y', 'C', 'Z']

# 语义总结：新元素占据 index 这个位置，原元素及其后面全部后移一位。
# 因为它要搬动后面的元素，insert(0, x) 是 O(n)，别在循环里反复往头部插。

# C++ 对比：
#     std::vector<std::string> q{"B", "C"};
#     q.insert(q.begin(), "A");          // 必须用迭代器定位，不能直接给下标
#     q.insert(q.begin() + 2, "X");
#     // 越界插入在 C++ 是未定义行为；Python 会「夹到边界」不报错，
#     // 更宽松，但也意味着写错下标不会被立刻发现。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 4】三个添加方法都是原地修改，返回值全是 None
# ------------------------------------------------------------------------------
nums = [1, 2, 3]
result = nums.append(4)
print("append 的返回值：", result)      # None
print("但 nums 已经被改了：", nums)      # [1, 2, 3, 4]

# 坑 1：把返回值赋回原变量 —— 列表直接丢了
bad = [1, 2, 3]
bad = bad.append(4)                    # append 返回 None，bad 变成 None
print("bad =", bad)                    # None
# bad.append(5)                        # AttributeError: 'NoneType' object has no attribute 'append'

# 坑 2：想链式调用
chain = [1]
# chain = chain.append(2).append(3)    # AttributeError: 'NoneType' object has no attribute 'append'

# 坑 3：print 出来「看着像成功」，其实打印的是 None
another = [1]
print("打印 append 的返回值：", another.append(2))     # None
print("列表本身：", another)                           # [1, 2]

# 正确姿势：单独一行调用，不要用它的返回值
correct = [1]
correct.append(2)
correct.append(3)
print("正确写法：", correct)            # [1, 2, 3]

# extend / insert 同理：都是原地改、都返回 None。
print("extend 的返回值：", [1].extend([2]))       # None
print("insert 的返回值：", [1].insert(0, 0))      # None

# 选择原则：加一个用 append（O(1)）；加一批用 extend；插到指定位置用 insert（O(n)）。

# C++ 对比：
#     v.push_back(1);          // 返回 void，v = v.push_back(1) 直接编译失败
#     // Python 的方法没有 return 语句时返回 None，编译期不会拦，
#     // 于是错误在运行时以「'NoneType' object has no attribute ...」暴露。
#     // 记一句：列表的添加类方法永远原地改，永远返回 None。

print("=" * 72)
print("9.3.2 remove()、pop()、clear()")
print("=" * 72)

# ------------------------------------------------------------------------------
# 【知识点 5】remove()：按「值」删除，只删第一个匹配项
# ------------------------------------------------------------------------------
fruits = ["苹果", "香蕉", "苹果", "橙子"]
print("原始：", fruits)                   # ['苹果', '香蕉', '苹果', '橙子']
fruits.remove("苹果")                     # 只删掉第一个「苹果」
print("remove('苹果') 后：", fruits)      # ['香蕉', '苹果', '橙子']
fruits.remove("橙子")
print("remove('橙子') 后：", fruits)      # ['香蕉', '苹果']

# remove 只认第一个；想全删干净，就配合 while 反复删（第 7 章）
data = [1, 2, 2, 3, 2, 4]
print("原始：", data)                     # [1, 2, 2, 3, 2, 4]
while 2 in data:                          # 只要还有 2 就继续删
    data.remove(2)
print("删掉所有 2 后：", data)             # [1, 3, 4]

# 返回值同样是 None
basket = ["a", "b"]
print("remove 的返回值：", basket.remove("a"))     # None
print("basket =", basket)                          # ['b']

# C++ 对比：
#     // C++ 没有「按值删一个」的成员函数，两种写法：
#     v.erase(std::remove(v.begin(), v.end(), "苹果"), v.end());   // 删掉所有"苹果"
#     auto it = std::find(v.begin(), v.end(), "苹果");
#     if (it != v.end()) v.erase(it);                              // 只删第一个
#     // Python 的 remove = 「先 find 第一个，再 erase 它」，
#     // 而 erase + std::remove 是「全删」，这组差异非常容易记混。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 6】remove() 找不到目标会抛 ValueError
# ------------------------------------------------------------------------------
nums = [1, 2, 3]
# nums.remove(9)      # ValueError: list.remove(x): x not in list

# 做法 1：先用 in 判断（9.2.4）
target = 9
if target in nums:
    nums.remove(target)
else:
    print("  列表里没有", target, "，跳过删除")

# 做法 2：推导式重建列表（第 8 章），顺便把所有相同值一次删掉
nums = [1, 2, 3, 4]
nums = [x for x in nums if x != 2]
print("推导式重建（等价于删掉所有 2）：", nums)     # [1, 3, 4]

# 做法 3：用 try / except 捕获异常（第 15 章），本节不展开。

# C++ 对比：
#     auto it = std::find(v.begin(), v.end(), 9);
#     if (it != v.end()) v.erase(it);      // 用「是否等于 end()」表示失败
#     // C++ 用返回值表达找不到，Python 直接抛 ValueError，
#     // 所以 Python 里「先判断再删」是必须养成的习惯。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 7】pop()：按「索引」删除，并把被删的值返回
# ------------------------------------------------------------------------------
stack = [10, 20, 30, 40]
print("原始：", stack)               # [10, 20, 30, 40]
last = stack.pop()                   # 不写参数：默认删最后一个
print("pop() 返回：", last)           # 40
print("stack =", stack)              # [10, 20, 30]

first = stack.pop(0)                 # 指定下标 0
print("pop(0) 返回：", first)         # 10
print("stack =", stack)              # [20, 30]

mid = stack.pop(1)                   # 指定中间位置
print("pop(1) 返回：", mid)           # 30
print("stack =", stack)              # [20]

# 返回值的意义：能把「删掉的东西」交给你用，最典型的就是拿列表当栈
letters = []
letters.append("a")
letters.append("b")
letters.append("c")
print("栈弹出顺序：", end="")
while len(letters) > 0:
    print(letters.pop(), end=" ")     # c b a
print()

# C++ 对比：
#     std::vector<int> v{10, 20, 30, 40};
#     int last = v.back(); v.pop_back();       // pop_back 返回 void，取值要两步
#     int first = v.front(); v.erase(v.begin());
#     // C++ 的 pop_back 只删不返回（异常安全考虑），Python 的 pop 一步到位。
#     // pop(0) 对应 C++ 的 erase(begin())，同样 O(n)，数据量大要少用。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 8】pop() 的边界：越界与空列表都抛 IndexError
# ------------------------------------------------------------------------------
items = [1, 2]
# items.pop(5)        # IndexError: pop index out of range
# items.pop(-3)       # IndexError: pop index out of range
print("pop 的下标规则与 [] 一致：合法范围 -len ~ len-1，越界抛 IndexError")

empty_list = []
# empty_list.pop()    # IndexError: pop from empty list
print("空列表 pop 抛 IndexError: pop from empty list，所以循环里先看长度最稳")
while len(items) > 0:
    print("  弹出：", items.pop())
print("此时 items =", items)          # []

# C++ 对比：
#     std::vector<int> items{1, 2};
#     items.pop_back();           // 空 vector 上调用是未定义行为（可能崩溃但不报错）
#     // Python 明确抛 IndexError，比未定义行为安全；
#     // 但两边都一样：调用前自己检查 empty() / len() 才是好习惯。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 9】clear()：清空所有元素，列表对象保留
# ------------------------------------------------------------------------------
buffer = [1, 2, 3, 4, 5]
print("原始：", buffer)               # [1, 2, 3, 4, 5]
print("clear 的返回值：", buffer.clear())    # None
print("buffer =", buffer)             # []
print("列表对象还在：", type(buffer))   # <class 'list'>

# clear 与 del lst[:] 等价；和「重新赋值一个空列表」不同：
alias = [1, 2, 3]
same = alias
alias.clear()                        # 原地清空
print("alias =", alias, " same =", same)     # [] []（别名看到的是同一个空列表）

alias2 = [1, 2, 3]
same2 = alias2
alias2 = []                          # 重新绑定名字，旧列表还在
print("alias2 =", alias2, " same2 =", same2) # [] [1, 2, 3]

# 选择原则：有值用 remove、有下标或要取值用 pop、全清用 clear、
#           删一段或隔位删用 del lst[切片]（9.2.2）。

# C++ 对比：
#     v.clear();                          // 清空元素，容量通常保留
#     std::vector<int> w = std::move(v);   // 换对象是另一回事
#     // Python 的 v = [] 等价于「重新绑定到新对象」，别名仍指向旧列表；
#     // C++ 里 v = {} 则是「对同一个对象赋值」，语义反而更像 clear()。
#     // 这个差别只在存在别名（C++ 的引用）时才会显现，但一旦踩到就很难查。

print("=" * 72)
print("9.3.3 count()、index()、reverse()")
print("=" * 72)

# ------------------------------------------------------------------------------
# 【知识点 10】count()：统计出现次数，找不到返回 0
# ------------------------------------------------------------------------------
nums = [3, 5, 3, 7, 3]
print("nums =", nums)                 # [3, 5, 3, 7, 3]
print("3 出现次数：", nums.count(3))       # 3
print("5 出现次数：", nums.count(5))       # 1
print("9 出现次数：", nums.count(9))       # 0（不报错）
print("有没有重复的 3：", nums.count(3) > 1)   # True

# count 是只读方法，直接返回 int，可以嵌在表达式里用；
# 但「有多少种不同值」不能靠 count，得先去重（集合去重属第 10 章，
# 这里用最朴素的新列表 + in 判断）
unique = []
for x in nums:
    if x not in unique:
        unique.append(x)
print("去重结果：", unique)            # [3, 5, 7]
print("不同值的个数：", len(unique))    # 3

# C++ 对比：
#     std::count(nums.begin(), nums.end(), 3);      // 返回 ptrdiff_t
#     // 语义完全一致；C++ 去重常用 std::unique（要求先排序）或 std::set，
#     // Python 也能用「新列表 + in」，只是 O(n²)，第 10 章的集合才是 O(n)。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 11】index()：找第一个匹配项的下标，还能限定搜索区间
# ------------------------------------------------------------------------------
nums = [3, 5, 3, 7, 3]
print("nums.index(5)      =", nums.index(5))       # 1
print("nums.index(3)      =", nums.index(3))       # 0（第一个 3）
print("nums.index(3, 1)   =", nums.index(3, 1))    # 2（从下标 1 开始找）
print("nums.index(3, 3)   =", nums.index(3, 3))    # 4（从下标 3 开始找）
print("nums.index(3, 0, 2)=", nums.index(3, 0, 2)) # 0（只在 [0, 2) 里找）
# nums.index(7, 0, 2)   # ValueError: 7 is not in list（7 在下标 3，不在 [0,2) 内）
print("区间里找不到同样抛 ValueError")

# 返回值是下标，可以继续配合切片 / pop 使用
target = 7
if target in nums:
    i = nums.index(target)
    print("7 在下标", i, "，它后面还有", len(nums) - i - 1, "个元素")    # 3 / 1

# C++ 对比：
#     auto it = std::find(nums.begin(), nums.end(), 5);
#     ptrdiff_t idx = it - nums.begin();       // 迭代器相减得到下标
#     // C++ 用 begin/end 表达「搜索区间」；Python 用两个整数下标，
#     // 且语义与切片一致（左闭右开），写起来更统一。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 12】reverse()：原地反转，返回 None
# ------------------------------------------------------------------------------
nums = [1, 2, 3, 4]
result = nums.reverse()
print("reverse 的返回值：", result)      # None
print("nums =", nums)                   # [4, 3, 2, 1]
nums.reverse()                          # 再反一次就回到原顺序
print("再 reverse 一次：", nums)         # [1, 2, 3, 4]

# 坑：和 append 一样返回 None，不能赋回原变量
broken = [1, 2, 3]
# broken = broken.reverse()             # broken 会变成 None

# C++ 对比：
#     std::reverse(v.begin(), v.end());     // 原地反转，返回 void
#     // 语义与 Python 的 list.reverse() 完全一致，都是「改自己、不返回新容器」。
#     // 注意：reversed(v) 这种内置函数属第 11 章，本节按规定不用。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 13】原地反转 vs 切片反转（改不改原列表 / 别名会不会变）
# ------------------------------------------------------------------------------
data = [1, 2, 3]
alias = data                # 别名指向同一个列表
data.reverse()              # 原地改：alias 也会看到变化
print("reverse 后 data  =", data)       # [3, 2, 1]
print("reverse 后 alias =", alias)      # [3, 2, 1]

data = [1, 2, 3]
alias = data
data = data[::-1]           # 切片生成新列表并重新绑定，alias 还是旧列表
print("切片后 data  =", data)           # [3, 2, 1]
print("切片后 alias =", alias)          # [1, 2, 3]

# 选择原则：
#     要「就地反转，所有别名一起变」 -> reverse()
#     要「保留原列表，另拿一份反序」 -> lst[::-1]

# 顺带记两个易错点：
#     方法名拼错     -> AttributeError（不是 NameError），如 nums.appand(4)
#     忘了写括号     -> 方法根本没执行，列表毫无变化，如 nums.append
print("nums.append 只是取到方法对象，必须写 nums.append(4) 才会执行")

# C++ 对比：
#     auto& alias = data;                    // 引用：会跟着变
#     std::reverse(data.begin(), data.end());
#     auto copy = data;                      // 副本：原列表不变
#     std::reverse(copy.begin(), copy.end());
#     // C++ 里「拷贝还是引用」由你显式写出（auto / auto&），
#     // Python 里 = 默认就是别名，想拷贝必须显式切片，两边正好相反。

print("=" * 72)
print("本节小结")
print("=" * 72)
print("1. append(x) 加一个对象（整个塞进去）、extend(可迭代) 加一批、insert(i, x) 插到指定下标之前；")
print("2. 三者都是原地修改且返回 None：lst = lst.append(x) 会把列表变成 None，链式调用也不行；")
print("3. remove(值) 按值删「第一个」，找不到抛 ValueError；要全删就 while 值 in lst 或推导式重建；")
print("4. pop(索引) 按索引删并返回被删的值，默认最后一个；越界或空列表抛 IndexError；pop(0) 是 O(n)；")
print("5. clear() 清空但保留列表对象（等价 del lst[:]）；lst = [] 只是重新绑定名字，别名仍指向旧列表；")
print("6. count(值) 找不到返回 0，index(值) 找不到抛 ValueError；index 还能给 [start, stop) 限定搜索区间；")
print("7. reverse() 原地反转并返回 None；想保留原列表就改用切片 lst[::-1]，它返回新列表；")
print("8. 方法名拼错、忘写括号、拿 None 继续操作，这三类错误在本节最常见，报的都是 AttributeError。")
