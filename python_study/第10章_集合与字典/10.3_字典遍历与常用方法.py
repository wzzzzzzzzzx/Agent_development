# -*- coding: utf-8 -*-
"""
================================================================================
第 10 章 集合与字典
10.3 字典遍历与常用方法
================================================================================
本节包含：
    10.3.1 keys()、values()、items()
    10.3.2 get()、update()、pop()
    10.3.3 遍历字典的常见模式

语法边界说明：
    只使用第 3~9 章已讲语法（变量、运算符、字符串、分支、循环、列表、元组、
    推导式）。本节不使用 enumerate()、zip()、sorted()、sum() 等第 11 章的内置
    函数，也不使用 def / class / import / try，因此「键不存在就报错」「边遍历边
    修改就报错」这两种情况只能在注释里演示，运行代码中一律换成安全写法。
    字典按「插入顺序」遍历（3.7+ 保证），所以本节注释里的输出顺序是确定的。
================================================================================
"""

print("=" * 72)
print("10.3.1 keys()、values()、items()")
print("=" * 72)

# 本节统一使用这个字典做演示：
student = {"name": "张三", "age": 20, "score": 88}
print("student =", student)
print("长度    =", len(student))          # 3

# ------------------------------------------------------------------------------
# 【知识点 1】keys()：拿到「所有键」
# ------------------------------------------------------------------------------
keys = student.keys()
print("student.keys() =", keys)                       # dict_keys(['name', 'age', 'score'])
print("type           =", type(keys))                 # <class 'dict_keys'>
print("个数           =", len(keys))                  # 3

# 遍历键（最常见的用法）
for k in keys:
    print("  键：", k)
    # 输出顺序：name / age / score（插入顺序）

# 判断某个键在不在，可以直接对视图用 in
print("'name' in keys  =", "name" in keys)            # True
print("'身高' in keys  =", "身高" in keys)            # False

# 想当列表用（要下标、要反复遍历）就转一下
key_list = list(keys)
print("list(keys)      =", key_list)                  # ['name', 'age', 'score']
print("按下标取第一个  =", key_list[0])               # name

# C++ 对比：
#     for (auto& kv : m) std::cout << kv.first;        // 直接遍历拿到 pair
#     // C++ 没有「只拿键」的独立函数，要么遍历整个 map 取 first，
#     // 要么用 C++20 的 views::keys(m)。
#     // Python 的 keys() 是字典自带的方法，语义更直白。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 2】values()：拿到「所有值」
# ------------------------------------------------------------------------------
values = student.values()
print("student.values() =", values)                   # dict_values(['张三', 20, 88])
print("type             =", type(values))             # <class 'dict_values'>

for v in values:
    print("  值：", v)          # 张三 / 20 / 88

# 注意：字典的值可以重复，所以 values() 里也会有重复；用 in 判断值是可以的。
scores = {"语文": 90, "数学": 90, "英语": 85}
print("values 有重复：", scores.values())             # dict_values([90, 90, 85])
print("90 在不在值里：", 90 in scores.values())       # True

# C++ 对比：
#     for (auto& kv : m) std::cout << kv.second;       // 取 second 就是值
#     // C++20：for (auto& v : m | std::views::values)
#     // Python 一个 values() 方法解决，且返回值可以用来做 in 判断。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 3】items()：拿到「键值对」，是遍历字典的主力
# ------------------------------------------------------------------------------
items = student.items()
print("student.items() =", items)
# dict_items([('name', '张三'), ('age', 20), ('score', 88)])
print("type            =", type(items))               # <class 'dict_items'>

# 每一项都是「二元组」（第 9 章），所以可以按下标取
first = list(items)[0]
print("第一项          =", first)                     # ('name', '张三')
print("第一项的键/值   =", first[0], "/", first[1])     # name / 张三

# 最常用：for 里直接「解包」成两个变量（第 9 章的元组解包）
for k, v in student.items():
    print("  ", k, "->", v)
    # name -> 张三 / age -> 20 / score -> 88

