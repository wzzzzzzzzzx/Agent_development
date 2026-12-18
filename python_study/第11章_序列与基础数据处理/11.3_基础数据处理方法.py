# -*- coding: utf-8 -*-
"""
================================================================================
第 11 章 序列与基础数据处理
11.3 基础数据处理方法
================================================================================
本节包含：
    11.3.1 统计
    11.3.2 查找
    11.3.3 筛选
    11.3.4 去重

语法边界说明：
    本节用的全是内置函数（sum / max / min / len / next / filter / map / sorted）
    加第 8 章的推导式与生成器表达式，不需要 import，也不需要 def。
    「取第一个满足条件的元素」用 next(生成器, 默认值) 表达，绝不为了它写函数。
    本节不涉及异常捕获（第 15 章），会抛异常的行一律注释掉并标注异常类型。
================================================================================
"""

print("=" * 72)
print("11.3.1 统计")
print("=" * 72)

# ------------------------------------------------------------------------------
# 【知识点 1】sum()：求和，空序列返回 0
# ------------------------------------------------------------------------------
scores = [88, 92, 79, 65, 95]
total = sum(scores)
count = len(scores)
print("总和：", total)                  # 419
print("带起始值：", sum(scores, 1000))  # 1419   第二参数是起始值，从它开始累加
print("空列表：", sum([]))              # 0      不会报错，这是 sum 的默认规则
print("range ：", sum(range(1, 101)))   # 5050   1~100 求和（高斯那道题）
print("浮点数：", sum([1.5, 2.5]))      # 4.0
print("字典列求和：", sum(r["n"] for r in [{"n": 3}, {"n": 5}, {"n": 2}]))   # 10

# C++ 对比：
#     // C++ 用 std::accumulate，且必须给初值：
#     int total = std::accumulate(v.begin(), v.end(), 0);
#     // 初值类型决定了返回类型：写 0 会按 int 累加，浮点数据会丢小数，要用 0.0
#     double t2 = std::accumulate(v.begin(), v.end(), 0.0);
#     // Python 的 sum 不需要类型声明；但同样有「初值类型」坑：sum(["a","b"]) 会报错，
#     // 因为 Python 的 sum 默认从整数 0 开始，字符串不能和 0 相加。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 2】平均值：sum / len，注意空序列
# ------------------------------------------------------------------------------
print("平均分：", total / count)            # 83.8   total、count 来自上一知识点

# 空序列直接除会抛异常：
# print(sum([]) / len([]))     # ZeroDivisionError: division by zero
# 保护写法：先判断有没有数据（三元表达式，6.1 节）
empty = []
print("空数据均值：", sum(empty) / len(empty) if empty else 0)     # 0

