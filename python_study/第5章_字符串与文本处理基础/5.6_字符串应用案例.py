# -*- coding: utf-8 -*-
"""
================================================================================
第 5 章 字符串与文本处理基础
5.6 字符串应用案例
================================================================================
本节包含：
    5.6.1 用户信息格式化输出
    5.6.2 简单文本清洗
    5.6.3 口令规则校验基础

语法边界说明：
    只使用第 3、4、5 章已讲语法，不出现分支、循环、函数、列表操作等后续内容。
    因此「逐字符检查」这类需求无法完整实现，会在注释里说明正确做法所在的章节。
    5.6.3 会用到 input()，运行时会等待键盘输入。
================================================================================
"""

print("=" * 72)
print("5.6.1 用户信息格式化输出")
print("=" * 72)

# ------------------------------------------------------------------------------
# 【案例 1】个人名片：固定宽度对齐
# ------------------------------------------------------------------------------
name = "张小明"
job = "Python 开发"
city = "杭州"
email = "zhangxiaoming@example.com"
years = 2

# 名片宽度设为 40，标题居中，字段左对齐
card_width = 40
print("=" * card_width)
print(f"{'个 人 名 片':^{card_width}}")          # {内容:^40} 居中
print("-" * card_width)
print(f"{'姓名':<6}{name}")
print(f"{'职位':<6}{job}")
print(f"{'城市':<6}{city}")
print(f"{'邮箱':<6}{email}")
print(f"{'工龄':<6}{years} 年")
print("=" * card_width)

# 注意：中文占 2 个显示列，这里的 6 列其实只够「姓名」两个字 + 冒号的效果，
#      看起来可能略歪，属于 5.4 节讲过的「中文宽度」问题，不是排版出错。

# C++ 对比：
#     std::cout << std::setw(40) << std::setfill('=') << "=" << "\n";
#     // C++ 里做同样的名片要反复 setw/setfill，而且中文字符宽度问题一模一样。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【案例 2】邮件签名：多行文本 + 模板拼接
# ------------------------------------------------------------------------------
signature_template = """--
{name} | {job}
{company} · {city}
邮箱：{email}
"""

signature = signature_template.format(
    name=name,
    job=job,
    company="未来科技有限公司",
    city=city,
    email=email,
)
print(signature)

# 用 count 统计签名行数（\\n 的个数 + 1 就是行数）
print("签名行数：", signature.count("\n"))
print("签名字符数：", len(signature))

# C++ 对比：
#     std::string tpl = "--\n{} | {}\n...";
#     // C++20 用 std::format(tpl, ...)，C++20 之前只能用 replace 手工替换占位符。
#     // Python 的 format + 具名占位符让模板与数据分离，后期改文案不用碰代码。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【案例 3】生成一条规范日志
# ------------------------------------------------------------------------------
# 日志通常要求：固定格式、字段对齐、时间在前、级别居中。
log_time = "2026-12-16 09:30:15"
log_level = "INFO"
log_user = "zhangxiaoming"
log_action = "login"
log_ip = "192.168.1.24"

log_line = f"[{log_time}] {log_level:^6} user={log_user:<15} action={log_action:<8} ip={log_ip}"
print(log_line)
print("日志长度：", len(log_line))

# 同一条日志换成 WARNING 级别（只改一个变量）
log_level = "WARN"
print(f"[{log_time}] {log_level:^6} user={log_user:<15} action={log_action:<8} ip={log_ip}")

# C++ 对比：
#     // C++ 的日志库（如 spdlog）用 fmt 风格：
#     logger->info("[{}] {:^6} user={:<15} action={:<8} ip={}", ...);
#     // 格式串语法与 Python 几乎一致，因为 fmt 库就是照着 Python 的 format 设计的。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【案例 4】隐藏敏感信息（脱敏）
# ------------------------------------------------------------------------------
phone = "13812345678"
id_card = "330102199001011234"

# 手机号：保留前 3 位和后 4 位，中间用 * 代替（切片 5.2 节、重复 5.3 节）
phone_masked = phone[:3] + "*" * 4 + phone[-4:]
print("手机号：", phone, "->", phone_masked)

# 身份证：只保留前 6 位与后 4 位
id_masked = id_card[:6] + "*" * (len(id_card) - 10) + id_card[-4:]
print("身份证：", id_card, "->", id_masked)

# 邮箱：保留首字母与 @ 之后的部分
at_pos = email.find("@")                 # 5.3.1 节的 find
email_masked = email[0] + "***" + email[at_pos:]
print("邮箱：", email, "->", email_masked)

# C++ 对比：
#     std::string masked = phone.substr(0, 3) + std::string(4, '*') + phone.substr(7);
#     // 等价，但 C++ 的 std::string(n, '*') 与 Python 的 '*' * n 语义一致，
#     // 只是参数顺序反过来（个数在前、字符在后）。

print("=" * 72)
print("5.6.2 简单文本清洗")
print("=" * 72)

