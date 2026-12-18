# -*- coding: utf-8 -*-
"""
================================================================================
第 10 章 集合与字典
10.4 嵌套数据结构
================================================================================
本节包含：
    10.4.1 列表中嵌套字典
    10.4.2 字典中嵌套列表
    10.4.3 多层数据访问基础

语法边界说明：
    只使用第 3~9 章已讲语法（变量、运算符、字符串、分支、循环、列表、元组、
    推导式）。本节不使用 enumerate()、zip()、sorted()、sum() 等第 11 章内置
    函数，也不使用 def / class / import / try。因此「下标越界」「键不存在」
    只能在注释里演示，运行代码一律用 if / len / get 做前置判断。
    字典按插入顺序输出、列表按下标顺序输出，所以本节注释的输出都是确定的。
================================================================================
"""

print("=" * 72)
print("10.4.1 列表中嵌套字典")
print("=" * 72)

# ------------------------------------------------------------------------------
# 【知识点 1】结构长什么样：一个列表装多个「同样字段」的字典
# ------------------------------------------------------------------------------
# 现实中的数据几乎都是「表格」：每一行是一个对象（字典），多行组成列表。
#     [
#         {"name": "张三", "age": 20, "score": 88},
#         {"name": "李四", "age": 21, "score": 92},
#     ]
# 读法：外层是 []，说明「有很多个」；内层是 {}，说明「每个有很多属性」。
students = [
    {"name": "张三", "age": 20, "score": 88},
    {"name": "李四", "age": 21, "score": 92},
    {"name": "王五", "age": 19, "score": 75},
]
print("学生总数：", len(students))          # 3
print("第一个学生：", students[0])          # {'name': '张三', 'age': 20, 'score': 88}

# C++ 对比：
#     struct Student { std::string name; int age; double score; };
#     std::vector<Student> students = {{"张三", 20, 88}, {"李四", 21, 92}};
#     // C++ 用 struct 定义「字段固定的记录」，字段名与类型在编译期确定；
#     // Python 用 dict 表达同一条记录：字段名是字符串（运行时才知道），
#     // 所以两条记录的字段可以不一样（灵活，但也更容易写错字段名）。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 2】逐层取值：先按位置取字典，再按键取值
# ------------------------------------------------------------------------------
# 两个方括号，从左往右读：
#     students[0]        -> 取出第 0 个字典
#     students[0]["name"] -> 再从这个字典里取 name
print("第一个学生的姓名：", students[0]["name"])      # 张三
print("第一个学生的年龄：", students[0]["age"])       # 20
print("第二个学生的分数：", students[1]["score"])     # 92

# C++ 对比：
#     students[0].name;          // 用「点」访问编译期确定的字段
#     students[0]["name"];       // C++ 做不到：结构体不支持字符串下标
#     std::map<std::string, ...> 才行，但那又丢了类型安全。
#     Python 统一用 [] 访问，代价是字段名写错要到运行时才发现（KeyError）。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 3】遍历取值：最常见的报表输出
# ------------------------------------------------------------------------------
print("学生名单：")
for s in students:
    print("  姓名：" + s["name"] + "  年龄：" + str(s["age"]) + "  分数：" + str(s["score"]))

# 说明：str() 是为了把数字拼进字符串（第 5 章讲过 + 只能拼 str）。

# 累加统计：不用 sum()（第 11 章），用循环自己加
total = 0
for s in students:
    total = total + s["score"]
print("总分：", total)                        # 255
print("平均分：", total / len(students))      # 85.0

# C++ 对比：
#     int total = 0;
#     for (const auto& s : students) total += s.score;
#     // 累加这件事 C++ 与 Python 都是手写循环；
#     // Python 有 sum(生成器) 的一行写法，但属于第 11 章的内置函数，本节不用。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 4】按字段筛选：推导式 + 字典取值
# ------------------------------------------------------------------------------
# 需求：找出分数 >= 85 的学生姓名。
passed = [s["name"] for s in students if s["score"] >= 85]
print("85 分以上：", passed)                  # ['张三', '李四']

# 需求：找出年龄小于 20 的学生
young = [s["name"] for s in students if s["age"] < 20]
print("20 岁以下：", young)                   # ['王五']

# 需求：把「姓名 + 分数」拼成一个新列表
report = [s["name"] + ":" + str(s["score"]) for s in students]
print("成绩单：", report)                     # ['张三:88', '李四:92', '王五:75']

# 也可以用普通循环 + if + append（更啰嗦但更好调试）
passed_2 = []
for s in students:
    if s["score"] >= 85:
        passed_2.append(s["name"])
print("循环版结果相同：", passed == passed_2)  # True

