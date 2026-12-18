# -*- coding: utf-8 -*-
"""
================================================================================
第 9 章 列表与元组
9.4 排序与统计基础
================================================================================
本节包含：
    9.4.1 sort() 与 sorted()（原地 vs 新列表、reverse 参数）
    9.4.2 len()、max()、min()、sum()
    9.4.3 简单排序规则（字符串按字典序、混合类型不可比、key 参数初步与 len 之类的函数配合）

语法边界说明：
    本节只使用第 3~8 章语法。list.sort() 是「列表方法」，本节重点讲它；
    内置函数 sorted() 属于第 11 章（序列与基础数据处理），本节不调用，
    需要「不改变原列表的排序」时统一用「切片复制 + sort()」实现。
    集合与字典属第 10 章，enumerate / zip / all / any 属第 11 章，
    def / class / import 属第 12~17 章，本文件一律不出现。
    会抛异常的行一律注释掉，并在行尾写明异常类型。
================================================================================
"""

print("=" * 72)
print("9.4.1 sort() 与 sorted()")
print("=" * 72)

# ------------------------------------------------------------------------------
# 【知识点 1】sort()：原地升序排序，返回 None
# ------------------------------------------------------------------------------
# 关键词「原地」：sort() 直接把这个列表自己排好，不产生新列表。
nums = [3, 1, 4, 1, 5, 9, 2, 6]
print("排序前：", nums)              # [3, 1, 4, 1, 5, 9, 2, 6]
result = nums.sort()
print("sort 的返回值：", result)      # None
print("排序后：", nums)              # [1, 1, 2, 3, 4, 5, 6, 9]

# 默认是「升序」（从小到大），并且重复值会紧挨着排在一起（不会去重）
dups = [5, 3, 5, 1]
dups.sort()
print("重复值保持：", dups)           # [1, 3, 5, 5]

# 坑：把返回值赋回原变量
bad = [3, 1, 2]
# bad = bad.sort()                   # bad 变成 None
print("若写 lst = lst.sort()，列表会变成 None（和 append 一样的坑）")

# C++ 对比：
#     std::vector<int> nums{3, 1, 4, 1, 5, 9, 2, 6};
#     std::sort(nums.begin(), nums.end());      // 原地排序，返回 void
#     // std::sort 同样是「改自己、无返回值」，与 Python 的 list.sort() 语义一致；
#     // 差别：C++ 必须给一对迭代器（说明范围），Python 直接对整体排序。
#     // C++ 还有个 std::stable_sort，Python 的 sort 本身就是稳定的（见知识点 12）。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 2】reverse=True：降序排序
# ------------------------------------------------------------------------------
nums = [3, 1, 4, 1, 5]
nums.sort(reverse=True)
print("降序：", nums)               # [5, 4, 3, 1, 1]

# 注意区分两个东西：
#     sort(reverse=True)  -> 排序 + 降序，是「比较规则」的改变
#     list.reverse()      -> 单纯把顺序倒过来，完全不比较大小（9.3.3）
mixed = [3, 1, 4]
mixed.reverse()
print("reverse() 只是倒过来：", mixed)     # [4, 1, 3]（并没有排序）
mixed.sort(reverse=True)
print("sort(reverse=True) 才是排序：", mixed)   # [4, 3, 1]

# C++ 对比：
#     std::sort(v.begin(), v.end(), std::greater<int>());    // 降序
#     std::reverse(v.begin(), v.end());                      // 单纯反转
#     // C++ 的降序要传比较器 greater<int>；Python 只要写 reverse=True，更直观。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 3】想要「不改变原列表的排序」怎么办
# ------------------------------------------------------------------------------
# 第 11 章会讲内置函数 sorted(lst)，它返回新列表、不动原列表。
# 按本节的语法边界，这里用「切片复制 + sort()」达到同样效果：
origin = [3, 1, 2]
asc = origin[:]           # 先复制一份（9.1.2 知识点 10，浅拷贝）
asc.sort()
print("原列表：", origin)            # [3, 1, 2]  一点没变
print("副本排序后：", asc)           # [1, 2, 3]

# 不复制就直接排，别名会一起「变样」
a = [3, 1, 2]
b = a
b.sort()
print("a =", a)                      # [1, 2, 3]  因为 a、b 是同一个列表
print("b =", b)                      # [1, 2, 3]

# 一句话记忆：
#     原地排序（会改原列表） -> lst.sort()
#     新列表排序（不改原来） -> lst[:] 先复制再 sort()（第 11 章可用 sorted(lst)）