# 如果不想解包，也可以把每一项当成整体
for pair in student.items():
    print("  整体取出：", pair)                       # ('name', '张三') ...

# C++ 对比：
#     for (const auto& [k, v] : m) {                    // C++17 结构化绑定
#         std::cout << k << "->" << v << "\n";
#     }
#     // for (auto& kv : m) { kv.first, kv.second }    // C++11 的老写法
#     // Python 的 `for k, v in d.items()` 与 C++17 的结构化绑定几乎一模一样，
#     // 但 C++ 的 map 按 key 排序遍历，Python 按插入顺序遍历。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 4】三个方法返回的是「视图对象」，不是列表
# ------------------------------------------------------------------------------
# 视图对象的特点：
#     1) 不复制数据，省内存；
#     2) 字典变了，视图立刻跟着变（是「活的窗口」）；
#     3) 不支持下标访问。
# print(student.keys()[0])      # TypeError: 'dict_keys' object is not subscriptable
print("keys()[0] 会抛 TypeError：'dict_keys' object is not subscriptable")

# 演示「活的窗口」：先拿视图，再改字典
view = student.keys()
print("改之前 view =", view)                 # dict_keys(['name', 'age', 'score'])
student["city"] = "北京"                      # 新增一个键
print("新增后 view =", view)                 # dict_keys(['name', 'age', 'score', 'city'])
print("视图自动变了，说明它没有复制数据")

# 注意：视图在遍历过程中也不能改字典大小（见知识点 12）

# C++ 对比：
#     // C++ 里想要「活的视图」得写很复杂的代码（如自定义迭代器），
#     // 一般做法是拷贝一份：std::vector<std::string> ks; for (auto& kv : m) ks.push_back(kv.first);
#     // Python 的 dict_keys 本身就是轻量视图，无需拷贝。

print("=" * 72)
print("10.3.2 get()、update()、pop()")
print("=" * 72)

# ------------------------------------------------------------------------------
# 【知识点 5】get()：取值但「不抛异常」，键不存在时给默认值
# ------------------------------------------------------------------------------
config = {"host": "localhost", "port": 8080}
print("config =", config)

# 一个参数：键不存在时返回 None
print("get('host')      =", config.get("host"))          # localhost
print("get('timeout')   =", config.get("timeout"))       # None

# 两个参数：键不存在时返回你指定的默认值
print("get('timeout', 30) =", config.get("timeout", 30))   # 30
print("get('port', 80)    =", config.get("port", 80))      # 8080（键存在，用真实值）

# 对比一下三种取值的「失败方式」：
#     config["timeout"]          -> KeyError，程序中断
#     config.get("timeout")      -> None，需要自己判断 None
#     config.get("timeout", 30)  -> 30，最省心
# print(config["timeout"])       # KeyError: 'timeout'
print("config['timeout'] 会抛 KeyError: 'timeout'")

# C++ 对比：
#     config.at("timeout");                     // 抛 std::out_of_range，类似 Python 的 []
#     config.count("timeout") ? config["timeout"] : 30;     // 手工模拟 get
#     // C++ 没有内置的 get(键, 默认值)，要么写三元表达式，要么用
#     // config.find(...) != end() 判断，都很啰嗦。这是 Python 的便利之一。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 6】get() 的三个经典用途
# ------------------------------------------------------------------------------
# 用途 1：计数（键不存在时当 0，存在时加 1）—— 词频统计的标准写法
counts = {}
for ch in "abacb":
    counts[ch] = counts.get(ch, 0) + 1
print("用途 1 计数：", counts)          # {'a': 2, 'b': 2, 'c': 1}

# 用途 2：读配置时给「兜底默认值」
settings = {"theme": "dark"}
theme = settings.get("theme", "light")
font_size = settings.get("font_size", 14)
print("用途 2 取配置：theme =", theme, " font_size =", font_size)   # dark  14

# 用途 3：判断键是否存在（用 get 返回 None 做「哨兵」）
user = {"name": "李四"}
if user.get("email") is None:
    print("用途 3 判断：没有 email 字段，走默认逻辑")
