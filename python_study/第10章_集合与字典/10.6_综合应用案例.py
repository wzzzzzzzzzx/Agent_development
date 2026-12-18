# -*- coding: utf-8 -*-
"""
================================================================================
第 10 章 集合与字典
10.6 综合应用案例
================================================================================
本节包含：
    10.6.1 学生信息管理
    10.6.2 通讯录管理
    10.6.3 商品库存管理

语法边界说明：
    只使用第 3~9 章已讲语法（变量、运算符、字符串、分支、循环、列表、元组、
    推导式）。不使用 enumerate/zip/sorted/sum/max/min 等第 11 章内置函数，
    也不使用 def / class / import / try，所以：求和求最大手写循环、键不存在
    先用 in/get 判断、交互式 input() 菜单留到第 13 章。
    字典按插入顺序输出，本节所有输出都是确定的，注释结果可与真实运行对照。
================================================================================
"""

print("=" * 72)
print("10.6.1 学生信息管理")
print("=" * 72)

# ------------------------------------------------------------------------------
# 【知识点 1】定结构：列表存多个学生，字典存一个学生
# ------------------------------------------------------------------------------
# 理由：学生有多个 -> 列表；每个学生有多个属性 -> 字典；
#       学号唯一 -> 可当主键，再用集合做「不重复」校验。
students = [
    {"sid": "S001", "name": "张三", "cls": "一班", "score": 88},
    {"sid": "S002", "name": "李四", "cls": "一班", "score": 92},
    {"sid": "S003", "name": "王五", "cls": "二班", "score": 75},
]
print("学生总数：", len(students))          # 3
for s in students:
    print("  " + s["sid"] + "  " + s["name"] + "  " + s["cls"]
          + "  " + str(s["score"]) + " 分")

# C++ 对比：
#     struct Student { std::string sid, name, cls; double score; };
#     std::vector<Student> students = {{"S001", "张三", "一班", 88}, ...};
#     // 结构一一对应；差别在字段是否固定：C++ 改 struct 要重编译，dict 随时能加键。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 2】查：按唯一键（学号）查一条
# ------------------------------------------------------------------------------
# 用空字典 {} 当「没找到」的哨兵：不用 try，也不用引入函数。
found = {}
for s in students:
    if s["sid"] == "S002":
        found = s
if len(found) > 0:
    print("找到 S002：" + found["name"] + "，" + str(found["score"]) + " 分")   # 李四，92 分
else:
    print("查无此人")

# C++ 对比：
#     auto it = std::find_if(students.begin(), students.end(),
#                            [](const Student& s){ return s.sid == "S002"; });
#     if (it != students.end()) { ... }
#     // C++ 用「迭代器是否等于 end()」表示没找到；Python 惯用空字典/None 当哨兵。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 3】查：按条件查一批（推导式批量筛选）
# ------------------------------------------------------------------------------
print("一班的学生：", [s["name"] for s in students if s["cls"] == "一班"])   # ['张三', '李四']
print("80~90 分的：", [s["name"] for s in students if 80 <= s["score"] <= 90])   # ['张三']
print("不及格的：", [s["name"] for s in students if s["score"] < 60])         # []

# C++ 对比：
#     std::vector<std::string> names;
#     for (auto& s : students) if (s.cls == "一班") names.push_back(s.name);
#     // 或用 std::copy_if + back_inserter；Python 推导式更短。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 4】增：追加记录，并用集合做「学号不重复」校验
# ------------------------------------------------------------------------------
sids = set()                            # 集合的 in 是 O(1)（10.1.2）
for s in students:
    sids.add(s["sid"])
print("已有学号个数：", len(sids))           # 3

new_student = {"sid": "S004", "name": "赵六", "cls": "二班", "score": 79}
if new_student["sid"] in sids:
    print("学号已存在，拒绝添加")
else:
    students.append(new_student)
    sids.add(new_student["sid"])
    print("已添加 " + new_student["name"] + "，共", len(students), "人")    # 4 人

# C++ 对比：
#     std::unordered_set<std::string> sids;
#     for (auto& s : students) sids.insert(s.sid);
#     if (!sids.count(new_student.sid)) students.push_back(new_student);
#     // 逻辑一致；C++ 还能用 insert 的返回值判断是否重复。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 5】改：按学号修改某个字段
# ------------------------------------------------------------------------------
print("改之前：", students[0])     # {'sid': 'S001', 'name': '张三', 'cls': '一班', 'score': 88}