# C++ 对比：
#     std::vector<int> origin{3, 1, 2};
#     std::vector<int> asc = origin;          // auto asc = origin 就是完整拷贝
#     std::sort(asc.begin(), asc.end());
#     // C++ 的拷贝是一行 = 号的事；Python 必须先 [:] 显式复制，否则只是别名，
#     // 这就是「C++ 程序员第一次用 Python 排序」最常踩的坑。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 4】sort() 不改变「列表对象」，只改变「里面元素的顺序」
# ------------------------------------------------------------------------------
data = [3, 1, 2]
before = data
data.sort()
print("排序后还是同一个列表对象：", before is data)      # True
print("但内容顺序变了：", before)                        # [1, 2, 3]

# 推论 1：持有这个列表的所有名字都会看到新顺序（上面的 a / b 就是例子）。
# 推论 2：排序会打乱「下标与元素的对应关系」，平行列表一起排会错位（见知识点 13）。

# C++ 对比：
#     std::sort 也是「就地重排」，容器地址不变、元素顺序变，
#     迭代器在排序后会失效（std::vector 的迭代器可能指向别的元素），
#     Python 里没有迭代器概念，但「下标全部重排」是同一个问题的另一种表现。

print("=" * 72)
print("9.4.2 len()、max()、min()、sum()")
print("=" * 72)

# ------------------------------------------------------------------------------
# 【知识点 5】len()：元素个数
# ------------------------------------------------------------------------------
nums = [10, 20, 30, 40]
print("len([10, 20, 30, 40]) =", len(nums))     # 4
print("len([])               =", len([]))        # 0
print("len('abc')            =", len("abc"))     # 3（字符串也是 3 个字符）

# 注意 len 只接受「有长度」的对象
# len(5)                # TypeError: object of type 'int' has no len()
print("len 不接受 int 这类没有长度的对象，会抛 TypeError")

# 最大下标永远是 len(lst) - 1，这是写出安全循环的关键
print("最大合法下标：", len(nums) - 1)           # 3

# C++ 对比：
#     v.size();            // 返回 size_t（无符号）
#     // Python 的 len() 返回 int（有符号），不会出现「size()-1 变成巨大正数」的坑；
#     // C++ 的 size() 是成员函数，Python 的 len() 是内置函数，对所有容器统一。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 6】max() / min()：最大值、最小值
# ------------------------------------------------------------------------------
scores = [78, 92, 55, 61]
print("最高分：", max(scores))        # 92
print("最低分：", min(scores))        # 55
print("两者之差（极差）：", max(scores) - min(scores))    # 37

# max / min 也能用于字符串：按「字符码点」比较，取最大 / 最小的那个字符
word = "python"
print("max('python') =", max(word))   # y（码点 121，最大）
print("min('python') =", min(word))   # h（码点 104，最小）

# 空序列没有最大值 / 最小值，会抛异常
empty = []
# max(empty)          # ValueError: max() arg is an empty sequence
# min(empty)          # ValueError: min() arg is an empty sequence
print("空列表调 max / min 会抛 ValueError，用之前先判断 len(lst) > 0")

if len(scores) > 0:                 # 安全写法
    print("安全取值：最高", max(scores), "最低", min(scores))

# C++ 对比：
#     *std::max_element(v.begin(), v.end());      // 返回迭代器，要解引用
#     // C++ 空容器调用 max_element 返回 end()，解引用就是未定义行为；
#     // Python 明确抛 ValueError，比 C++ 更容易发现错误。
#     // 另外 C++ 的 max(a, b) 只比较两个值，容器要另找算法，Python 两者同名。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 7】sum()：求和
# ------------------------------------------------------------------------------
nums = [1, 2, 3, 4]
print("sum([1, 2, 3, 4]) =", sum(nums))        # 10
print("sum([])           =", sum([]))          # 0（空列表求和是 0，不报错）
print("小数求和：", sum([1.5, 2.5, 3.0]))       # 7.0

# sum 只做加法，遇到不能相加的类型会抛异常
mixed = [1, "2"]
# sum(mixed)          # TypeError: unsupported operand type(s) for +: 'int' and 'str'
print("sum 遇到混合类型（int + str）会抛 TypeError，这也是混合列表的代价")

# 没有「乘积」内置函数，要自己写循环（或算连乘时用累乘变量）
product = 1
for x in [1, 2, 3, 4]:
    product = product * x
