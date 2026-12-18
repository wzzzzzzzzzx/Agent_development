# -*- coding: utf-8 -*-
"""
================================================================================
第 9 章 列表与元组
9.6 列表与元组应用案例
================================================================================
本节包含：
    9.6.1 成绩统计（平均 / 最高 / 最低 / 及格率 / 排序后输出）
    9.6.2 购物车数据处理（增删改、计算总价、去重前先计数）
    9.6.3 批量信息整理（平行列表按索引配对输出表格、简单去重与排序）

语法边界说明：
    本节只使用第 3~8 章语法 + 9.1~9.5 的列表元组知识。
    集合与字典属第 10 章，所以「按名字查价格」「按城市分组」这类需求一律用
    「平行列表 + index()」实现，不用 dict；
    enumerate / zip / sorted 等内置函数属第 11 章，所以「配对遍历」用
    for i in range(len(lst)) 实现，「不改变原列表的排序」用「副本 + sort()」实现；
    def / class / import 属第 12~17 章，本文件不出现（所有步骤都写成顺序代码）。
    会抛异常的行一律注释掉，并在行尾写明异常类型。
================================================================================
"""

print("=" * 72)
print("9.6.1 成绩统计")
print("=" * 72)

# ------------------------------------------------------------------------------
# 【知识点 1】基本统计：人数、总分、平均分、最高分、最低分
# ------------------------------------------------------------------------------
scores = [78, 92, 55, 61, 88, 45, 73, 96, 60, 82]
print("成绩表：", scores)
print("人数：", len(scores))                  # 10
print("总分：", sum(scores))                  # 730
print("平均分：", sum(scores) / len(scores))   # 73.0
print("最高分：", max(scores))                # 96
print("最低分：", min(scores))                # 45
print("极差：", max(scores) - min(scores))     # 51

# 用循环自己算一遍总分，验证 sum 的结果（理解 sum 到底做了什么）
total = 0
for s in scores:
    total = total + s
print("循环求和：", total, " 与 sum 一致：", total == sum(scores))    # 730 True

# 保留小数位用 round（第 3 章）；注意它是「四舍六入五成双」，不是严格的四舍五入
avg = sum(scores) / len(scores)
print("保留 1 位小数：", round(avg, 1), " 取整：", round(avg))    # 73.0 73

# C++ 对比：
#     std::vector<int> scores{78, 92, 55, 61, 88, 45, 73, 96, 60, 82};
#     int total = std::accumulate(scores.begin(), scores.end(), 0);
#     double avg = static_cast<double>(total) / scores.size();    // 必须显式转型
#     int hi = *std::max_element(scores.begin(), scores.end());
#     // C++ 整数除法会截断，必须写 static_cast<double>；
#     // Python 的 / 是真除法（第 4 章），total / count 天然得到浮点数。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 2】及格率：循环计数 + 名单拆分
# ------------------------------------------------------------------------------
passed_count = 0
failed_count = 0
for s in scores:
    if s >= 60:
        passed_count = passed_count + 1
    else:
        failed_count = failed_count + 1
print("及格人数：", passed_count)             # 8
print("不及格人数：", failed_count)           # 2
print("人数校验：", passed_count + failed_count == len(scores))     # True
print("及格率：", passed_count / len(scores) * 100)                 # 80.0

# 用推导式把名单拆开，再单独统计（第 8 章）
passed_scores = [s for s in scores if s >= 60]
failed_scores = [s for s in scores if s < 60]
print("及格分数：", passed_scores)      # [78, 92, 61, 88, 73, 96, 60, 82]
print("不及格分数：", failed_scores)    # [55, 45]
print("及格同学平均分：", sum(passed_scores) / len(passed_scores))    # 78.75
print("优秀人数（>= 90）：", len([s for s in scores if s >= 90]))      # 2