# 说明：None 是「单例对象」，判断它用 is None 是惯用写法；
#       但不要用 is 去比较字符串/数字这类字面量（第 4 章讲过，is 比的是「同一个对象」）。

# C++ 对比：
#     // 用途 1 对应的 C++ 写法：
#     if (counts.count(ch)) ++counts[ch]; else counts[ch] = 1;
#     // 或直接 ++counts[ch]; 利用 operator[] 默认构造 0 的特性（但读操作会插入）
#     // Python 的 counts.get(ch, 0) + 1 一行解决，且不会「读时写入」。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 7】update()：用另一个字典「批量更新」
# ------------------------------------------------------------------------------
profile = {"name": "王五", "age": 25}
print("更新前：", profile)               # {'name': '王五', 'age': 25}

# 传入一个字典：键存在的覆盖，键不存在的新增
profile.update({"age": 26, "city": "上海"})
print("更新后：", profile)               # {'name': '王五', 'age': 26, 'city': '上海'}
print("age 被覆盖、city 被新增")

# update() 也能接收「二元组列表」，效果一样
profile.update([("age", 27), ("job", "工程师")])
print("用列表更新：", profile)            # {'name': '王五', 'age': 27, 'city': '上海', 'job': '工程师'}

# 关键字参数形式（键必须是合法变量名）
profile.update(country="中国")
print("用关键字更新：", profile)          # 末尾追加 'country': '中国'

# 坑：update 是「浅合并」，同名键直接被覆盖，不会做深层次合并
info = {"addr": {"city": "北京", "zip": "100000"}}
info.update({"addr": {"city": "上海"}})
print("嵌套字典被整体覆盖：", info)       # {'addr': {'city': '上海'}}

# C++ 对比：
#     m.insert_or_assign("age", 26);            // C++17，单个键
#     for (auto& kv : other) m[kv.first] = kv.second;   // 批量合并要自己写循环
#     // Python 一句 update() 完成批量「覆盖 + 新增」，语义等价于
#     // C++ 的 map::merge 加上 insert_or_assign 的组合。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 8】pop()：删除并返回值（可带默认值），以及与 del 的分工
# ------------------------------------------------------------------------------
stock = {"苹果": 10, "香蕉": 5, "橘子": 8}
print("stock =", stock)

n = stock.pop("香蕉")                    # 删除并拿到值
print("pop('香蕉') =", n, " 剩余：", stock)      # 5  剩余： {'苹果': 10, '橘子': 8}

# 带默认值：键不存在时不报错
n2 = stock.pop("西瓜", 0)
print("pop('西瓜', 0) =", n2)                    # 0

# 不带默认值、键又不存在时会报错：
# stock.pop("西瓜")            # KeyError: '西瓜'
print("不带默认值的 pop 删不存在的键会抛 KeyError: '西瓜'")

# C++ 对比：
#     auto it = m.find("香蕉");
#     if (it != m.end()) { int v = it->second; m.erase(it); }
#     // C++ 删除并取值要 find + erase 两步；
#     // Python 的 pop 一步到位，还能给默认值，减少一次判断。

print("=" * 72)
print("10.3.3 遍历字典的常见模式")
print("=" * 72)

# ------------------------------------------------------------------------------
# 【知识点 9】模式一：遍历键（三种等价写法）
# ------------------------------------------------------------------------------
menu = {"咖啡": 25, "奶茶": 18, "果汁": 15}
print("menu =", menu)

print("写法 A：for k in menu.keys()")
for k in menu.keys():
    print("  ", k, "价格：", menu[k])       # 咖啡 25 / 奶茶 18 / 果汁 15

print("写法 B：for k in menu（省略 keys，最常用）")
for k in menu:
    print("  ", k, "价格：", menu[k])

# 结论：只遍历键时，直接 for k in d 即可，不必写 .keys()。