changed = 0
for s in students:
    if s["sid"] == "S001":
        s["score"] = 95               # s 就是列表里那个字典本身
        changed = changed + 1
print("修改条数：", changed)               # 1
print("改之后：", students[0])
# {'sid': 'S001', 'name': '张三', 'cls': '一班', 'score': 95}

# C++ 对比：
#     for (auto& s : students) if (s.sid == "S001") s.score = 95;
#     // C++ 必须写 &，否则改的是副本；Python 的 for s in list 天然是引用语义。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 6】删：推导式重建 与 原地 pop 两种写法
# ------------------------------------------------------------------------------
print("删除前人数：", len(students))          # 4

# 写法 A（推荐）：用推导式造一个「不含 S004」的新列表
students = [s for s in students if s["sid"] != "S004"]
print("写法 A 之后人数：", len(students))     # 3

# 写法 B：原地删除，先找下标再 pop（列表的 pop 按下标删）
del_index = -1
for i in range(len(students)):
    if students[i]["sid"] == "S003":
        del_index = i
if del_index >= 0:
    removed = students.pop(del_index)
    print("写法 B 删掉了 " + removed["name"] + "，剩余：", len(students))    # 王五，剩余 2

# C++ 对比：
#     students.erase(std::remove_if(students.begin(), students.end(),
#                    [](const Student& s){ return s.sid == "S004"; }), students.end());
#     // 即 erase-remove 惯用法；Python 用推导式重建更直观。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 7】统计：总分、平均、最高、及格率（全部手写循环）
# ------------------------------------------------------------------------------
# 此刻 students 只剩 2 人：张三 95、李四 92
total = 0
highest = 0
highest_name = ""
pass_count = 0
for s in students:
    total = total + s["score"]
    if s["score"] >= 60:
        pass_count = pass_count + 1
    if s["score"] > highest:              # 手写「求最大」
        highest = s["score"]
        highest_name = s["name"]

count = len(students)
print("人数    ：", count)                              # 2
print("总分    ：", total)                              # 187
print("平均分  ：", round(total / count, 2))             # 93.5
print("最高分  ：", highest, "（" + highest_name + "）")  # 95 （张三）
print("及格率  ：", str(round(pass_count / count * 100, 1)) + "%")    # 100.0%

# C++ 对比：
#     double total = 0, highest = 0;
#     for (auto& s : students) { total += s.score; highest = std::max(highest, s.score); }
#     // C++ 有 std::max / std::accumulate；Python 的 max()/sum() 属于第 11 章。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 8】分组统计：字典套字典（外层是班级，内层是人数与总分）
# ------------------------------------------------------------------------------
# 换一份 4 人的数据，分组统计才有意义
students = [
    {"sid": "S001", "name": "张三", "cls": "一班", "score": 88},
    {"sid": "S002", "name": "李四", "cls": "一班", "score": 92},
    {"sid": "S003", "name": "王五", "cls": "二班", "score": 75},
    {"sid": "S004", "name": "赵六", "cls": "二班", "score": 81},
]
stats = {}
for s in students:
    cls = s["cls"]
    if cls not in stats:                  # 第一次遇到这个班，先建统计项
        stats[cls] = {"count": 0, "total": 0}
    stats[cls]["count"] = stats[cls]["count"] + 1
    stats[cls]["total"] = stats[cls]["total"] + s["score"]
print("分组统计：", stats)
# {'一班': {'count': 2, 'total': 180}, '二班': {'count': 2, 'total': 156}}

for cls in stats:
    c = stats[cls]["count"]
    t = stats[cls]["total"]
    print("  " + cls + "：" + str(c) + " 人，平均 " + str(round(t / c, 2)) + " 分")
    # 一班：2 人，平均 90.0 分 / 二班：2 人，平均 78.0 分

# C++ 对比：
#     struct Stat { int count = 0; double total = 0; };
#     std::map<std::string, Stat> stats;
#     for (auto& s : students) { auto& st = stats[s.cls]; st.count++; st.total += s.score; }
#     // C++ 的 stats[key] 会自动插入默认构造成员，Python 必须写 if key not in stats。

print("=" * 72)
print("10.6.2 通讯录管理")
print("=" * 72)

# ------------------------------------------------------------------------------
# 【知识点 9】结构：姓名 -> 电话，一个字典就是一本通讯录
# ------------------------------------------------------------------------------
# 为什么用字典：核心操作是「按人名查电话」，字典平均 O(1)，列表要 O(n)。
phone_book = {
    "张三": "13800000001",
    "李四": "13800000002",
    "王五": "13700000003",
}
print("通讯录人数：", len(phone_book))       # 3
for name, phone in phone_book.items():
    print("  " + name + " : " + phone)