# C++ 对比：
#     int passed = std::count_if(scores.begin(), scores.end(),
#                                [](int s){ return s >= 60; });
#     // C++ 用 count_if + lambda 一行完成计数；
#     // Python 用「循环 + 计数」或「推导式 + len」，读起来更接近自然语言。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 3】排序后输出排名（先复制，别打乱原始数据）
# ------------------------------------------------------------------------------
ranked = scores[:]             # 切片复制一份，原成绩表保留原顺序
ranked.sort(reverse=True)      # 从高到低
print("降序排名：", ranked)     # [96, 92, 88, 82, 78, 73, 61, 60, 55, 45]
print("原始成绩表没被改动：", scores[0] == 78 and scores[-1] == 82)    # True

# 输出前三名（用下标遍历；enumerate 属第 11 章，本节不用）
print("前三名：")
for i in range(3):
    print("  第", i + 1, "名：", ranked[i], "分")
# 第 1 名 96 / 第 2 名 92 / 第 3 名 88

# 名次表（用 | 分隔，避开中文宽度对不齐的问题）
print("名次 | 分数")
for i in range(len(ranked)):
    print("|", i + 1, "|", ranked[i], "|")

# 找最高分在「原表」中第一次出现的位置
top = max(scores)
print("最高分", top, "在原表中的下标：", scores.index(top))    # 96 在下标 7
print("有并列最高分时，index 只会给出第一个")

# C++ 对比：
#     std::vector<int> ranked = scores;                 // 一行就是拷贝
#     std::sort(ranked.begin(), ranked.end(), std::greater<int>());
#     // C++ 的 = 是深拷贝；Python 必须先写 scores[:]，
#     // 否则 ranked = scores 只是别名，排序会把原表一起改掉（9.4.1 知识点 3）。

print("=" * 72)
print("9.6.2 购物车数据处理")
print("=" * 72)

# ------------------------------------------------------------------------------
# 【知识点 4】三个平行列表表示购物车，并按行输出
# ------------------------------------------------------------------------------
cart_names = ["苹果", "香蕉", "牛奶"]
cart_prices = [5.5, 3.0, 12.0]
cart_qty = [3, 2, 1]

print("商品 | 单价 | 数量")
for i in range(len(cart_names)):
    print("|", cart_names[i], "|", cart_prices[i], "|", cart_qty[i], "|")
# | 苹果 | 5.5 | 3 |
# | 香蕉 | 3.0 | 2 |
# | 牛奶 | 12.0 | 1 |

# 三个列表长度必须一致，否则按下标取值就会错位甚至越界
print("三个列表长度一致：", len(cart_names) == len(cart_prices) == len(cart_qty))   # True

# C++ 对比：
#     // C++ 一般定义 struct Item { string name; double price; int qty; };
#     // 再用 std::vector<Item>，一个元素装一条完整记录；
#     // Python 的类属第 16 章，本节先用「平行列表」，
#     // 代价是增删时必须三个列表同步操作，非常容易漏。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 5】增加商品：三个列表同步追加
# ------------------------------------------------------------------------------
cart_names.append("面包")
cart_prices.append(8.0)
cart_qty.append(2)
print("添加面包后：", cart_names)      # ['苹果', '香蕉', '牛奶', '面包']
print("数量表同步：", cart_qty)        # [3, 2, 1, 2]
print("长度：", len(cart_names))        # 4

# C++ 对比：
#     items.push_back(Item{"面包", 8.0, 2});      // 一条记录一次搞定
#     // 平行列表要写三行 append，少写一行就会「长度不一致」；
#     // 这也是工程上更推荐「打包成元组 / 对象」而不是平行列表的原因。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 6】修改数量：先找下标，再改对应位置
# ------------------------------------------------------------------------------
target = "香蕉"
if target in cart_names:                 # 先判断存在，避免 index 抛 ValueError
    i = cart_names.index(target)
    old_qty = cart_qty[i]
    cart_qty[i] = 5                      # 数量改成 5
    print(target, "数量从", old_qty, "改为", cart_qty[i])    # 从 2 改为 5
