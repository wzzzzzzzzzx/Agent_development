# -*- coding: utf-8 -*-
"""
================================================================================
第 11 章 序列与基础数据处理
11.4 简单算法训练
================================================================================
本节包含：
    11.4.1 最大值、最小值与平均值
    11.4.2 次数统计
    11.4.3 排名与分组基础

语法边界说明：
    本节全部用「第 3~10 章语法 + 内置函数」拼算法，不写 def、不 import，
    排序用 sorted + 元组比较（不写 lambda），统计用字典 get / items。
    重点是「手写一遍再对比内置函数」，理解内置函数到底替我们做了什么；
    演示异常的行一律注释掉并标注异常类型。
================================================================================
"""

print("=" * 72)
print("11.4.1 最大值、最小值与平均值")
print("=" * 72)

# ------------------------------------------------------------------------------
# 【知识点 1】先用内置函数：max / min / sum
# ------------------------------------------------------------------------------
nums = [12, 45, 7, 88, 23]
print("最大值：", max(nums))         # 88
print("最小值：", min(nums))         # 7
print("总和  ：", sum(nums))         # 175
print("平均值：", sum(nums) / len(nums))    # 35.0
print("元素个数：", len(nums))       # 5

# 字符串也能比大小（按码点），但结果往往没有业务意义
print("字符串最值：", max("python"), min("python"))      # y h

# C++ 对比：
#     // C++ 的标准做法：
#     int mx = *std::max_element(v.begin(), v.end());
#     int mn = *std::min_element(v.begin(), v.end());
#     int sm = std::accumulate(v.begin(), v.end(), 0);
#     double avg = static_cast<double>(sm) / v.size();      // 别忘了转型！
#     // Python 的 max/min/sum 直接返回「值」，C++ 的 max_element 返回「迭代器」，
#     // 这是两者最直观的差别；另外 C++ 的整数除法会截断，Python 的 / 不会。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 2】手写最大值：用一个「擂主」逐个比较
# ------------------------------------------------------------------------------
# 思路（打擂台）：先假定第一个元素最大，再让后面的每个元素来挑战它。
best = nums[0]
for x in nums[1:]:          # 从第二个元素开始比，第一个已经是擂主了
    if x > best:
        best = x            # 换擂主
print("手写最大值：", best)          # 88
print("与内置一致：", best == max(nums))    # True

# 想同时拿到「最大值所在的位置」，可以在换擂主时记下标：
best_index = 0
for i, x in enumerate(nums):
    if x > nums[best_index]:
        best_index = i
print("最大值下标：", best_index, " 值：", nums[best_index])    # 3  值： 88

# C++ 对比：
#     // 这正是 std::max_element 的内部逻辑：
#     auto it = v.begin();
#     for (auto p = v.begin() + 1; p != v.end(); ++p) if (*it < *p) it = p;
#     // 注意 max_element 返回的是「第一个最大元素」的迭代器，
#     // 因为比较用的是 <，相等时不更新，所以遇到并列会停在第一个。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 3】手写最小值 + 一次遍历同时求最大最小
# ------------------------------------------------------------------------------
# 求最小值只要把比较符号反过来。
worst = nums[0]
for x in nums[1:]:
    if x < worst:
        worst = x
print("手写最小值：", worst)         # 7

# 一次遍历同时维护两个擂主，比分别调用 max / min 少扫一遍数据
largest = nums[0]
smallest = nums[0]
for x in nums[1:]:
    if x > largest:
        largest = x
    if x < smallest:
        smallest = x
print("一次遍历：largest =", largest, " smallest =", smallest)     # 88  7
print("极差：", largest - smallest)          # 81

# C++ 对比：
#     // C++ 要一次遍历求两个值，只能手写循环（标准库没有合并版本）：
#     for (int x : v) { if (x > mx) mx = x; if (x < mn) mn = x; }
#     // Python 也是同理：内置函数各扫一遍，各求一个值最省事；
#     // 只有数据量很大、扫描成本高时，才值得合并成一次遍历。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 4】空序列：max / min 抛异常，sum 返回 0
# ------------------------------------------------------------------------------
empty = []
print("sum 空列表：", sum(empty))        # 0
# print(max(empty))      # ValueError: max() arg is an empty sequence
# print(min(empty))      # ValueError: min() arg is an empty sequence
print("max 空列表会抛 ValueError，所以调用前要判空")

