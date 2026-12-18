# -*- coding: utf-8 -*-
"""
================================================================================
第 11 章 序列与基础数据处理
11.5 结构化数据处理案例
================================================================================
本节包含：
    11.5.1 成绩单分析
    11.5.2 文本词频入门
    11.5.3 简单报表整理

语法边界说明：
    本节把前面几小节的知识串成三个小案例，只用「列表 / 字典 / 元组 + 内置函数 +
    推导式 + f-string」，不写 def、不 import、不做文件读写。
    「列表套字典」是最常见的结构化数据形态（相当于 C++ 的 vector<struct>），
    所以本节的重点是「怎么在这种结构上做汇总、排序、输出」。
================================================================================
"""

print("=" * 72)
print("11.5.1 成绩单分析")
print("=" * 72)

# ------------------------------------------------------------------------------
# 【知识点 1】数据结构：列表套字典
# ------------------------------------------------------------------------------
# 一行记录 = 一个字典；多行记录 = 列表里装多个字典。
# 这种结构的好处：字段有名字，不用记「下标 2 是数学还是英语」。
students = [
    {"name": "张三", "语文": 88, "数学": 92, "英语": 79},
    {"name": "李四", "语文": 76, "数学": 95, "英语": 88},
    {"name": "王五", "语文": 92, "数学": 70, "英语": 85},
]
subjects = ["语文", "数学", "英语"]
print("记录条数：", len(students))            # 3
print("第一条记录：", students[0])
# {'name': '张三', '语文': 88, '数学': 92, '英语': 79}
print("第三个人的数学：", students[2]["数学"])     # 70

# 遍历记录：for 拿到的是字典，再用键取值
for s in students:
    print("  ", s["name"], "的语文：", s["语文"])
#   张三 的语文： 88 / 李四 的语文： 76 / 王五 的语文： 92

# C++ 对比：
#     // C++ 里对应的是 vector<Student>，Student 是结构体：
#     struct Student { std::string name; int chinese, math, english; };
#     std::vector<Student> students = {{"张三", 88, 92, 79}, ...};
#     // Python 的字典相当于「字段名到值的映射」，不需要预先声明结构，
#     // 代价是没有编译期检查：把 "数学" 写成 "数雪" 只会在运行时 KeyError。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 2】每个学生的总分与平均分
# ------------------------------------------------------------------------------
# 用推导式把某个学生的三科成绩取出来，再 sum / len。
for s in students:
    total = sum(s[sub] for sub in subjects)
    print(f"  {s['name']}：总分 {total}，平均 {total / len(subjects):.1f}")
#   张三：总分 259，平均 86.3
#   李四：总分 259，平均 86.3
#   王五：总分 247，平均 82.3

# 注意：这里不能用 sum(s) —— s 是字典，sum(dict) 会去加「键」（字符串），报错：
# print(sum(students[0]))     # TypeError: unsupported operand type(s) for +: 'int' and 'str'
# 正确做法是明确取出要加的字段，这就是推导式/生成器的作用。

# 想得到「总分列表」方便后续比较，就把结果收集起来：
totals = [sum(s[sub] for sub in subjects) for s in students]
print("总分列表：", totals)          # [259, 259, 247]

# C++ 对比：
#     // C++ 要写循环累加，且必须显式访问三个成员：
#     int total = s.chinese + s.math + s.english;
#     // 或者把成绩也放进数组里再 std::accumulate：
#     std::array<int,3> scores = {s.chinese, s.math, s.english};
#     int total2 = std::accumulate(scores.begin(), scores.end(), 0);
#     // Python 直接用 sum(s[sub] for sub in subjects)，字段名放在列表里循环取。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 3】各科平均分：按「列」汇总
# ------------------------------------------------------------------------------
# 外层循环走科目，内层用生成器把所有人在这一科的成绩取出来。
for sub in subjects:
    col = [s[sub] for s in students]
    print(f"  {sub}：总分 {sum(col)}，平均 {sum(col) / len(col):.2f}")
#   语文：总分 256，平均 85.33
#   数学：总分 257，平均 85.67
#   英语：总分 252，平均 84.00