# C++ 对比：
#     for (auto& kv : m) { std::cout << kv.first; }    // 无法「只遍历键」
#     // C++ 遍历 map 一定拿到 pair，需要哪个字段自己取；
#     // Python 的 for k in d 默认给键，写起来更短。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 10】模式二：遍历值
# ------------------------------------------------------------------------------
print("遍历所有价格：")
for price in menu.values():
    print("  ", price)                     # 25 / 18 / 15

# 例：把价格整体上调 2 元（注意：这里改的是「字典的值」）
print("涨价前：", menu)
for k in menu:
    menu[k] = menu[k] + 2                 # 遍历键，再按键改值（安全写法）
print("涨价后：", menu)                    # {'咖啡': 27, '奶茶': 20, '果汁': 17}

# 说明：上面遍历的是「键」，改的是「通过键索引到的值」，字典的大小没变，
#       所以完全安全（对比知识点 12 的坑）。

# C++ 对比：
#     for (auto& kv : m) kv.second += 2;        // 引用才能改到原值
#     // C++ 里如果写成 for (auto kv : m) 就是拷贝，改了不影响原 map，
#     // 这一点与 Python「字典存的是引用、直接改原对象」不同。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 11】模式三：遍历键值对（items + 解包，最常用的一种）
# ------------------------------------------------------------------------------
print("格式化输出菜单：")
for name, price in menu.items():
    print("  " + name + "：" + str(price) + " 元")     # str 转换第 5 章讲过

# 建议：能用 for k, v in d.items() 就用它，可读性最好。

# C++ 对比：
#     for (const auto& [name, price] : m) { ... }       // C++17 结构化绑定
#     // 两者的语义一一对应，是最值得记住的「翻译对照」。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 12】遍历顺序 = 插入顺序，而不是「排序后的顺序」
# ------------------------------------------------------------------------------
unsorted = {"banana": 2, "apple": 1, "cherry": 3}
for k in unsorted:
    print("  ", k)          # banana / apple / cherry  就是插入顺序
print("不是按字母排序：如果是排序结果，apple 应该排第一")
# 想做有序输出，需要第 11 章的 sorted()，本节不演示。

# C++ 对比：
#     std::map<std::string,int> m = {{"banana",2},{"apple",1},{"cherry",3}};
#     // 遍历结果：apple / banana / cherry —— 按 key 升序（红黑树特性）
#     std::unordered_map<std::string,int> um = {...};
#     // 遍历结果：无法预测
#     // Python 的 dict 是第三种：稳定但「按插入顺序」，与 std::map 的「按 key 排序」不同。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 13】坑：边遍历边增删键 —— RuntimeError
# ------------------------------------------------------------------------------
warehouse = {"a": 1, "b": 2, "c": 3}
print("warehouse =", warehouse)

# 错误示范（一定报错，所以注释掉）：
# for k in warehouse:
#     if warehouse[k] < 2:
#         del warehouse[k]        # RuntimeError: dictionary changed size during iteration
print("边遍历边删除会抛 RuntimeError: dictionary changed size during iteration")
print("原因：遍历器靠「内部版本号」保证一致，字典大小一变它立刻报错")

# 错误示范 2：边遍历边新增，同样报错
# for k in warehouse:
#     warehouse["new_" + k] = 0     # RuntimeError: dictionary changed size during iteration
print("边遍历边新增也会抛同样的 RuntimeError")

# 但「只改值、不改大小」是安全的（知识点 10 已经演示过）：
for k in warehouse:
    warehouse[k] = warehouse[k] * 10
print("只改值不改大小，安全：", warehouse)      # {'a': 10, 'b': 20, 'c': 30}

# C++ 对比：
#     for (auto it = m.begin(); it != m.end(); ) {
#         if (it->second < 2) it = m.erase(it);      // C++ 里合法，但 erase 后必须用返回值
#         else ++it;
#     }
#     // C++ 允许「边遍历边删」，只是有迭代器失效的坑（代码写错就未定义行为）；
#     // Python 直接禁止，报错比崩溃好排查，但要换写法（见下一个知识点）。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 14】正确做法：先收集要删的键，遍历结束后再删
# ------------------------------------------------------------------------------
data = {"a": 1, "b": 2, "c": 3, "d": 4}
print("初始：", data)                    # {'a': 1, 'b': 2, 'c': 3, 'd': 4}