# ------------------------------------------------------------------------------
# 【案例 5】压缩多余空格
# ------------------------------------------------------------------------------
# 思路：split() 会按「任意空白」切分并自动丢掉空段，再用单个空格 join 回来。
dirty_text = "  Python    is    easy   to   learn  "
print("清洗前：", repr(dirty_text))
print("清洗后：", repr(" ".join(dirty_text.split())))
print("清洗前的长度：", len(dirty_text), " 清洗后的长度：", len(" ".join(dirty_text.split())))

# 这一行代码其实做了三件事：
#     dirty_text.split()        -> ['Python', 'is', 'easy', 'to', 'learn']
#     " ".join(...)             -> 用单个空格重新拼接
#     赋值给变量                -> 得到规范化文本
normalized = " ".join(dirty_text.split())
print("规范化结果：", normalized)

# C++ 对比：
#     // C++ 需要 stringstream + >> 逐个读词（>> 会自动跳过空白）：
#     std::istringstream iss(dirty_text);
#     std::string word, out;
#     while (iss >> word) { if (!out.empty()) out += " "; out += word; }
#     // Python 一行就完成，这也是文本处理场景 Python 更顺手的原因。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【案例 6】统一全角空格与换行符
# ------------------------------------------------------------------------------
# 全角空格（U+3000）看起来像空格，但不是普通空格，split() 会把它当空白切掉，
# 而 replace(" ", "") 却处理不了它。
full_width_text = "Python\u3000很\u3000好用"      # \u3000 是全角空格
print("原文本：", repr(full_width_text))
print("普通 replace 去不掉：", repr(full_width_text.replace(" ", "")))
print("显式替换全角空格：", repr(full_width_text.replace("\u3000", "")))
print("用 split + join 统一处理：", repr(" ".join(full_width_text.split())))

# 换行符统一：Windows 的 \r\n 与 Linux 的 \n 混在一起很常见
mixed_lines = "第一行\r\n第二行\n第三行"
print("原文本：", repr(mixed_lines))
print("统一为 \\n：", repr(mixed_lines.replace("\r\n", "\n")))

# C++ 对比：
#     // C++ 里全角空格是 3 个字节（UTF-8），并不等于 " "，
#     // 所以 replace(全角, "") 同样处理不了，必须按 UTF-8 字节序列替换。
#     // 这类「看不见的字符」问题在两个语言里一样常见，repr() 是最好的排查工具。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【案例 7】清理标点与统一大小写
# ------------------------------------------------------------------------------
# 注意：要「去掉所有标点」必须逐字符判断或使用正则（第 16 章），
#       这里只演示「已知要清理哪些字符」的定点清理。
raw_title = "【Python】 入门教程 —— 第 5 章 ！！！"
print("原文：", raw_title)

step_a = raw_title.replace("【", "").replace("】", "")
print("去中文方括号：", step_a)

step_b = step_a.replace("——", "-").replace("！", "")
print("替换破折号、去感叹号：", step_b)

step_c = " ".join(step_b.split())
print("压缩空格：", step_c)

step_d = step_c.lower()
print("统一小写：", step_d)

# 链式写法（结果相同，可读性见仁见智）
chained = " ".join(raw_title.replace("【", "").replace("】", "")
                   .replace("——", "-").replace("！", "").split()).lower()
print("链式结果：", chained)

# C++ 对比：
#     // C++ 没有链式的字符串方法（replace 返回的是引用且需传下标），
#     // 只能一行行写，或者封装成 trim/replace_all 这类工具函数（第 12 章）。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【案例 8】解析一行「键=值」配置
# ------------------------------------------------------------------------------
# 因为还不能用循环和列表遍历，这里只解析「一项」；
# 真实配置文件有多行多项，需要第 7 章的循环 + 第 9 章的列表配合。
config_line = "  host = 192.168.1.10  "
print("原始配置行：", repr(config_line))

clean_line = config_line.strip()                 # 去两端空白 -> 'host = 192.168.1.10'
print("去空白：", repr(clean_line))

pair_note = clean_line.partition("=")            # 按第一个 = 一分为三，返回元组
print("partition 结果的形态：", pair_note)

# 元组的下标访问属于第 9 章，这里改用「查位置 + 切片」的纯第 5 章写法：
eq_pos = clean_line.find("=")
print("等号位置：", eq_pos)

key = clean_line[:eq_pos].strip()                # 等号左边，再去空白
value = clean_line[eq_pos + 1:].strip()          # 等号右边，再去空白
print("解析出键：", repr(key))
print("解析出值：", repr(value))

# 为什么不用 split("=")：
#     如果值里本身含有 "="（如 base64），split 会把值切断。
#     partition 只按第一个 "=" 切，天然更安全（第 9 章学会元组后可直接用）。
print("值里含等号时 partition 更安全：", "key=a=b".partition("="))