# C++ 对比：
#     std::vector<std::string> passed;
#     for (const auto& s : students)
#         if (s.score >= 85) passed.push_back(s.name);
#     // C++20 可以写 views::filter + views::transform 的链式视图，
#     // 但多数人还是写显式循环；Python 的推导式更短，尤其在这种「筛选+投影」场景。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 5】修改嵌套结构：改字段、加字段、加整条记录
# ------------------------------------------------------------------------------
print("修改前：", students[0])               # {'name': '张三', 'age': 20, 'score': 88}

students[0]["score"] = 90                    # 改字段（第 10.2 节的知识）
print("改分数后：", students[0])             # {'name': '张三', 'age': 20, 'score': 90}

students[0]["city"] = "北京"                 # 给某个字典加一个新字段
print("加字段后：", students[0])
# {'name': '张三', 'age': 20, 'score': 90, 'city': '北京'}

students.append({"name": "赵六", "age": 22, "score": 79})    # 列表追加整条记录
print("加了一个学生，总数：", len(students))   # 4
print("最后一个：", students[3])              # {'name': '赵六', 'age': 22, 'score': 79}

# 注意：新加的记录只有 3 个字段，与第一条的 4 个字段不一致。
# 这正是 Python 的「灵活」：没有 struct 约束字段；
# 代价是后续遍历取值时，缺失的字段会 KeyError（见 10.4.3）。

# C++ 对比：
#     students[0].score = 90;                       // 改字段
#     students[0].city = "北京";                    // 编译报错：struct 没有 city
#     students.push_back({"赵六", 22, 79});         // 追加记录
#     // C++ 的字段集合固定，想加字段必须改 struct 定义；
#     // Python 的 dict 可以随时加键，适合「字段不统一」的脏数据。

print("=" * 72)
print("10.4.2 字典中嵌套列表")
print("=" * 72)

# ------------------------------------------------------------------------------
# 【知识点 6】结构长什么样：键 -> 一组值（多值映射）
# ------------------------------------------------------------------------------
# 字典本身是「一个键对一个值」，把值换成列表，就变成「一个键对多个值」。
courses = {
    "张三": ["语文", "数学"],
    "李四": ["数学", "英语", "物理"],
    "王五": ["语文"],
}
print("课程表：", courses)
print("有多少人：", len(courses))              # 3
print("张三的课：", courses["张三"])           # ['语文', '数学']
print("张三有几门：", len(courses["张三"]))    # 2
print("张三第一门：", courses["张三"][0])      # 语文

# 对比：这就是「一对多」的标准建模方式。
#     一个键 -> 一个值：{"数学": 95}          （单值）
#     一个键 -> 多个值：{"张三": [.., ..]}    （多值，靠嵌套列表）

# C++ 对比：
#     std::map<std::string, std::vector<std::string>> courses = {
#         {"张三", {"语文", "数学"}},
#         {"李四", {"数学", "英语", "物理"}},
#     };
#     courses["张三"][0];        // "语文"，两个下标
#     // 结构完全对应：map 的 value 是 vector。
#     // 但 C++ 的 courses["新人"] 会「插入空 vector」，Python 会抛 KeyError。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 7】遍历「字典 + 列表」两层
# ------------------------------------------------------------------------------
print("每个人选了几门课：")
for name in courses:
    print("  " + name + "：" + str(len(courses[name])) + " 门")

print("详细课程：")
for name, course_list in courses.items():          # 第一层：字典
    print("  " + name)
    for c in course_list:                          # 第二层：列表
        print("     - " + c)

# 输出顺序：先按字典的插入顺序（张三/李四/王五），
#           每个人内部再按列表顺序，两层都是确定的。

# C++ 对比：
#     for (const auto& [name, list] : courses) {
#         std::cout << name << "\n";
#         for (const auto& c : list) std::cout << "  - " << c << "\n";
#     }
#     // 双层 range-based for 的写法与 Python 一模一样；
#     // 差别只是 C++ 的 map 按 key 排序，Python 按插入顺序。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 8】多值映射：往嵌套列表里追加
# ------------------------------------------------------------------------------
# 场景：新来了一个学生，要给他登记课程。
courses["赵六"] = []                            # 先建一个空列表
print("新增赵六：", courses["赵六"])             # []

courses["赵六"].append("英语")                   # 往里追加
courses["赵六"].append("化学")
print("赵六的课：", courses["赵六"])             # ['英语', '化学']
print("总人数：", len(courses))                  # 4

# 坑：直接 append 到「还不存在的键」上会报错
# courses["钱七"].append("数学")       # KeyError: '钱七'（连列表都还没有）
print("对不存在的键直接 append 会抛 KeyError: '钱七'，必须先建空列表")