# 做法 1：先收集到「列表」，再遍历列表删字典
to_remove = []
for k in data:
    if data[k] < 3:
        to_remove.append(k)
print("待删除的键：", to_remove)          # ['a', 'b']  列表，可以放心遍历

for k in to_remove:
    del data[k]                          # 此时遍历的是列表，不是字典
print("做法 1 结果：", data)              # {'c': 3, 'd': 4}

# 做法 2：用 list(d) 先复制一份键（等价，更短）
data2 = {"a": 1, "b": 2, "c": 3, "d": 4}
for k in list(data2):                    # list(d) 得到键的列表快照
    if data2[k] < 3:
        del data2[k]
print("做法 2 结果（用 list 更短）：", data2)     # {'c': 3, 'd': 4}

# 做法 3：重建一个新字典（推导式，第 8 章）
data3 = {"a": 1, "b": 2, "c": 3, "d": 4}
kept = {k: v for k, v in data3.items() if v >= 3}
print("做法 3 结果（重建更清晰）：", kept)        # {'c': 3, 'd': 4}

# 推荐顺序：做法 3 > 做法 2 > 做法 1。
#     做法 3 不改原字典、逻辑集中，最不容易出错；
#     做法 2 需要在原地修改时最常用；做法 1 最啰嗦。

# C++ 对比：
#     // C++ 的等价写法是在 erase 时用返回值续接迭代器（见上一个知识点），
#     // 或者用 std::erase_if(m, 谓词)（C++20），一行搞定。
#     // Python 没有 erase_if，所以「收集 -> 删」或「推导式重建」是标准套路。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 15】实战：词频统计（get + 遍历的最典型组合）
# ------------------------------------------------------------------------------
text = "the cat and the dog and the bird"
words = text.split()                 # split() 返回列表（第 5.3 节）
print("原始句子：", text)
print("切分结果：", words)

freq = {}
for w in words:
    freq[w] = freq.get(w, 0) + 1     # 不存在当 0，存在就 +1
print("词频统计：", freq)             # {'the': 3, 'cat': 1, 'and': 2, 'dog': 1, 'bird': 1}

# 按词频从高到低排序需要 sorted()（第 11 章），这里只做「遍历 + 筛选」：
print("出现 2 次以上的词：")
for w, c in freq.items():
    if c >= 2:
        print("  ", w, "出现", c, "次")     # the 出现 3 次 / and 出现 2 次

# 统计「一共有多少个不同的词」
print("不同词的数量：", len(freq))       # 5

# C++ 对比：
#     std::map<std::string,int> freq;
#     for (auto& w : words) ++freq[w];        // 利用 operator[] 默认插入 0
#     // C++ 这一行很简洁，但「读时插入」的副作用在别的场景会变成 bug；
#     // Python 的 freq.get(w, 0) + 1 语义更明确：先安全取值，再写回。

print("=" * 72)
print("本节小结")
print("=" * 72)
print("1. keys()/values()/items() 返回的是「视图对象」：省内存、跟随字典变化、不能下标访问；")
print("2. 只遍历键直接 for k in d；要键值对用 for k, v in d.items()（对应 C++17 结构化绑定）；")
print("3. 视图不能下标，需要下标就先 list(d.keys()) 转成列表；")
print("4. get(键, 默认值) 是「安全取值」的标准做法：不抛 KeyError，可给兜底值；")
print("5. get 的三大用途：计数 get(k,0)+1、读配置给默认值、判断键是否存在（返回 None）；")
print("6. update() 批量「覆盖 + 新增」，是浅合并：同名键整体覆盖，不做深层合并；")
print("7. 边遍历边增删键会抛 RuntimeError：dictionary changed size during iteration；")
print("8. 正确写法：先收集待删键再删（list(d)），或用字典推导式重建一个新字典。")