print("手写连乘：", product)          # 24

# C++ 对比：
#     std::accumulate(v.begin(), v.end(), 0);      // 起点值 0 决定返回类型
#     // C++ 的 accumulate 位于 <numeric>，还要给初值；
#     // Python 的 sum 默认起点是 0，空列表自然得 0，用起来更省事。
#     // 注意：C++ 的 accumulate 初值写 0 会把 double 截断成 int，Python 没有这个问题。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 8】四个函数组合起来做统计
# ------------------------------------------------------------------------------
scores = [78, 92, 55, 61, 88]
total = sum(scores)
count = len(scores)
print("总分：", total)                              # 374
print("人数：", count)                              # 5
print("平均分：", total / count)                     # 74.8
print("最高分：", max(scores), " 最低分：", min(scores))    # 92 55
print("极差：", max(scores) - min(scores))           # 37

# 及格人数与及格率（循环 + 分支，第 6、7 章）
passed = 0
for s in scores:
    if s >= 60:
        passed = passed + 1
print("及格人数：", passed)                          # 4
print("及格率：", passed / count * 100)              # 80.0

# 注意 74.8 这类小数：Python 的 / 是真除法（第 4 章），不需要像 C++ 那样先转 double。

# C++ 对比：
#     double avg = std::accumulate(v.begin(), v.end(), 0.0) / v.size();
#     // 注意初值必须写 0.0，写成 0 会按 int 累加，结果被截断；
#     // Python 的 sum 直接返回数值本身，除法 / 也是浮点除法，不容易踩这个坑。

print("=" * 72)
print("9.4.3 简单排序规则")
print("=" * 72)

# ------------------------------------------------------------------------------
# 【知识点 9】字符串排序：按「字典序」（实际是按字符码点逐位比较）
# ------------------------------------------------------------------------------
words = ["banana", "Apple", "cherry", "apple"]
words.sort()
print("字符串排序：", words)      # ['Apple', 'apple', 'banana', 'cherry']

# 为什么 Apple 排在 apple 前面？因为大写字母的码点更小
print("'A' 的码点：", ord("A"), " 'a' 的码点：", ord("a"))    # 65 97

# 中文也是按码点（Unicode 数值）比较，不是按拼音
names = ["张三", "李四", "王五"]
names.sort()
print("中文排序：", names)        # ['张三', '李四', '王五']

# 长度不同的字符串：短的排前面（前缀更小），"ab" < "abc"
pair = ["abc", "ab"]
pair.sort()
print("'ab' 与 'abc'：", pair)    # ['ab', 'abc']

# C++ 对比：
#     std::vector<std::string> words{"banana", "Apple", "cherry", "apple"};
#     std::sort(words.begin(), words.end());        // 同样按 char 的数值比较
#     // 两边都是「逐字符比较 + 前短者小」，结果一致；
#     // 但要注意中文：C++ 的 std::string 是字节序列，按 UTF-8 字节比较，
#     // 结果可能与 Unicode 码点顺序不同；Python 的 str 按码点比较，更符合直觉。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 10】混合类型不可比较：TypeError
# ------------------------------------------------------------------------------
mixed = [3, "1", 2]
# mixed.sort()          # TypeError: '<' not supported between instances of 'str' and 'int'
print("int 与 str 之间没有大小关系，排序会抛 TypeError")

a = [1, "x"]
# a.sort()              # TypeError: '<' not supported between instances of 'str' and 'int'

# 所以排序前要保证「元素之间可比」：要么同类型，要么都是能互相比较的类型
nums_str = ["10", "9", "100"]
nums_str.sort()
print("字符串数字按字典序：", nums_str)     # ['10', '100', '9']（不是数值顺序！）

# 想按数值排，只能先转成 int（第 3 章的类型转换）
nums_int = []
for s in nums_str:
    nums_int.append(int(s))
nums_int.sort()
print("转成 int 再排：", nums_int)          # [9, 10, 100]

# C++ 对比：
#     // C++ 是静态类型，vector<int> 里放不进字符串，这种错误根本不会出现；
#     std::vector<std::string> v{"10", "9", "100"};
#     std::sort(v.begin(), v.end());          // 同样按字典序得 10, 100, 9
#     // 结论一样：字符串形式的数字排序前必须先转成数值类型。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 11】key 参数初步：按「什么」来排
# ------------------------------------------------------------------------------
# sort() 默认比较元素本身；加上 key=函数 就改成「比较 key(元素) 的结果」。
words = ["banana", "fig", "kiwi"]
words.sort()
print("默认按字母序：", words)          # ['banana', 'fig', 'kiwi']