# C++ 对比：
#     // C++ 用 find('=') + substr 两段：
#     auto pos = line.find('=');
#     std::string key = line.substr(0, pos);
#     std::string value = line.substr(pos + 1);
#     // 还要自己判断 pos != npos，否则 substr(0, npos) 虽然合法但语义混乱。

print("=" * 72)
print("5.6.3 口令规则校验基础")
print("=" * 72)

# ------------------------------------------------------------------------------
# 【案例 9】用「整串方法」做基础规则校验
# ------------------------------------------------------------------------------
# 假设校验规则只有 4 条（都能用第 5 章的整串方法判断）：
#     1) 长度不少于 8
#     2) 不能全是数字
#     3) 不能包含空格
#     4) 只能由字母和数字组成
password = input("请设置口令：")
print("你输入的口令：", password)

rule_1 = len(password) >= 8
rule_2 = not password.isdigit()
rule_3 = " " not in password
rule_4 = password.isalnum()

print("规则 1 长度 >= 8      ：", rule_1)
print("规则 2 不全是数字     ：", rule_2)
print("规则 3 不含空格       ：", rule_3)
print("规则 4 只含字母和数字 ：", rule_4)

# 四条规则都满足才算通过（and 是第 4 章的短路逻辑）
passed = rule_1 and rule_2 and rule_3 and rule_4
print("是否通过：", passed)

# 说明局限：真正的「必须包含数字」「必须包含大写字母」需要逐字符检查，
#           那要用第 7 章的循环或第 11 章的 any()，本节先不展开。
#           可以用近似判断：
print("近似判断「含数字」（只含字母时 isalpha 为真）：", not password.isalpha())
print("是否含大写字母（islower 为假且不是纯数字）：", (not password.islower()) and not password.isdigit())

# C++ 对比：
#     // C++ 要逐字符遍历，配合 isdigit / isupper：
#     bool has_digit = false, has_upper = false;
#     for (char c : password) {
#         if (std::isdigit(c)) has_digit = true;
#         if (std::isupper(c)) has_upper = true;
#     }
#     // Python 想写得同样严谨，也要用循环或 any(c.isdigit() for c in password)，
#     // 后者是生成器表达式（第 8 章）。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【案例 10】口令相关的文本处理
# ------------------------------------------------------------------------------
# 说明：把 True/False 变成「强/中/弱」「√/×」需要条件表达式（6.1 节）
#       或 if 语句（6.2 节），本节还没有这两样工具，所以先直接输出布尔值，
#       第 6 章学完后可以把这里改写成带提示语的版本。
print("各条规则的结果（第 6 章会把它变成提示语）：")
print("  长度达标   ：", rule_1)
print("  非纯数字   ：", rule_2)
print("  不含空格   ：", rule_3)
print("  仅字母数字 ：", rule_4)
print("  总体通过   ：", passed)

# 口令长度统计与大小写转换
print("口令长度：", len(password), " 个字符")
print("全部转大写后：", password.upper())
print("全部转小写后：", password.lower())
print("首字母大写后：", password.capitalize())

# C++ 对比：
#     // C++ 的三目运算符可以一行写完分支：
#     std::string mark = rule ? "√" : "×";
#     // 但它属于「控制流程」，而本节严格限制在第 5 章范围内，所以不在这里使用。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【案例 11】本节常见错误与坑
# ------------------------------------------------------------------------------
# 坑 1：input() 拿到的永远是字符串，不能直接做数值比较
age_text = input("请输入年龄：")
# print(age_text >= 18)          # TypeError: '>=' not supported between 'str' and 'int'
print("坑 1：age_text 的类型是", type(age_text), "，要比较必须先 int()")

# 坑 2：忘记 strip()，用户多打一个空格就校验失败
print("坑 2：用 strip 前后对比：", repr(age_text), "->", repr(age_text.strip()))

# 坑 3：以为 isdigit() 对 " 123" 也返回 True
print("坑 3：' 123'.isdigit() =", " 123".isdigit(), " 而 '123'.isdigit() =", "123".isdigit())

# C++ 对比：
#     坑 1 在 C++ 里不会出现（cin >> int 直接得到整数），但 C++ 的 getline
#     同样会保留 '\r'（Windows 换行），也需要手动清理尾部字符。

print("=" * 72)
print("本节小结")
print("=" * 72)
print("1. 格式化输出：表头/字段用固定宽度 + 对齐符，是名片、日志、报表的通用套路；")
print("2. 脱敏：切片保留首尾 + 字符重复补 * 号，几行代码就能实现；")
print("3. 清洗空格：' '.join(s.split()) 是最常用的「压缩空白」一行式；")
print("4. 清洗特殊字符：全角空格、\\r\\n、中文标点都要显式处理，repr() 帮你看见它们；")
print("5. 解析键值对：strip 去空白 + find 定位等号 + 切片取值，三步走最稳；")
print("6. 规则校验：整串方法（isdigit/isalnum/islower）只能做粗筛，")
print("   精确到「逐字符」时必须用循环或 any()（第 7 / 8 / 11 章）。")