# 也可以用「转置」的思路一次求完（11.2.1 的 zip(*...)）：
# 先把每个学生的成绩排成行，转置后每一列就对应一科。
rows = [[s[sub] for sub in subjects] for s in students]
print("成绩矩阵：", rows)        # [[88, 92, 79], [76, 95, 88], [92, 70, 85]]
print("每列之和：", [sum(col) for col in zip(*rows)])     # [256, 257, 252]
print("每列平均：", [round(sum(col) / len(col), 1) for col in zip(*rows)])
# [85.3, 85.7, 84.0]

# C++ 对比：
#     // C++ 用二维数组按列求和要写双循环，注意「外层应该是列」：
#     for (size_t j = 0; j < 3; ++j) { int sum = 0; for (size_t i = 0; i < n; ++i) sum += m[i][j]; }
#     // Python 的 zip(*rows) 把「按列」变成了「按行」，代码更直观，但要多占一份内存。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 4】每科最高分是谁：max + 推导式筛人
# ------------------------------------------------------------------------------
# 两步走：先求这一科的最高分，再筛出所有达到最高分的人（处理并列）。
for sub in subjects:
    best = max(s[sub] for s in students)
    who = [s["name"] for s in students if s[sub] == best]
    print(f"  {sub} 最高分 {best}，得主：{who}")
#   语文 最高分 92，得主：['王五']
#   数学 最高分 95，得主：['李四']
#   英语 最高分 88，得主：['李四']

# 也可以先求值再找记录：index 只能拿到「第一个」并列者，所以上面那种筛法更稳妥
math_scores = [s["数学"] for s in students]
top_math = students[math_scores.index(max(math_scores))]
print("数学第一名：", top_math["name"], top_math["数学"])     # 李四 95

# C++ 对比：
#     // C++ 要一次遍历找最大并记录对应学生：
#     const Student* best = &students[0];
#     for (auto& s : students) if (s.math > best->math) best = &s;
#     // 并列时会保留第一个；Python 的推导式筛法能一次拿到全部并列者，更好用。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 5】输出报表：f-string 对齐 + 排名
# ------------------------------------------------------------------------------
# 报表三要素：表头、每行数据、合计。对齐靠 f-string 的格式说明符：
#     {x:<8} 左对齐占 8 位    {x:>8} 右对齐    {x:^8} 居中
#     {x:>8.2f} 右对齐、保留 2 位小数
print(f"{'姓名':<6}{'语文':>6}{'数学':>6}{'英语':>6}{'总分':>8}")
print("-" * 32)
for s in students:
    total = sum(s[sub] for sub in subjects)
    print(f"{s['name']:<6}{s['语文']:>6}{s['数学']:>6}{s['英语']:>6}{total:>8}")
print("-" * 32)
sub_total = [sum(s[sub] for s in students) for sub in subjects]
print(f"{'科目合计':<6}{sub_total[0]:>6}{sub_total[1]:>6}{sub_total[2]:>6}{sum(totals):>8}")
# 注意：中文在终端里占 2 个字符宽度，而 f-string 的宽度按「字符个数」算，
# 所以含中文的列看起来会有点不齐，这是显示宽度问题，不是代码问题。

# 排名：把 (总分, 姓名) 对调后排序，得到稳定的降序榜
rank_list = sorted([(t, s["name"]) for t, s in zip(totals, students)], reverse=True)
print("总分排名：", rank_list)
# [(259, '李四'), (259, '张三'), (247, '王五')]
# 张三、李四同为 259，reverse 后按姓名降序比较，所以「李」排在「张」前。
# 想「同分保持原始顺序」应改用「(-总分, 原下标)」的写法（见 11.4.3 知识点 11）。

# C++ 对比：
#     // C++ 的对齐要靠 <iomanip>：std::cout << std::setw(6) << std::left << name;
#     // 且每设置一次只影响下一次输出，写起来比 f-string 啰嗦。
#     // 排序则要 sort + 比较器，Python 用元组对调即可，不用写比较函数。

print("=" * 72)
print("11.5.2 文本词频入门")
print("=" * 72)

# ------------------------------------------------------------------------------
# 【知识点 6】split 分词 + 大小写归一
# ------------------------------------------------------------------------------
# split() 不带参数时按「任意空白」（空格、制表、换行）切分，并自动丢弃空串。
text = "the quick brown fox jumps over the lazy dog"
words = text.split()
print("原始文本：", text)
print("分词结果：", words)
# ['the', 'quick', 'brown', 'fox', 'jumps', 'over', 'the', 'lazy', 'dog']
print("词的个数：", len(words))         # 9