# 整数平均要「真除法」，// 会丢小数：
print("真除：", 419 / 5, " 整除：", 419 // 5)      # 真除： 83.8  整除： 83

# C++ 对比：
#     // C++ 里 419 / 5 是整数除法，结果是 83（直接截断），要写 419.0 / 5 才有小数；
#     // Python 的 / 永远是真除法，// 才是整除 —— 这一点正好与 C++ 相反，是常见陷阱。
#     // C++ 求平均：
#     double avg = std::accumulate(v.begin(), v.end(), 0.0) / v.size();

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 3】max() / min()：最值
# ------------------------------------------------------------------------------
print("最高分：", max(scores))      # 95
print("最低分：", min(scores))      # 65
print("字符串最值：", max("python"), min("python"))     # y h   按码点比
print("按长度取最长：", max(["go", "python", "c"], key=len))   # python

# 空序列会抛异常（这是 max/min 与 sum 的重要区别）：
# print(max([]))      # ValueError: max() arg is an empty sequence
print("安全取最值：", max(empty) if empty else "无数据")     # 无数据

# 同时要最大和最小：分别调用即可（两次 O(n)，对一般数据量完全够用）
print("极差：", max(scores) - min(scores))       # 30

# C++ 对比：
#     // C++ 用 std::max_element / std::min_element，返回迭代器，要解引用才拿值：
#     int mx = *std::max_element(v.begin(), v.end());
#     // 空区间时它们返回 end()，解引用就是 UB —— C++ 要自己判空，
#     // Python 直接抛 ValueError（崩溃得早一点，反而是好事）。
#     // C++20 的 std::ranges::max(v) 才和 Python 的 max(v) 一样直接返回值。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 4】count()：数一数出现几次
# ------------------------------------------------------------------------------
print("88 出现次数：", scores.count(88))      # 1
print("满分个数：", scores.count(100))        # 0     不存在时返回 0，不报错
text_word = "banana"                        # 字符串也能 count 子串
print("字母 a 出现：", text_word.count("a"))      # 3
print("子串 na 出现：", text_word.count("na"))    # 2

# count 是 O(n)：每个元素都要比一遍。要在循环里反复 count 就变成 O(n²)，
# 这种情况应该用字典一次性统计（11.4.2 详讲）。
print("score > 90 的个数：", sum(1 for s in scores if s > 90))   # 2

# C++ 对比：
#     // C++ 用 std::count / std::count_if：
#     int c1 = std::count(v.begin(), v.end(), 88);
#     int c2 = std::count_if(v.begin(), v.end(), [](int x){ return x > 90; });
#     // Python 的 list.count 只判相等；条件计数只能 sum(1 for ...) 或 sum(条件 for ...)，
#     // 后者更短：sum(s > 90 for s in scores) —— True 当 1 用。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 5】手写中位数：先排序，再取中间
# ------------------------------------------------------------------------------
# 奇数个：正中间那个；偶数个：中间两个的平均值。
data_odd = [88, 92, 79, 65, 95]
ordered = sorted(data_odd)
n = len(ordered)
print("排序后：", ordered)               # [65, 79, 88, 92, 95]
print("中间位置下标：", n // 2)          # 2
print("奇数个中位数：", ordered[n // 2]) # 88

data_even = [65, 88, 92, 79]
ordered2 = sorted(data_even)
m = len(ordered2)
mid = m // 2
median = (ordered2[mid - 1] + ordered2[mid]) / 2 if m % 2 == 0 else ordered2[mid]
print("排序后：", ordered2)              # [65, 79, 88, 92]
print("偶数个中位数：", median)           # 83.5

# 中位数比平均值更抗「极端值」：加一个 1000 分，平均值被拉飞，中位数几乎不动
with_outlier = scores + [1000]
print("含极端值：平均", sum(with_outlier) / len(with_outlier), " 中位",
      sorted(with_outlier)[len(with_outlier) // 2])     # 236.5  92

# C++ 对比：
#     // C++ 手写中位数要先拷贝再排序（不能破坏原数据），再按个数奇偶取中间：
#     std::vector<int> tmp(v);  std::sort(tmp.begin(), tmp.end());
#     double med = tmp.size() % 2 ? tmp[tmp.size()/2]
#                                 : (tmp[tmp.size()/2 - 1] + tmp[tmp.size()/2]) / 2.0;
#     // Python 的 sorted 天生返回新列表，正好满足「不破坏原数据」的要求。

print("=" * 72)
print("11.3.2 查找")
print("=" * 72)

# ------------------------------------------------------------------------------
# 【知识点 6】找第一个满足条件的元素：传统写法是 for + break
# ------------------------------------------------------------------------------
numbers = [12, 45, 7, 88, 23]
target_index = -1
for i, x in enumerate(numbers):
    if x > 50:
        target_index = i
        break               # 找到就停，后面的不再看
print("第一个 > 50 的下标：", target_index)      # 3
print("它的值：", numbers[target_index])         # 88

# 这种写法的缺点：要先准备 -1 这种「哨兵值」，还要额外维护下标变量。

# C++ 对比：
#     // C++ 对应 std::find_if，返回迭代器，找不到返回 end()：
#     auto it = std::find_if(v.begin(), v.end(), [](int x){ return x > 50; });
#     if (it != v.end()) { ... *it ... }
#     // 「返回值还是返回位置」C++ 靠迭代器一次解决；Python 的 for + break 只能二选一，
#     // 所以下一知识点用 next 生成器来获得接近 find_if 的写法：
print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 7】next(生成器, 默认值)：一行拿到「第一个符合条件的元素」
# ------------------------------------------------------------------------------
# 生成器表达式 (x for x in 数据 if 条件) 是惰性求值的：
# next 只向它要第一个值，要到一个就停，不会把整个列表算出来。
first_big = next((x for x in numbers if x > 50), None)
print("第一个 > 50：", first_big)                # 88
print("第一个 > 100：", next((x for x in numbers if x > 100), None))   # None
print("找不到给默认值：", next((x for x in numbers if x < 0), "无"))   # 无

# 不写默认值时，找不到会抛 StopIteration：
# print(next(x for x in numbers if x > 100))    # StopIteration
# 所以「可能找不到」的场景一定给默认值，这是 next 双参数形式的用途。

# 注意语法：next 只带一个参数时可以直接写 next(x for x in ...)，
# 带默认值时必须写成 next((...), 默认值) 这种「双括号」形式。

# C++ 对比：
#     // 这就是 C++ 的 std::find_if + 判 end() 的 Python 版：
#     auto it = std::find_if(v.begin(), v.end(), pred);
#     int value = (it != v.end()) ? *it : -1;      // 默认值自己给
#     // Python 把「遍历 + 判断 + 提前退出 + 默认值」压缩成一个 next 调用，
#     // 不用写循环变量，也不会忘记 break。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 8】找「位置」：index() 与手写 enumerate 循环
# ------------------------------------------------------------------------------
print("88 的下标：", numbers.index(88), "  45 的下标：", numbers.index(45))   # 3  1
# 不存在时抛异常，而不是返回 -1（字符串的 find 才返回 -1）：
# print(numbers.index(999))     # ValueError: 999 is not in list

# 想按条件找位置，可以用 next + enumerate（生成器里产出下标）
pos = next((i for i, x in enumerate(numbers) if x > 50), -1)
print("第一个 > 50 的下标：", pos)               # 3

# 想找「最后一个」满足条件的：用推导式收集全部下标后取最后一个
last_pos = [i for i, x in enumerate(numbers) if x > 20]
print("所有 > 20 的下标：", last_pos, " 最后一个：", last_pos[-1])   # [1, 3, 4]  最后一个： 4

# C++ 对比：
#     // C++ 用 std::find 得到迭代器，再减去 begin() 得到下标：
#     auto it = std::find(v.begin(), v.end(), 88);
#     size_t idx = it - v.begin();               // 找不到时这个减法没有意义
#     // C++ 习惯「返回迭代器」，Python 的 index 直接返回下标，找不到就抛异常；
#     // 两者都要显式处理「找不到」的情况，只是 C++ 靠判 end()，Python 靠 try / 默认值。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 9】找「全部」满足条件的元素
# ------------------------------------------------------------------------------
print("所有 > 20 的：", [x for x in numbers if x > 20])       # [45, 88, 23]
print("所有偶数：", [x for x in numbers if x % 2 == 0])       # [12, 88]
print("奇数个数：", len([x for x in numbers if x % 2 == 1]))  # 3

# 只要「有没有」而不需要具体元素时，用 any 更省（11.2.2）：
print("是否存在 > 80：", any(x > 80 for x in numbers))        # True

# 「找全部 + 取第一个」组合时，先筛出候选再取 [0]，
# 但候选为空时 [0] 会 IndexError，可以借「空列表 or [默认值]」兜底：
candidates = [x for x in numbers if x > 20]
print("候选第一个：", candidates[0] if candidates else None)  # 45
# print([x for x in numbers if x > 200][0])   # IndexError: list index out of range
print("空候选保护：", ([x for x in numbers if x > 200] or [None])[0])   # None

# C++ 对比：
#     // C++ 找全部要 copy_if 配合 back_inserter：
#     std::vector<int> out;
#     std::copy_if(v.begin(), v.end(), std::back_inserter(out), pred);
#     // 或者手写循环 push_back。Python 一个推导式即可，且无需预先声明结果容器。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 10】字符串的 find 返回 -1，列表的 index 抛异常
# ------------------------------------------------------------------------------
sentence = "hello world"
print("find 存在的：", sentence.find("world"))     # 6
print("find 不存在的：", sentence.find("xyz"))     # -1    不抛异常，in 判断更自然

# 用 find 的结果当下标前必须先判断，否则 -1 会「从后往前」取到最后一个字符
# （sentence[-1] 是合法的负索引，不会报错，所以这种 bug 特别隐蔽）。

# 列表没有 find，只有 index；字符串两个都有（index 找不到时抛 ValueError）
print("index 存在的：", sentence.index("world"))   # 6
# print(sentence.index("xyz"))   # ValueError: substring not found

# C++ 对比：
#     // C++ 的 std::string::find 找不到时返回 std::string::npos（一个极大的无符号数），
#     // 直接当下标用会越界，比 Python 的 -1 更危险；
#     // 惯用写法：if (pos != std::string::npos) ...
#     // Python 的 -1 至少还在「合法负索引」范围内，反而更容易被误用而不报错。

print("=" * 72)
print("11.3.3 筛选")
print("=" * 72)

# ------------------------------------------------------------------------------
# 【知识点 11】列表推导式筛选：最直观、最常用
# ------------------------------------------------------------------------------
values = [5, 12, 7, 20, 3, 18]
print("保留 >= 10：", [x for x in values if x >= 10])        # [12, 20, 18]
print("同时 <= 18：", [x for x in values if 10 <= x <= 18])  # [12, 18]

# 筛选后还能顺手变换（过滤在前、变换在后，8.1 节）
print("大于 10 的平方：", [x * x for x in values if x > 10])  # [144, 400, 324]

# 原列表不会被改动 —— 推导式永远生成新列表
print("原列表：", values)        # [5, 12, 7, 20, 3, 18]

# C++ 对比：
#     // C++20 之前只能 copy_if 或手写循环；C++20 有 views::filter：
#     auto r = values | std::views::filter([](int x){ return x >= 10; });
#     // 它是惰性视图，转成容器还要一步：std::vector<int> out(r.begin(), r.end());
#     // Python 的推导式一步到位，直接得到列表。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 12】filter()：内置筛选函数，返回迭代器
# ------------------------------------------------------------------------------
# 语法：filter(判断函数, 可迭代对象)。判断函数为 True 的元素被保留；
# 条件简单时用 filter(None, ...) 去掉所有「假值」，这是最常用的形式。
mixed = [0, 1, "", "py", [], [0], None]
print("去掉假值：", list(filter(None, mixed)))     # [1, 'py', [0]]

# 也可以直接传内置函数名当判断函数（不需要 lambda）
print("只留大写：", list(filter(str.isupper, ["A", "b", "C"])))   # ['A', 'C']
print("只留数字：", list(filter(str.isdigit, ["1", "a", "23"])))  # ['1', '23']
# 复杂条件用推导式更清楚，见下一知识点（filter 还需要一个现成的函数对象）

# C++ 对比：
#     // C++ 的 std::copy_if + 谓词就是 filter：
#     std::copy_if(v.begin(), v.end(), std::back_inserter(out),
#                  [](const std::string& s){ return !s.empty(); });
#     // Python 的 filter 返回「惰性迭代器」，与 views::filter 更像，要数据得再 list()。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 13】filter() / map() 返回的是迭代器，不是列表
# ------------------------------------------------------------------------------
f = filter(None, [0, 1, 2])
print("类型：", type(f).__name__)       # filter
print("第一次：", list(f))              # [1, 2]
print("第二次：", list(f))              # []   已耗尽

m = map(str, [1, 2, 3])
print("类型：", type(m).__name__)       # map
print("转字符串：", list(m))            # ['1', '2', '3']
# map 也能换长度：list(map(len, ["a", "bb", "ccc"])) -> [1, 2, 3]

# 重要：迭代器不落地就没有 len、没有下标、也不能重复遍历
# print(len(map(str, [1, 2])))       # TypeError: object of type 'map' has no len()
print("落地后才能量长度：", len(list(map(str, [1, 2]))))    # 2

# C++ 对比：
#     // C++ 的 std::transform 必须提供一个输出区间，也就是「立刻落地」：
#     std::vector<std::string> out(v.size());
#     std::transform(v.begin(), v.end(), out.begin(), [](int x){ return std::to_string(x); });
#     // Python 的 map 是惰性的：省内存但要多一步 list()，所以推导式更常用。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 14】条件组合筛选：and / or / not 组合多个条件
# ------------------------------------------------------------------------------
words = ["Python", "go", "", "Golang", "  ", "C++"]

# 非空白 且 长度 > 2
print("非空且够长：", [w for w in words if w.strip() and len(w) > 2])
# ['Python', 'Golang', 'C++']

# 以 P 开头 或 以 G 开头（or 两侧都写完，别省括号）
print("P 或 G 开头：", [w for w in words if w.startswith("P") or w.startswith("G")])
# ['Python', 'Golang']

# 取反：排除纯空白项（not 的优先级低，习惯上写清楚）
print("去掉空白项：", [w for w in words if w.strip() != ""])
# ['Python', 'go', 'Golang', 'C++']

# C++ 对比：
#     // C++ 的 && / || 优先级与 Python 相同，但 C++ 里空串判空写 s.empty()，
#     // Python 里直接 if w 或 if w.strip()，靠真假值判断，代码更短。

print("=" * 72)
print("11.3.4 去重")
print("=" * 72)

# ------------------------------------------------------------------------------
# 【知识点 15】set 去重：最快，但会丢顺序
# ------------------------------------------------------------------------------
raw = [3, 1, 3, 2, 1]
uniq = list(set(raw))
print("去重后个数：", len(uniq))          # 3
print("按值排序查看：", sorted(uniq))     # [1, 2, 3]
print("原始顺序：", raw)                 # [3, 1, 3, 2, 1]（顺序由哈希决定，别写死）
# set 只能装「可哈希」的对象，列表不能直接放：
# print(set([[1, 2], [1, 2]]))     # TypeError: unhashable type: 'list'
print("内层先转元组：", len(set(tuple(x) for x in [[1, 2], [1, 2], [3]])))   # 2

# C++ 对比：
#     // std::set 自动去重且「升序排列」，std::unordered_set 去重但顺序不确定；
#     // Python 的 set 相当于 std::unordered_set：去重快（平均 O(n)），但顺序不可依赖。
#     // 想要「去重且有序」，C++ 用 std::set，Python 需要自己去重后 sorted。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 16】保序去重：两种常见写法
# ------------------------------------------------------------------------------
# 写法 1：循环 + not in 判断（最直观，适合讲清楚原理）
seen = []
for x in raw:
    if x not in seen:       # 注意：这里是 O(n) 查找，整体 O(n²)
        seen.append(x)
print("循环保序：", seen)          # [3, 1, 2]

# 写法 2：dict.fromkeys —— 字典在 3.7+ 保证插入顺序，键天然唯一，
# 用它把 raw 的元素当键、值统一为 None，再取键就得到「保序去重」结果。
# 推荐这种写法：一行搞定，且底层是哈希，接近 O(n)。
print("fromkeys：", list(dict.fromkeys(raw)))     # [3, 1, 2]  与循环版结果一致

# C++ 对比：
#     // C++ 的 std::unique 只能去掉「相邻重复」，所以必须先排序：
#     std::sort(v.begin(), v.end());
#     v.erase(std::unique(v.begin(), v.end()), v.end());   // 结果有序，但原顺序丢了
#     // 想保序去重，C++ 得自己维护一个 std::set 记录见过的元素：
#     std::set<int> seen; std::vector<int> out;
#     for (int x : v) if (seen.insert(x).second) out.push_back(x);
#     // 这正是 Python 里「循环 + not in」的写法，只是 Python 还能用 dict.fromkeys 代替。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 17】按字段去重：字典列表的场景
# ------------------------------------------------------------------------------
# 数据是字典时，「重复」往往指「某个字段重复」，而不是整个字典相同。
people = [
    {"name": "张三", "city": "北京"},
    {"name": "李四", "city": "上海"},
    {"name": "张三", "city": "北京"},     # 完全重复
    {"name": "王五", "city": "上海"},
]
print("原始条数：", len(people))                   # 4

# 按 name 去重：用一个 set 记录见过的字段值
seen_names = set()
unique_people = []
for p in people:
    if p["name"] not in seen_names:
        seen_names.add(p["name"])
        unique_people.append(p)
print("去重后条数：", len(unique_people))          # 3
print("留下的名字：", [p["name"] for p in unique_people])   # ['张三', '李四', '王五']
# 想按「组合字段」去重，把多个字段拼成一个字符串当键：
# set(p["name"] + "|" + p["city"] for p in people)

# C++ 对比：
#     // C++ 里「按字段去重」要自己定义相等或哈希，最省事的是只维护字段的 set：
#     std::set<std::string> seen_names;  std::vector<Person> out;
#     for (const auto& p : people)
#         if (seen_names.insert(p.name).second) out.push_back(p);
#     // 与 Python 的循环版完全对应；若想用 unordered_set，还得为 Person 特化 std::hash。

print("=" * 72)
print("本节小结")
print("=" * 72)
print("1. sum 空序列返回 0，max/min 空序列抛 ValueError；平均值要先判空避免 ZeroDivisionError；")
print("2. Python 的 / 是真除法、// 是整除，与 C++ 的整数除法规则相反，求平均时最容易翻车；")
print("3. count 只判相等且是 O(n)，条件计数用 sum(条件 for x in ...) 更短更快；")
print("4. 中位数 = 排序后取中间（偶数个取中间两数平均），比平均值更抗极端值；")
print("5. 找第一个满足条件的元素用 next(生成器, 默认值)，找不到时不会抛 StopIteration；")
print("6. list.index 找不到抛 ValueError，str.find 找不到返回 -1，两者语义不同，别混用；")
print("7. 筛选优先用列表推导式；filter/map 返回一次性迭代器，需要立刻 list() 落地；")
print("8. set 去重最快但丢顺序；保序去重用 dict.fromkeys 或「循环 + not in」；按字段去重要用 set 记录字段值。")