# C++ 对比：
#     std::unordered_map<std::string, std::string> book = {
#         {"张三", "13800000001"}, {"李四", "13800000002"}
#     };
#     // 用途完全对应；Python 的 dict 还保留插入顺序，输出更稳定。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 10】查找：用 get 给出「查无此人」的友好提示
# ------------------------------------------------------------------------------
phone = phone_book.get("李四")
if phone is None:
    print("通讯录里没有李四")
else:
    print("李四的电话是 " + phone)          # 李四的电话是 13800000002

print("赵六 -> " + phone_book.get("赵六", "未登记"))     # 赵六 -> 未登记

# C++ 对比：
#     auto it = book.find("李四");
#     if (it != book.end()) std::cout << it->second;
#     // C++ 要比较迭代器；Python 的 get 直接返回「值或默认值」，一行搞定。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 11】新增与修改：先判重名，再用赋值写入
# ------------------------------------------------------------------------------
contact = ("赵六", "13600000004")        # 元组打包
name, number = contact                   # 解包

if name in phone_book:
    print("「" + name + "」已存在，电话为 " + phone_book[name])
else:
    phone_book[name] = number
    print("已新增：" + name + " -> " + number)      # 已新增：赵六 -> 13600000004
print("当前人数：", len(phone_book))              # 4

phone_book["张三"] = "13900000009"                # 键已存在 = 修改
print("张三改号后：", phone_book["张三"])          # 13900000009

# C++ 对比：
#     std::pair<std::string, std::string> c = {"赵六", "13600000004"};
#     auto [name, number] = c;          // C++17 结构化绑定
#     book[name] = number;              // 有则改、无则加，与 Python 一致

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 12】删除：pop 拿走号码，顺便确认删的是谁
# ------------------------------------------------------------------------------
del_name = "王五"
if del_name in phone_book:
    removed = phone_book.pop(del_name)
    print("已删除 " + del_name + "（原号码 " + removed + "）")    # 原号码 13700000003
else:
    print("「" + del_name + "」不在通讯录里")
print("删除后人数：", len(phone_book))            # 3

# C++ 对比：
#     auto it = book.find("王五");
#     if (it != book.end()) { auto num = it->second; book.erase(it); }
#     // C++ 三步，Python 的 pop 一步到位。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 13】遍历输出：对齐表格 + 按前缀筛选
# ------------------------------------------------------------------------------
print("通讯录（对齐输出）：")
print(f"{'姓名':<6}{'电话':<14}")
print("-" * 20)                        # 用短横线，不满 72 列，更像表格
for name, phone in phone_book.items():
    print(f"{name:<6}{phone:<14}")
# 张三    13900000009
# 李四    13800000002
# 赵六    13600000004

count_138 = 0
print("138 号段的人：")
for name, phone in phone_book.items():
    if phone.startswith("138"):
        count_138 = count_138 + 1
        print("  " + name + " " + phone)          # 李四 13800000002
print("共", count_138, "人")                       # 1

# C++ 对比：
#     for (const auto& [name, phone] : book)
#         if (phone.rfind("138", 0) == 0) { ... }    // C++20 才有 starts_with
#     // C++ 判前缀要写 rfind(prefix, 0) == 0，Python 直接 startswith。

print("=" * 72)
print("10.6.3 商品库存管理")
print("=" * 72)

# ------------------------------------------------------------------------------
# 【知识点 14】结构：商品名 -> 信息字典（字典套字典）
# ------------------------------------------------------------------------------
# 值为什么不是数字而是字典？因为商品有多个属性（单价、库存…），方便以后加字段。
stock = {
    "苹果": {"price": 5.5, "count": 120},
    "香蕉": {"price": 3.2, "count": 8},
    "橘子": {"price": 4.0, "count": 50},
    "葡萄": {"price": 12.0, "count": 15},
}
print("商品种类：", len(stock))              # 4
for name in stock:
    info = stock[name]
    print("  " + name + "：单价 " + str(info["price"])
          + " 元，库存 " + str(info["count"]) + " 件")

# 两层取值：stock["苹果"]["price"]，一个方括号剥一层（10.4.3）。