# C++ 对比：
#     courses["赵六"] = {};              // 建空 vector
#     courses["赵六"].push_back("英语");
#     // 更 C++ 的写法是 courses["赵六"].push_back(...) 直接一步搞定，
#     // 因为 operator[] 会自动插入一个空 vector —— 这个「自动插入」
#     // 在 Python 里不存在，所以 Python 必须显式赋一个 []。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 9】实战：按字段把列表「分组」成字典 + 列表
# ------------------------------------------------------------------------------
# 需求：把学生按班级分组，得到 {"一班": [张三, 李四], "二班": [王五]}
# 这是「列表套字典」转「字典套列表」的经典转换。
roster = [
    {"name": "张三", "cls": "一班"},
    {"name": "李四", "cls": "一班"},
    {"name": "王五", "cls": "二班"},
    {"name": "赵六", "cls": "二班"},
    {"name": "钱七", "cls": "一班"},
]

groups = {}
for s in roster:
    key = s["cls"]
    if key not in groups:            # 第一次遇到这个班，先建空列表
        groups[key] = []
    groups[key].append(s["name"])    # 追加人名
print("分组结果：", groups)
# {'一班': ['张三', '李四', '钱七'], '二班': ['王五', '赵六']}

print("每个班的人数：")
for cls in groups:
    print("  " + cls + "：" + str(len(groups[cls])) + " 人")     # 一班 3 人 / 二班 2 人

# 三行模板（背下来）：
#     if key not in d: d[key] = []
#     d[key].append(值)

# C++ 对比：
#     std::map<std::string, std::vector<std::string>> groups;
#     for (const auto& s : roster) groups[s.cls].push_back(s.name);
#     // C++ 只要一行，因为 operator[] 会自动插入空 vector；
#     // Python 必须写 if 判断（或者用第 13 章学的 setdefault / defaultdict）。

print("=" * 72)
print("10.4.3 多层数据访问基础")
print("=" * 72)

# ------------------------------------------------------------------------------
# 【知识点 10】三层结构：列表 -> 字典 -> 列表
# ------------------------------------------------------------------------------
# 真实数据的常见形状：学校里有班级，班级里有学生，学生有多门成绩。
school = {
    "name": "阳光中学",
    "classes": [
        {
            "name": "一班",
            "students": [
                {"name": "张三", "scores": [88, 92, 79]},
                {"name": "李四", "scores": [75, 81, 90]},
            ],
        },
        {
            "name": "二班",
            "students": [
                {"name": "王五", "scores": [95, 88, 91]},
            ],
        },
    ],
}
print("学校：", school["name"])                       # 阳光中学
print("班级数：", len(school["classes"]))             # 2
print("第一个班：", school["classes"][0]["name"])     # 一班
print("第一个班的人数：", len(school["classes"][0]["students"]))     # 2
print("第一个班第一个学生：", school["classes"][0]["students"][0]["name"])   # 张三
print("他的第一门成绩：", school["classes"][0]["students"][0]["scores"][0])  # 88

# 读法：一个方括号剥一层，从左往右依次剥：
#     school["classes"] -> 列表；[0] -> 字典（一班）；["students"] -> 列表；
#     [0] -> 字典（张三）；["scores"] -> 列表；[0] -> 数字 88。

# C++ 对比：
#     school["classes"][0]["students"][0]["scores"][0];
#     // C++ 里这种多层结构要写成
#     //   std::map<std::string, std::vector<Class>> school;
#     // 并且访问用 . 与 [] 混用：school["classes"][0].students[0].scores[0]
#     // Python 全程用 [] + 字符串键，写法统一但少了编译期检查。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 11】为什么「一层层剥」很危险：IndexError 与 KeyError
# ------------------------------------------------------------------------------
# 风险 1：下标越界
# print(school["classes"][5])          # IndexError: list index out of range
print("school['classes'][5] 会抛 IndexError: list index out of range")

# 风险 2：键不存在
# print(school["teacher"])             # KeyError: 'teacher'
print("school['teacher'] 会抛 KeyError: 'teacher'")

# 风险 3：字段不统一（10.4.1 知识点 5 里赵六就没有 city 字段）
mixed = [{"name": "张三", "city": "北京"}, {"name": "李四"}]
# print(mixed[1]["city"])              # KeyError: 'city'
print("第二条记录没有 city 字段，直接取会抛 KeyError: 'city'")

# 风险 4：类型搞错 —— 对数字做下标
# print(school["classes"][0]["students"][0]["scores"][0][0])   # TypeError: 'int' is not subscriptable
print("对 int 再做下标会抛 TypeError: 'int' object is not subscriptable")