else:
    print(target, "不在购物车里")

# 量价对应关系靠「下标一致」维持，改动时一定成对处理；
# 只改了一个列表不会报错，但后面算总价就会错——这种 bug 最难查。

# C++ 对比：
#     auto it = std::find_if(items.begin(), items.end(),
#                            [](const Item& it){ return it.name == "香蕉"; });
#     if (it != items.end()) it->qty = 5;
#     // C++ 定位后直接改成员；Python 定位后改平行列表的对应下标，
#     // 逻辑相同，但少了编译期保护，更脆弱。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 7】删除商品：三个列表一起删
# ------------------------------------------------------------------------------
target = "牛奶"
if target in cart_names:
    i = cart_names.index(target)
    del cart_names[i]                    # 按下标删，保证三个列表删的是同一条
    del cart_prices[i]
    del cart_qty[i]
print("删除牛奶后：", cart_names)        # ['苹果', '香蕉', '面包']
print("单价表：", cart_prices)           # [5.5, 3.0, 8.0]
print("数量表：", cart_qty)              # [3, 5, 2]

# 想「删完还知道删了什么」，就让 pop 把值交给变量
removed_qty = cart_qty.pop()             # 删最后一个
removed_name = cart_names.pop()
removed_price = cart_prices.pop()
print("临时移除：", removed_name, removed_price, "元 x", removed_qty)    # 面包 8.0 元 x 2
print("还剩：", cart_names)              # ['苹果', '香蕉']

# C++ 对比：
#     items.erase(items.begin() + i);          // 一条记录一次删除
#     // 平行列表必须删三次，且顺序不能错（先删错一个，后面的下标就全错位）。
#     // 删除是平行列表最容易出错的操作。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 8】计算总价：单价 × 数量后累加
# ------------------------------------------------------------------------------
print("当前购物车：", cart_names)        # ['苹果', '香蕉']
total = 0.0
for i in range(len(cart_names)):
    subtotal = cart_prices[i] * cart_qty[i]
    total = total + subtotal
    print("  ", cart_names[i], "：", cart_prices[i], "x", cart_qty[i], "=", subtotal)
# 苹果 5.5 x 3 = 16.5 / 香蕉 3.0 x 5 = 15.0
print("总价：", total)                   # 31.5

# 顺手统计「一共几件」（数量求和，不是种类数）
item_count = 0
for q in cart_qty:
    item_count = item_count + q
print("商品件数：", item_count, " 种类数：", len(cart_names))     # 8  2

# C++ 对比：
#     double total = 0.0;
#     for (const auto& it : items) total += it.price * it.qty;
#     // 打包成结构时一行搞定；平行列表就得按下标同时读三个列表。
#     // 金额用 double 都有精度问题（0.1 + 0.2 != 0.3），
#     // 工程上要用「以分为单位的整数」，两边都要注意。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 9】合并重复商品：一定要「先计数，再去重」
# ------------------------------------------------------------------------------
# 用户多次点「加入购物车」，记录里同一商品会出现多次
raw_items = ["苹果", "香蕉", "苹果", "牛奶", "苹果", "香蕉"]
print("原始记录：", raw_items)

# 正确做法：一边去重、一边计数（两个平行列表：商品名 + 出现次数）
uniq_names = []
uniq_times = []
for item in raw_items:
    if item in uniq_names:
        k = uniq_names.index(item)            # 已经记过，计数 +1
        uniq_times[k] = uniq_times[k] + 1
    else:
        uniq_names.append(item)               # 第一次见到，新增一条
        uniq_times.append(1)
print("去重后的商品：", uniq_names)           # ['苹果', '香蕉', '牛奶']
print("各自份数：    ", uniq_times)           # [3, 2, 1]

# 用 count 也能得到同样结果（更直观，但每个商品都要扫一遍原列表）
for name in uniq_names:
    print("  ", name, "出现", raw_items.count(name), "次")