# 大小写会拆散统计，所以先统一成小写（lower）
mixed = "The Quick THE"
print("原样：", mixed.split())                  # ['The', 'Quick', 'THE']
print("统一小写：", mixed.lower().split())      # ['the', 'quick', 'the']

# 指定分隔符：split(",") 只按逗号切，不会合并连续分隔符产生的空串
print("按逗号切：", "a,b,,c".split(","))        # ['a', 'b', '', 'c']

# C++ 对比：
#     // C++ 没有 split，只能用 std::getline + istringstream（需要 <sstream>）：
#     std::istringstream iss(text); std::string w;
#     while (iss >> w) words.push_back(w);        // >> 自动按空白切分
#     // Python 的 text.split() 是同一语义，但不用构造流对象；
#     // 大小写转换 C++ 要 std::transform + ::tolower，Python 一个 .lower() 就够。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 7】简单标点清洗：strip 字符集
# ------------------------------------------------------------------------------
# 真实文本里词尾常带标点，如 "dog." "barks,"，直接统计会把它们当成不同的词。
# str.strip(chars) 会去掉「两端所有出现在 chars 里的字符」，正好用来剥标点。
raw_text = "The dog barks, and the fox runs! The end."
print("原始：", raw_text)

tokens = raw_text.lower().split()
print("只 lower + split：", tokens)
# ['the', 'dog', 'barks,', 'and', 'the', 'fox', 'runs!', 'the', 'end.']
# 注意 'barks,' 带逗号、'runs!' 带感叹号，直接计数会变成两个不同的词。

cleaned = [w.strip(".,!?;:\"'") for w in tokens]
print("剥掉标点：", cleaned)
# ['the', 'dog', 'barks', 'and', 'the', 'fox', 'runs', 'the', 'end']

# 还可以过滤掉空串（某些标点会被 strip 成空串）
cleaned = [w for w in cleaned if w]
print("过滤空串后个数：", len(cleaned))       # 9

# C++ 对比：
#     // C++ 剥标点要手写循环找边界，或者 erase + remove_if：
#     w.erase(std::remove_if(w.begin(), w.end(), ::ispunct), w.end());
#     // 注意 remove_if 会删掉「所有位置」的标点，而 Python 的 strip 只删两端；
#     // 想要 Python 的等效语义，C++ 得手动判断首尾字符。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 8】字典计数 + 排序输出 Top N
# ------------------------------------------------------------------------------
counts = {}
for w in cleaned:
    counts[w] = counts.get(w, 0) + 1
print("词频：", counts)
# {'the': 3, 'dog': 1, 'barks': 1, 'and': 1, 'fox': 1, 'runs': 1, 'end': 1}
# 字典保持首次出现顺序，所以输出顺序是确定的（the 出现 3 次 = The + the + The）。

# 按次数降序取前 3：sorted 的 key 用 counts.get（不需要 lambda）
top3 = sorted(counts, key=counts.get, reverse=True)[:3]
print("Top 3 词：", top3, " 次数：", [counts[w] for w in top3])
# Top 3 词： ['the', 'dog', 'barks']  次数： [3, 1, 1]
# 除 the 外其余都是 1 次（并列）：sorted 稳定，所以并列者按「首次出现顺序」排列，
# dog 比 barks 先出现，因此 dog 排在 barks 前面。

# 想连次数一起排序，用元组对调（次数在前，次数相同再比词）
ranked = sorted([(c, w) for w, c in counts.items()], reverse=True)
print("全部排行：", ranked)
# [(3, 'the'), (1, 'runs'), (1, 'fox'), (1, 'end'), (1, 'dog'), (1, 'barks'), (1, 'and')]
# 同次数时按词降序，这只是排序规则的副产品，业务上通常不关心。

# C++ 对比：
#     // C++ 要先 map 计数，再拷进 vector 按 value 排序：
#     std::vector<std::pair<std::string,int>> v(m.begin(), m.end());
#     std::sort(v.begin(), v.end(), [](auto& a, auto& b){ return a.second > b.second; });
#     // Python 用 sorted(m, key=m.get) 直接拿到「按值排好的键」，
#     // 连 vector 都不用建，这就是 key 参数的价值。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 9】把流程串起来：一段文本 -> Top N
# ------------------------------------------------------------------------------
sample = """Python is simple. Python is powerful!
Simple code is good code."""
print("原始文本（含换行）：")
print(sample)