# C++ 对比：
#     v[5]                    // 越界是「未定义行为」，可能读到垃圾数据、可能崩溃
#     m.at("teacher")         // 抛 std::out_of_range
#     m["teacher"]            // 悄悄插入一个默认值（最坑）
#     // Python 的 IndexError / KeyError 虽然也是异常，但「一定报错」比
#     // C++ 的「未定义行为」安全得多；只是多层访问时一行里可能同时踩多个坑。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 12】防护写法一：访问前先用 len / in 判断
# ------------------------------------------------------------------------------
idx = 5
if idx < len(school["classes"]):
    print("第 5 个班：", school["classes"][idx]["name"])
else:
    print("没有第 5 个班（共", len(school["classes"]), "个）")

for s in mixed:
    if "city" in s:                          # 先判断键在不在
        print(s["name"] + " 来自 " + s["city"])     # 张三 来自 北京
    else:
        print(s["name"] + " 的城市未知")             # 李四 的城市未知

# C++ 对比：
#     if (idx < v.size()) { ... }              // 同样要自己判断
#     if (m.count("city")) { ... }             // C++ 的 count 判断
#     // 两边都需要显式判断，Python 只是把 count 写成了 in，更短。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 13】防护写法二：get() 给默认值，实现「安全的一层剥」
# ------------------------------------------------------------------------------
# get(键, 默认值)：键不存在就返回默认值，不会抛 KeyError。
print("get('teacher', '未填写') =", school.get("teacher", "未填写"))   # 未填写
print("get('name', '未填写')    =", school.get("name", "未填写"))      # 阳光中学

# 对省略了 city 的记录：
for s in mixed:
    city = s.get("city", "未知")              # 缺失就用「未知」顶上
    print(s["name"] + " -> " + city)          # 张三 -> 北京 / 李四 -> 未知

# 嵌套取值时，可以把 get 一层层串起来：
#     先取 classes（默认空列表），再判断长度，最后才剥到学生
classes = school.get("classes", [])
if len(classes) > 0:
    first_cls = classes[0]
    students_of_first = first_cls.get("students", [])
    if len(students_of_first) > 0:
        print("安全取到的第一个学生：", students_of_first[0].get("name", "无名"))
        # 安全取到的第一个学生： 张三
    else:
        print("这个班没有学生")
else:
    print("这所学校没有班级信息")

# 要点：get 只能保护「字典这一层」，列表那一层（下标）还得靠 len 判断。
#       所以多层访问的安全写法 = get（剥字典层）+ if len（剥列表层）。

# C++ 对比：
#     // C++ 没有 get(键, 默认值)，只能先 count/find 判断再取；
#     // 多层嵌套时要么层层 if，要么用 std::optional（C++17）表达「可能没有」。
#     // Python 的 get 是「带默认值的取值」，写起来轻得多。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 14】遍历多层并安全取值：完整的报表场景
# ------------------------------------------------------------------------------
# 需求：打印每个班每个学生的总分；缺字段时给出提示而不是崩溃。
print("全校成绩报表：")
for cls in school.get("classes", []):
    cls_name = cls.get("name", "未知班级")
    print("【" + cls_name + "】")

    student_list = cls.get("students", [])
    if len(student_list) == 0:
        print("    （没有学生）")

    for stu in student_list:
        stu_name = stu.get("name", "无名")
        scores = stu.get("scores", [])
        if len(scores) == 0:
            print("    " + stu_name + "：暂无成绩")
            continue                            # 跳过本次循环（第 7.4 节）
        total = 0
        for sc in scores:
            total = total + sc
        print("    " + stu_name + "：总分 " + str(total)
              + "，平均 " + str(round(total / len(scores), 2)))

# 输出：【一班】张三 259 / 86.33、李四 246 / 82.0；【二班】王五 274 / 91.33

# C++ 对比：
#     // C++ 里同样要层层判空/判存在，但可以用 const auto& 避免拷贝；
#     // Python 的 for stu in cls.get("students", []) 直接在遍历处兜底，
#     // 少写一层 if，这是 get 最实用的地方。

print("=" * 72)
print("本节小结")
print("=" * 72)
print("1. 「列表套字典」= 表格：外层 [] 表示多行，内层 {} 表示每行的字段；")
print("2. 逐层取值就是「一个方括号剥一层」：students[0]['name']、school['classes'][0]['students'][0]；")
print("3. 列表中每个字典的字段可以不一样，灵活但容易 KeyError，取值前要判断；")
print("4. 「字典套列表」= 一对多：一个键对应一组值，用 append 往里加；")
print("5. 分组的三行模板：判 key 不在就 d[key]=[]，然后 d[key].append(值)；")
print("6. 多层访问的四大风险：IndexError（越界）、KeyError（缺键）、TypeError（类型不对）；")
print("7. 防护公式：剥字典层用 get(键, 默认值)，剥列表层用 if idx < len(list)；")
print("8. 遍历嵌套结构时，在遍历处直接兜底（cls.get('students', [])），代码最干净。")