# 苹果 3 次 / 香蕉 2 次 / 牛奶 1 次

# 按「份数」算钱：价格表按商品种类给出，用 index 查单价
catalog_names = ["苹果", "香蕉", "牛奶"]
catalog_prices = [5.5, 3.0, 12.0]
total = 0.0
for i in range(len(uniq_names)):
    p = catalog_prices[catalog_names.index(uniq_names[i])]
    total = total + p * uniq_times[i]
print("按份数计算的总价：", total)            # 34.5（16.5 + 6.0 + 12.0）

# 错误做法：先去重，再按「每种 1 份」算钱 —— 直接少算钱
wrong_total = 0.0
for name in uniq_names:
    wrong_total = wrong_total + catalog_prices[catalog_names.index(name)]
print("先去重再按 1 份算：", wrong_total)     # 20.5（少了 14.0）
print("所以顺序必须是：先计数，再去重（或去重的同时计数）")

# C++ 对比：
#     std::map<std::string, int> cnt;              // 字典最合适（第 10 章）
#     for (const auto& s : raw_items) ++cnt[s];
#     // C++ 用 std::map / unordered_map 天然是「键 -> 数量」；
#     // 本章还没学字典，只能用「两个平行列表 + index」，复杂度 O(n²)，
#     // 第 10 章学完字典后这段代码可以缩成几行。

print("=" * 72)
print("9.6.3 批量信息整理")
print("=" * 72)

# ------------------------------------------------------------------------------
# 【知识点 10】平行列表按索引配对，输出成表格
# ------------------------------------------------------------------------------
stu_names = ["小明", "小红", "小刚", "小美"]
stu_ages = [18, 17, 19, 18]
stu_cities = ["北京", "上海", "北京", "广州"]

print("姓名 | 年龄 | 城市")
for i in range(len(stu_names)):
    print("|", stu_names[i], "|", stu_ages[i], "|", stu_cities[i], "|")
# | 小明 | 18 | 北京 |
# | 小红 | 17 | 上海 |
# | 小刚 | 19 | 北京 |
# | 小美 | 18 | 广州 |

print("总人数：", len(stu_names), " 平均年龄：", sum(stu_ages) / len(stu_ages))   # 4  18.0

# 先把每条记录打包成元组，再用 for 解包输出（更清楚也不容易错位）
rows = []
for i in range(len(stu_names)):
    rows.append((stu_names[i], stu_ages[i], stu_cities[i]))
for name, age, city in rows:              # for 循环里解包（9.5.3）
    print("  ", name, age, city)

# C++ 对比：
#     for (size_t i = 0; i < names.size(); ++i)
#         std::cout << names[i] << ages[i] << cities[i];
#     // 第 11 章的 zip() 能让 Python 写成 for n, a, c in zip(...)，本节按规定不用，
#     // 先用 range(len()) 下标法，逻辑和 C++ 完全一致。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 11】简单去重与计数（不用集合）
# ------------------------------------------------------------------------------
# 城市去重：保持「第一次出现的顺序」
unique_cities = []
for c in stu_cities:
    if c not in unique_cities:
        unique_cities.append(c)
print("去重后的城市：", unique_cities)      # ['北京', '上海', '广州']

# 每个城市有几个人：count 逐个统计
for c in unique_cities:
    print("  ", c, "有", stu_cities.count(c), "人")
# 北京 2 人 / 上海 1 人 / 广州 1 人

# 另一种去重：先排序，再跳过「相邻重复项」
sorted_cities = stu_cities[:]
sorted_cities.sort()
print("排序后：", sorted_cities)            # ['上海', '北京', '北京', '广州']
dedup = []
for c in sorted_cities:
    if len(dedup) == 0 or dedup[-1] != c:   # 和上一个不同才收集
        dedup.append(c)