words.sort(key=len)                    # 按长度排（len 是内置函数，9.4.2 已用）
print("按长度排：    ", words)          # ['fig', 'kiwi', 'banana']

words.sort(key=len, reverse=True)      # 长度从长到短
print("按长度降序：  ", words)          # ['banana', 'kiwi', 'fig']

# key 只影响「怎么比」，不改变元素本身：列表里还是原来的字符串，没变成数字。
# 除了 len，也可以用字符串方法（第 5 章），例如按小写形式比较：
names = ["bob", "Alice", "carol"]
names.sort(key=str.lower)              # 用「转小写后的结果」比较大小
print("忽略大小写排序：", names)        # ['Alice', 'bob', 'carol']

# C++ 对比：
#     std::sort(words.begin(), words.end(),
#               [](const std::string& a, const std::string& b){
#                   return a.size() < b.size();          // 按长度比较
#               });
#     // C++ 要写一个比较 lambda（两个参数，返回 bool）；
#     // Python 的 key 只要「一个参数，返回比较依据」，写法短很多，
#     // 而且不需要考虑「相等时返回什么」——Python 会自动保持稳定顺序。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 12】排序是稳定的：相同 key 的元素保持原有相对顺序
# ------------------------------------------------------------------------------
students = ["alice", "bob", "alex", "ben"]
students.sort()                    # 第一轮：按字母序
print("先按字母：", students)        # ['alex', 'alice', 'ben', 'bob']
students.sort(key=len)             # 第二轮：按长度；长度相同的保持上一轮顺序
print("再按长度：", students)        # ['ben', 'bob', 'alex', 'alice']

# 这就是「多轮排序」能用的原因：
#     想先按次要条件排、再按主要条件排，写两次 sort 就行（最后排的是主序）。
# C++ 对比：
#     std::stable_sort(v.begin(), v.end(), cmp);    // 要稳定必须显式用 stable_sort
#     // std::sort 不保证稳定；Python 的 list.sort 天生稳定，
#     // 所以 Python 里「多轮排序」是常用技巧，C++ 里则要小心选算法。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 13】排序的两个现实坑：平行列表错位、下标全部失效
# ------------------------------------------------------------------------------
# 坑 1：平行列表只排一个，另一个就对不上了
name_list = ["小明", "小红", "小刚"]
score_list = [78, 92, 55]
score_list.sort()                  # 只排了分数
print("分数排序后：", score_list)     # [55, 78, 92]
print("名字没动：  ", name_list)      # ['小明', '小红', '小刚']
print("此时「小明 - 55」是错的对应关系（平行列表要一起处理，9.6.3 给做法）")

# 坑 2：排序后「原来的下标」全部失效，排序前记下的下标不能再用来取值
data = [30, 10, 20]
idx = 0
print("排序前 data[0] =", data[idx])    # 30
data.sort()
print("排序后 data[0] =", data[idx])    # 10（已经不是原来那个 30 了）

# C++ 对比：
#     // 完全相同的坑：C++ 的 std::sort 之后，之前保存的下标 / 迭代器都不再对应原元素；
#     // 工程上常用「排序索引」或「结构体打包」来解决（C++ 里 std::pair 排序）。

print("=" * 72)
print("本节小结")
print("=" * 72)
print("1. lst.sort() 是原地升序排序，返回 None；lst = lst.sort() 会把列表变成 None；")
print("2. sort(reverse=True) 是降序排序；list.reverse() 只是把顺序倒过来，两者完全不同；")
print("3. 想不改变原列表地排序，本节用「lst[:] 复制 + sort()」；内置 sorted() 属第 11 章；")
print("4. 排序不改变列表对象本身（别名都能看到新顺序），但会让原来的下标全部失效；")
print("5. len / max / min / sum 是内置函数：len 求个数，max / min 求极值，sum 求和（空列表为 0）；")
print("6. max / min 对空列表抛 ValueError；sum 遇到 int + str 这种混合类型抛 TypeError；")
print("7. 字符串按字典序（实际按字符码点）比较：'A' < 'a'，中文按 Unicode 码点，'ab' < 'abc'；")
print("8. 混合类型之间没有大小关系，排序抛 TypeError；key=len 或 key=str.lower 可换比较依据，且排序稳定。")