# 两种保护写法：
print("写法 1 三元：", max(empty) if empty else None)      # None
print("写法 2 或运算：", max(empty or [0]))                # 0
# 写法 2 的原理：空列表是假值，empty or [0] 得到 [0]，于是 max([0]) = 0。

# 手写版同样要处理空序列，否则 nums[0] 就 IndexError：
# best = empty[0]        # IndexError: list index out of range
print("手写版也要判空：", empty[0] if empty else "无数据")    # 无数据

# C++ 对比：
#     // C++ 的 max_element 对空区间返回 end()，解引用就是 UB（不会抛异常，更危险）；
#     // 所以 C++ 必须写 if (!v.empty()) 才敢用。
#     // Python 抛 ValueError 至少能立刻发现，但正式代码里还是应该主动判空。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 5】手写平均值：累加 + 计数
# ------------------------------------------------------------------------------
total = 0
count = 0
for x in nums:
    total += x
    count += 1
print("累加和：", total, " 个数：", count)      # 175  5
print("平均值：", total / count)                # 35.0

# 空序列除零：
# print(0 / 0)       # ZeroDivisionError: division by zero
print("带保护的平均：", total / count if count else 0)      # 35.0

# 平均值不一定是整数，别用 // 整除：
print("真除：", total / count, " 整除：", total // count)    # 真除： 35.0  整除： 35

# 想让结果保留两位小数（不是显示截断，而是真的四舍五入）
print("保留 2 位：", round(total / count, 2))    # 35.0

# C++ 对比：
#     // C++ 的 accumulate 返回 int，除以 size() 仍是整数除法：
#     double avg = std::accumulate(v.begin(), v.end(), 0) / v.size();     // 错，得 35
#     double ok  = std::accumulate(v.begin(), v.end(), 0.0) / v.size();   // 对，得 35.0
#     // 这个坑在 C++ 里极其常见；Python 的 / 永远返回 float，不需要转型。

print("=" * 72)
print("11.4.2 次数统计")
print("=" * 72)

# ------------------------------------------------------------------------------
# 【知识点 6】用字典计数：dict.get(键, 0) + 1
# ------------------------------------------------------------------------------
# 思路：「没见过就从 0 开始，见过就 +1」。这是最通用的计数套路。
words = ["apple", "banana", "apple", "cherry", "banana", "apple"]
counts = {}
for w in words:
    counts[w] = counts.get(w, 0) + 1
print("统计结果：", counts)      # {'apple': 3, 'banana': 2, 'cherry': 1}
# 字典保持「首次插入」的顺序，所以这里的输出顺序是确定的。

# 也可以用 if 判断，但 get 写法更短：
counts2 = {}
for w in words:
    if w in counts2:
        counts2[w] += 1
    else:
        counts2[w] = 1
print("if 版结果相同：", counts2 == counts)     # True

# C++ 对比：
#     // C++ 的 std::map 有「值初始化」：访问不存在的键会自动插入 0，所以能直接 ++
#     std::map<std::string, int> counts;
#     for (const auto& w : words) ++counts[w];
#     // Python 的 dict 没有这个特性，counts[w] += 1 遇到新键会 KeyError，
#     // 所以必须用 get(w, 0) 或 try / defaultdict（collections 模块，第 13 章之后）。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 7】统计字符频次：把字符串当序列遍历
# ------------------------------------------------------------------------------
text = "hello"
freq = {}
for ch in text:
    freq[ch] = freq.get(ch, 0) + 1
print("字符频次：", freq)        # {'h': 1, 'e': 1, 'l': 2, 'o': 1}

# 只看某个字符出现几次，直接用 count 更省事（但要重复扫描）
print("l 出现：", text.count("l"))       # 2

# 忽略大小写统计：先统一成小写
mixed_case = "Hello HELLO hello"
lower_freq = {}
for ch in mixed_case.lower():
    lower_freq[ch] = lower_freq.get(ch, 0) + 1
print("小写化后：", lower_freq)
# {'h': 3, 'e': 3, 'l': 6, 'o': 3, ' ': 2}
# 注意空格也被统计进去了，实际业务里通常要先过滤掉空白。

# C++ 对比：
#     // C++ 遍历字符串拿到的是 char（字节）：
#     std::map<char, int> freq;
#     for (char c : text) ++freq[c];
#     // 对 "hello" 这种 ASCII 文本两边结果一样；
#     // 但中文时 Python 按「字符」遍历，C++ 会按 UTF-8 字节拆成 3 份。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 8】找出现最多的元素：max(dict, key=dict.get)
# ------------------------------------------------------------------------------
# max 默认比较「键」，加上 key=counts.get 就变成「比较键对应的值」。
top_word = max(counts, key=counts.get)
print("出现最多：", top_word, " 次数：", counts[top_word])     # apple  3

# 同理可以找最少（用 min），注意值为 0 的键不会出现在 counts 里
print("出现最少：", min(counts, key=counts.get))              # cherry

# 直接对 items 排序也能得到排行榜（元组对调：先比次数）
ranking = sorted([(c, w) for w, c in counts.items()], reverse=True)
print("次数排行：", ranking)
# [(3, 'apple'), (2, 'banana'), (1, 'cherry')]

# C++ 对比：
#     // C++ 找最大值对应的键要遍历一遍：
#     auto it = std::max_element(counts.begin(), counts.end(),
#                                [](auto& a, auto& b){ return a.second < b.second; });
#     // Python 的 key=counts.get 借用了「比较转换」机制，不用写循环也不用写 lambda，
#     // 这是 Python 处理「按某个字段找最值」最常用的技巧。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 9】并列最多：先求最大次数，再筛出所有并列者
# ------------------------------------------------------------------------------
# max(counts, key=counts.get) 只返回一个键；有并列时返回「第一个遇到的」，
# 因为 max 用 > 比较，相等时不替换。
tie = {"a": 2, "b": 2, "c": 1}
print("并列时取第一个：", max(tie, key=tie.get))     # a

# 要找全部并列者：先取最大值，再用推导式筛
max_n = max(counts.values())
print("最大次数：", max_n)                          # 3
winners = [w for w, c in counts.items() if c == max_n]
print("全部并列最多：", winners)                     # ['apple']

# 并列的另一种处理：把结果按次数分组，再看每组有几个
print("并列示例：", [w for w, c in tie.items() if c == max(tie.values())])   # ['a', 'b']

# C++ 对比：
#     // C++ 求「全部最大值对应的键」要遍历两遍或一遍带判断：
#     int mx = 0; for (auto& kv : counts) mx = std::max(mx, kv.second);
#     for (auto& kv : counts) if (kv.second == mx) ...;
#     // Python 的 max(values()) 与推导式分开写，逻辑更清楚，也不用管迭代器。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 10】反例：用 count 方法逐个统计是 O(n²)
# ------------------------------------------------------------------------------
# 对每个不同的元素都调用一次 list.count，每次都把整个列表扫一遍。
print("逐个 count：", [words.count(w) for w in ["apple", "banana", "cherry"]])
# [3, 2, 1]   结果对，但代价是「不同元素个数 × 列表长度」

# 数据量翻倍时，这种写法的耗时变成 4 倍；字典计数只随长度线性增长。
print("列表长度：", len(words), " 不同元素数：", len(counts))    # 6  3

# 结论：统计频次一律用字典（或第 10 章的 set / dict.fromkeys 思路），
#       不要用「对每个元素 count 一遍」的写法。

# C++ 对比：
#     // C++ 里同样存在这个反例：
#     for (auto& w : unique_words) auto c = std::count(words.begin(), words.end(), w);
#     // 复杂度同样是 O(n × k)；惯用解法也是 map 计数，两边一致。

print("=" * 72)
print("11.4.3 排名与分组基础")
print("=" * 72)

# ------------------------------------------------------------------------------
# 【知识点 11】按分数排名：负数排序法
# ------------------------------------------------------------------------------
students = [("张三", 88), ("李四", 95), ("王五", 95), ("赵六", 79), ("钱七", 60)]
print("原始数据：", students)

# 想按分数从高到低排，又不想写 lambda：把分数取负再排序，
# 于是「升序排列 -分数」就等于「降序排列分数」。
pairs = sorted([(-score, name) for name, score in students])
print("按分降序：", [(name, -neg) for neg, name in pairs])
# [('李四', 95), ('王五', 95), ('张三', 88), ('赵六', 79), ('钱七', 60)]
# 同分（-95 == -95）时元组继续比较姓名，按码点升序，所以「李」排在「王」前面。

# 想保留「同分按原始顺序」，就把原始下标也放进元组：
indexed = sorted([(-score, i, name) for i, (name, score) in enumerate(students)])
print("带原始下标：", [(name, -neg) for neg, i, name in indexed])
# [('李四', 95), ('王五', 95), ('张三', 88), ('赵六', 79), ('钱七', 60)]

# C++ 对比：
#     // C++ 用 sort + 比较器：
#     std::sort(v.begin(), v.end(), [](auto& a, auto& b){ return a.second > b.second; });
#     // 想「同分保持原顺序」必须用 std::stable_sort，普通 sort 不保证。
#     // Python 的 sorted 本身稳定，同分时自动保持原顺序（本例中姓名参与比较是副作用）。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 12】并列名次：1、1、3 式（标准竞赛排名）
# ------------------------------------------------------------------------------
# 规则：分数相同名次相同，后面的名次「跳过」被占用的位置。
# 例：95、95、88 -> 第 1、第 1、第 3（不是 1、1、2）。
prev_score = None
rank = 0
for i, (neg, name) in enumerate(pairs, start=1):
    score = -neg                     # 还原成正常分数
    if score != prev_score:          # 分数变了，名次就是当前序号
        rank = i
        prev_score = score
    print(f"  第 {rank} 名：{name}（{score} 分）")
#   第 1 名：李四（95 分）
#   第 1 名：王五（95 分）
#   第 3 名：张三（88 分）
#   第 4 名：赵六（79 分）
#   第 5 名：钱七（60 分）

# 如果需求是「1、1、2」式（不跳号），把 rank = i 改成 rank += 1 即可。
print("两种规则的差别：竞赛排名 1,1,3；密集排名 1,1,2")

# C++ 对比：
#     // C++ 也要手写这段逻辑：排序后遍历，维护 prev 与 rank：
#     int rank = 0; int prev = INT_MIN;
#     for (size_t i = 0; i < v.size(); ++i) {
#         if (v[i].score != prev) { rank = i + 1; prev = v[i].score; }
#     }
#     // Python 版本结构一样，只是用 f-string 输出更方便，不用管下标类型。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 13】按等级分组到字典：setdefault 一句搞定
# ------------------------------------------------------------------------------
# 需求：把学生按 A(>=90) / B(>=80) / C(其余) 分到三个列表里。
# setdefault(键, 默认值)：键存在就返回已有的值，不存在就先插入默认值再返回。
by_grade = {}
for name, score in students:
    grade = "A" if score >= 90 else ("B" if score >= 80 else "C")
    by_grade.setdefault(grade, []).append(name)
print("分组结果：", by_grade)
# {'B': ['张三'], 'A': ['李四', '王五'], 'C': ['赵六', '钱七']}
# 注意：字典顺序是「首次插入」的顺序，B 最先出现，所以排在最前。

# 想要按 A/B/C 顺序输出，遍历时排一下键：
for g in sorted(by_grade):
    print(f"  {g} 档：{by_grade[g]}")
#   A 档：['李四', '王五']
#   B 档：['张三']
#   C 档：['赵六', '钱七']

# C++ 对比：
#     // C++ 的 std::map 用 operator[] 就会自动建空 vector，直接 push_back：
#     std::map<std::string, std::vector<std::string>> g;
#     g[grade].push_back(name);
#     // Python 的 dict 没有「自动建默认值」，所以要 setdefault 或 get + 赋值：
#     //     by_grade[grade] = by_grade.get(grade, []) + [name]   （较慢）
#     // setdefault 写法等价于 C++ 的 operator[]，是 Python 的惯用手法。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 14】分组后统计：人数、平均分、最高分
# ------------------------------------------------------------------------------
# 人数：分组结果的列表长度
print("各档人数：", {g: len(names) for g, names in sorted(by_grade.items())})
# {'A': 2, 'B': 1, 'C': 2}

# 每档的平均分：先按档收集分数，再求平均
scores_by_grade = {}
for name, score in students:
    grade = "A" if score >= 90 else ("B" if score >= 80 else "C")
    scores_by_grade.setdefault(grade, []).append(score)
print("各档分数：", {g: sorted(scores_by_grade[g]) for g in sorted(scores_by_grade)})
# {'A': [95, 95], 'B': [88], 'C': [60, 79]}

for g in sorted(scores_by_grade):
    group = scores_by_grade[g]
    print(f"  {g} 档：{len(group)} 人，平均 {sum(group) / len(group):.1f} 分")
#   A 档：2 人，平均 95.0 分
#   B 档：1 人，平均 88.0 分
#   C 档：2 人，平均 69.5 分

# C++ 对比：
#     // C++ 要遍历 map，累加后除以 size()：
#     for (auto& [g, v] : scores_by_grade) {
#         double avg = std::accumulate(v.begin(), v.end(), 0.0) / v.size();
#     }
#     // 结构相同；注意 C++17 的结构化绑定 [g, v] 才让写法这么接近 Python。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 15】把「排名」与「分组」组合起来的小结
# ------------------------------------------------------------------------------
# 真实需求往往是：先排名，再按名次段分组，最后输出。
# 这里演示「前 40% 为优秀」这种按比例分组的思路。
total_people = len(students)
cut = total_people * 2 // 5              # 40% 的人数（向下取整）
top_names = [name for neg, name in pairs[:cut]]
print("总人数：", total_people, " 优秀名额：", cut)     # 5  2
print("优秀名单：", top_names)                          # ['李四', '王五']

# 剩下的自动落入其他档
others = [name for neg, name in pairs[cut:]]
print("其余名单：", others)                             # ['张三', '赵六', '钱七']

# 注意：按比例分组会出现「同分不同档」的情况，业务上要明确规则，
# 例如「同分同名次」时应该整组一起入档，而不是机械按人数切。

# C++ 对比：
#     // C++ 里同样是「排序 + 按索引切片」，只是切片要自己写循环或用迭代器区间：
#     std::vector<std::string> top;
#     for (size_t i = 0; i < cut; ++i) top.push_back(pairs[i].second);
#     // Python 用 pairs[:cut] 一个切片即可（第 11.1 节），不用管下标边界。

print("=" * 72)
print("本节小结")
print("=" * 72)
print("1. max / min / sum 是现成的；C++ 的 max_element 返回迭代器，Python 直接返回值；")
print("2. 手写最值用「打擂台」：先假定第一个最大，再逐个比较替换，同时可记录下标；")
print("3. max / min 对空序列抛 ValueError，sum 返回 0；调用前判空（x or [0]）是必备习惯；")
print("4. Python 的 / 永远真除、// 才整除，写平均值时不要用 //，也不需要 cast；")
print("5. 字典计数套路：counts[k] = counts.get(k, 0) + 1，能一次遍历完成频次统计；")
print("6. 找出现最多的元素用 max(counts, key=counts.get)；并列时返回第一个，需要全部并列就用推导式筛；")
print("7. 「对每个元素 count 一遍」是 O(n²) 的反例，统计频次必须用字典；")
print("8. 排名用「(分数, 姓名) 对调 + sorted」；并列名次手写 prev/rank（1,1,3 或 1,1,2）；")
print("   分组用 dict.setdefault(键, []).append(值)，等价于 C++ 的 map 下标访问。")