# 步骤：lower -> split -> 剥标点 -> 过滤空串 -> 字典计数 -> 排序取前 3
step1 = sample.lower().split()
step2 = [w.strip(".,!?;:\"'") for w in step1]
step3 = [w for w in step2 if w]
step_counts = {}
for w in step3:
    step_counts[w] = step_counts.get(w, 0) + 1
step_top = sorted(step_counts, key=step_counts.get, reverse=True)[:3]
print("词数：", len(step3))              # 11   （python 2 + is 3 + simple 2 + 其余 4）
print("Top 3：", [(w, step_counts[w]) for w in step_top])
# [('is', 3), ('python', 2), ('simple', 2)]   is 出现 3 次排第一

# 如果只要「长度 >= 3 的词」，在第 3 步加个条件即可
long_words = [w for w in step3 if len(w) >= 3]
print("长度 >= 3 的词数：", len(long_words))     # 8

# C++ 对比：
#     // C++ 里这五步会拆成五段循环，中间容器一个都不能少；
#     // Python 可以把「变换」写成链式推导式，中间结果只是临时对象，
#     // 但注意链式太长会降低可读性，正式代码里建议像上面这样分步命名。

print("=" * 72)
print("11.5.3 简单报表整理")
print("=" * 72)

# ------------------------------------------------------------------------------
# 【知识点 10】按类别汇总金额
# ------------------------------------------------------------------------------
# 原始数据：一条一笔消费，类别会重复出现。
records = [
    {"category": "餐饮", "amount": 128.5},
    {"category": "交通", "amount": 45.0},
    {"category": "餐饮", "amount": 76.5},
    {"category": "购物", "amount": 300.0},
    {"category": "交通", "amount": 15.0},
]
print("流水条数：", len(records))        # 5

# 汇总：key 是类别，value 是累加金额，套路同「字典计数」，只是 +1 换成 +金额。
summary = {}
for r in records:
    c = r["category"]
    summary[c] = summary.get(c, 0) + r["amount"]
print("汇总结果：", summary)
# {'餐饮': 205.0, '交通': 60.0, '购物': 300.0}

# 总额与笔数
total_amount = sum(summary.values())
print("总支出：", total_amount)          # 565.0
print("总笔数：", sum(1 for r in records))    # 5

# C++ 对比：
#     // C++ 用 map<string, double> 累加，注意 value 是 double 才会保留小数：
#     std::map<std::string, double> summary;
#     for (const auto& r : records) summary[r.category] += r.amount;
#     // Python 的 dict 要先 get(c, 0)，否则新键直接 += 会 KeyError。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 11】计算占比
# ------------------------------------------------------------------------------
# 占比 = 单项 / 总额。用字典推导式一次算出所有类别。
ratio = {c: amt / total_amount for c, amt in summary.items()}
print("占比（小数）：", {c: round(v, 3) for c, v in ratio.items()})
# {'餐饮': 0.363, '交通': 0.106, '购物': 0.531}

# 注意：四舍五入后各项之和可能不等于 100%，不要拿它当会计凭证
print("占比之和：", round(sum(ratio.values()), 10))      # 1.0
print("四舍五入到 1 位后相加：", sum(round(v * 100, 1) for v in ratio.values()))   # 100.0

# 若改成 2 位小数，就可能出现 99.9 或 100.1 这类结果，属正常现象。
print("保留 2 位时相加：", sum(round(v * 100, 2) for v in ratio.values()))         # 100.0
# 本例恰好仍是 100.0；换一组数据就可能不是，所以展示时通常不强调「加起来等于 100」。

# 占比最大的一类：max 配 dict.get
print("占比最高：", max(summary, key=summary.get))       # 购物

# C++ 对比：
#     // C++ 要遍历 map 再写一个新 map，或者干脆边遍历边算边输出：
#     double ratio = r.amount / total;
#     // Python 的字典推导式把「遍历 + 计算 + 组装」压缩成一行。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 12】f-string 对齐输出报表
# ------------------------------------------------------------------------------
# 表格设计：类别左对齐占 8 位，金额右对齐占 10 位（2 位小数），占比右对齐 8 位。
print(f"{'类别':<8}{'金额':>10}{'占比':>9}")
print("-" * 27)
for c in sorted(summary, key=summary.get, reverse=True):     # 按金额从大到小
    amt = summary[c]
    pct = amt / total_amount * 100
    print(f"{c:<8}{amt:>10.2f}{pct:>8.1f}%")