# C++ 对比：
#     struct Goods { double price; int count; };
#     std::unordered_map<std::string, Goods> stock;
#     // 与「字典套字典」等价，但 C++ 字段固定、类型安全。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 15】入库：老商品加数量、新商品整条录入
# ------------------------------------------------------------------------------
if "苹果" in stock:
    stock["苹果"]["count"] = stock["苹果"]["count"] + 30
    print("苹果入库 30 件，现有", stock["苹果"]["count"], "件")       # 150

if "西瓜" in stock:
    print("西瓜已存在，走入库流程")
else:
    stock["西瓜"] = {"price": 2.8, "count": 40}
    print("新商品西瓜已录入，种类数：", len(stock))                 # 5

# 注意：Python 必须先 in 判断，直接写 stock["西瓜"]["count"] = 40 会 KeyError
#       （C++ 的 operator[] 则会自动创建，省掉分支，也容易掩盖拼写错误）。

# C++ 对比：
#     stock["苹果"].count += 30;        // 已有商品：直接加
#     stock["西瓜"] = {2.8, 40};        // 新商品：整体赋值

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 16】出库：先判存在、再判数量、最后才扣减
# ------------------------------------------------------------------------------
if "葡萄" not in stock:
    print("没有这个商品")
else:
    available = stock["葡萄"]["count"]
    if 100 > available:
        print("葡萄库存不足：要出 100 件，只有", available, "件，出库失败")
    else:
        stock["葡萄"]["count"] = available - 100

if stock["香蕉"]["count"] >= 3:
    stock["香蕉"]["count"] = stock["香蕉"]["count"] - 3
    print("香蕉出库 3 件，剩余", stock["香蕉"]["count"], "件")       # 5

# 顺序不能反：先扣后查会让库存变成负数，脏数据比报错更难查。

# C++ 对比：
#     if (stock.count(name) && stock[name].count >= n) stock[name].count -= n;
#     // C++ 的 count() 就是 Python 的 in；operator[] 会自动插入缺失的键。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 17】低库存筛选：按条件从字典里挑出「该补货的」
# ------------------------------------------------------------------------------
threshold = 20
low_stock = [name for name in stock if stock[name]["count"] < threshold]
print("低于", threshold, "件的商品：", low_stock)      # ['香蕉', '葡萄']

for name in low_stock:
    print("  补货 " + name + "：只剩 " + str(stock[name]["count"]) + " 件")

low_map = {name: stock[name]["count"] for name in stock
           if stock[name]["count"] < threshold}
print("低库存字典：", low_map)                        # {'香蕉': 5, '葡萄': 15}

# C++ 对比：
#     std::vector<std::string> low;
#     for (auto& [name, g] : stock) if (g.count < 20) low.push_back(name);
#     // 对应列表推导式；要「名称->数量」的 map 还得再写一个循环。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 18】总价值统计：单价 × 数量，逐项累加
# ------------------------------------------------------------------------------
total_value = 0.0
print("各商品价值：")
for name in stock:
    value = stock[name]["price"] * stock[name]["count"]
    total_value = total_value + value
    print("  " + name + "：" + str(stock[name]["count"]) + " 件 × "
          + str(stock[name]["price"]) + " 元 = " + str(round(value, 2)) + " 元")

print("库存总价值：" + str(round(total_value, 2)) + " 元")     # 1333.0 元
print("种类数：" + str(len(stock)))                            # 5

# 核对：825.0 + 16.0 + 200.0 + 180.0 + 112.0 = 1333.0 元。

# C++ 对比：
#     double total = 0;
#     for (auto& kv : stock) total += kv.second.price * kv.second.count;
#     // 完全对应；C++ 若还要按价值排序，用 std::sort + 自定义比较器。

print("=" * 72)
print("本节小结")
print("=" * 72)
print("1. 学生信息管理 = 列表 + 字典：列表装多条记录，字典装一条记录的字段；")
print("2. 增要校验：用集合存学号做唯一性检查，set 的 in 是 O(1)；")
print("3. 删有两种：推导式重建（批量、不动原数据）与找到下标后 pop（原地删一条）；")
print("4. 改字段时 for s in list 拿到的是字典本身，s['score'] = 值 就改到了原数据；")
print("5. 统计 = 遍历 + 累加/比较/计数；分组统计用「字典套字典」，先累加再算平均；")
print("6. 通讯录 = 姓名 -> 电话 字典：查用 get、增改用赋值、删用 pop，重名先判断；")
print("7. 库存管理 = 字典套字典：出库顺序必须是「判存在 -> 判数量 -> 再扣减」；")
print("8. 三个案例的通用流程：定结构 -> 增删改查 -> 统计 -> 格式化输出。")