print("排序去重（顺序会变）：", dedup)      # ['上海', '北京', '广州']

# 两种去重的取舍：
#     新列表 + in   -> 保持原始顺序，O(n²)
#     先排序再跳重  -> 顺序变成码点序，O(n log n)
print("结论：要保留原始顺序用第一种；允许改顺序、数据量大用第二种")

# C++ 对比：
#     std::sort(v.begin(), v.end());
#     v.erase(std::unique(v.begin(), v.end()), v.end());     // 「排序 + 跳重」
#     // std::unique 只删「相邻重复项」，必须配合 sort 才等价于去重，
#     // 与上面第二段代码思路完全一致。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 12】按某个字段排序，但整行信息要跟着走（元组打包）
# ------------------------------------------------------------------------------
# 反例：只排年龄，姓名和城市立刻错位（9.4.3 知识点 13 的坑）
wrong_ages = stu_ages[:]
wrong_ages.sort()
print("只排年龄：", wrong_ages)             # [17, 18, 18, 19]
print("姓名还是原顺序：", stu_names)        # ['小明', '小红', '小刚', '小美']
print("此时「小明 - 17」是错的对应关系")

# 正解：把整行打包成元组，排序时整行一起动
people = []
for i in range(len(stu_names)):
    people.append((stu_ages[i], stu_names[i], stu_cities[i]))
people.sort()                               # 元组逐项比较，先比年龄
print("按年龄升序：", people)
# [(17, '小红', '上海'), (18, '小明', '北京'), (18, '小美', '广州'), (19, '小刚', '北京')]

for age, name, city in people:
    print("  ", name, "今年", age, "岁，来自", city)
# 小明和小美都是 18 岁，按姓名的码点再比较：「明」(U+660E) < 「美」(U+7F8E)

# 二级排序：把主排序字段放前面即可，一次 sort 搞定
by_city = []
for i in range(len(stu_names)):
    by_city.append((stu_cities[i], stu_ages[i], stu_names[i]))
by_city.sort()                              # 先比城市，再比年龄
print("先按城市、再按年龄：", by_city)
# [('上海', 17, '小红'), ('北京', 18, '小明'), ('北京', 19, '小刚'), ('广州', 18, '小美')]
print("城市次序是码点序：上海(19978) < 北京(21271) < 广州(24191)")
print("想要「北京、上海、广州」这种自定义顺序，需要自己写映射规则（第 11 章 key 更合适）")

# C++ 对比：
#     std::vector<std::tuple<int, std::string, std::string>> people;
#     people.emplace_back(18, "小明", "北京");
#     std::sort(people.begin(), people.end());      // tuple 也是逐项比较
#     // 与 Python 完全同构：把相关字段打包成一个元素，排序才安全；
#     // C++ 想自定义顺序要写比较器，Python 可以先调整元组里的字段顺序。

print("=" * 72)
print("本节小结")
print("=" * 72)
print("1. 统计四件套：len 求人数、sum 求总分、max / min 求极值，平均分用 sum / len（真除法得浮点）；")
print("2. 及格率 = 及格人数 / 总人数 * 100；人数用「循环 + 计数」或「推导式 + len」都行；")
print("3. 排名要先 scores[:] 复制再 sort，否则原成绩表被打乱；index 只返回第一个匹配下标；")
print("4. 购物车用三个平行列表时，增删改必须同步操作，删除最容易错位，能打包成元组就别用平行列表；")
print("5. 总价 = 单价 × 数量再累加；件数是数量求和，种类数是 len(名字列表)，两者别混；")
print("6. 合并重复商品必须「先计数、再去重」：先去重会把「买了几份」这个信息直接丢掉；")
print("7. 去重两种套路：新列表 + in（保原始顺序，O(n²)）、排序后跳过相邻重复（变序，O(n log n)）；")
print("8. 按字段排序且整行要跟着走，就把整行打包成元组再 sort；主排序字段放前面即可二级排序。")