print("-" * 27)
print(f"{'合计':<8}{total_amount:>10.2f}{100.0:>8.1f}%")

# 输出效果（金额按从大到小，占比保留 1 位小数）：
#     表头：类别（左对齐 8 位） 金额（右对齐 10 位） 占比（右对齐 8 位 + %）
#     数据：购物 300.00 53.1% / 餐饮 205.00 36.3% / 交通 60.00 10.6%
#     末行：合计 565.00 100.0%
# 注意：中文在终端占 2 个字符宽度，而宽度是按「字符个数」算的，所以肉眼看略有偏移。

# 数字格式化速查：
print(f"保留 2 位小数：{3.14159:.2f}")      # 3.14
print(f"千分位分隔  ：{1234567:,}")         # 1,234,567
print(f"百分比形式  ：{0.531:.1%}")          # 53.1%
print(f"补零到 4 位 ：{7:04d}")              # 0007

# C++ 对比：
#     // C++ 用 <iomanip> 的 setw / setprecision / fixed / left：
#     std::cout << std::left << std::setw(8) << c
#               << std::fixed << std::setprecision(2) << std::setw(10) << amt;
#     // 每换一个字段都要重设一次 setw（它只对下一次输出生效），
#     // Python 的格式说明符写在字符串里，一眼能看出整行的排版。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 13】报表的常见收尾：排序、缺失类别补零、导出为行
# ------------------------------------------------------------------------------
# 需求 1：按金额降序输出（已在上一条用 sorted(key=summary.get) 实现）
print("金额降序：", sorted(summary, key=summary.get, reverse=True))
# ['购物', '餐饮', '交通']

# 需求 2：固定类别顺序输出，缺失的补 0（报表常见要求）
all_categories = ["餐饮", "交通", "购物", "娱乐"]
rows = []
for c in all_categories:
    amt = summary.get(c, 0)                    # 缺失就取 0，不用写 if 判断
    rows.append((c, amt, round(amt / total_amount * 100, 1)))
print("补齐后的行：", rows)
# [('餐饮', 205.0, 36.3), ('交通', 60.0, 10.6), ('购物', 300.0, 53.1), ('娱乐', 0, 0.0)]

# 需求 3：把每行拼成一行文本，方便后续写入文件（文件操作在第 14 章）
lines = [f"{c},{amt:.2f},{pct:.1f}%" for c, amt, pct in rows]
print("CSV 行：")
for line in lines:
    print("  ", line)
#    餐饮,205.00,36.3%
#    交通,60.00,10.6%
#    购物,300.00,53.1%
#    娱乐,0.00,0.0%

# C++ 对比：
#     // C++ 拼 CSV 行通常用 std::ostringstream 累加，再 to_string 取结果；
#     // Python 用 f-string + join 一行列表推导式就能生成全部行文本，
#     // 这也是为什么 Python 更适合做「数据整理脚本」这类一次性任务。

print("=" * 72)
print("本节小结")
print("=" * 72)
print("1. 「列表套字典」是最常见的结构化数据：外层遍历记录，内层用字段名取值；")
print("2. 汇总一个学生的总分用 sum(s[sub] for sub in subjects)，不能直接 sum(s)(那是加键)；")
print("3. 按列汇总是「外层科目 + 内层生成器」，也可以用 zip(*rows) 转置后按行处理；")
print("4. 每科最高分：先 max 求值，再用推导式筛出全部并列者，避免 index 只取第一个；")
print("5. 报表对齐靠 f-string：{x:<8} 左对齐、{x:>8.2f} 右对齐保留两位，中文宽度会导致视觉偏移；")
print("6. 词频五步：lower -> split -> strip 去标点 -> 过滤空串 -> 字典计数，最后按次数排序取 Top N；")
print("7. 排序取 Top N 用 sorted(counts, key=counts.get, reverse=True)[:n]，sorted 稳定所以并列顺序可预测；")
print("8. 金额汇总把「+1」换成「+金额」；占比 = 单项 / 总额；固定类别顺序 + summary.get(c, 0) 补零是报表收尾手法。")
