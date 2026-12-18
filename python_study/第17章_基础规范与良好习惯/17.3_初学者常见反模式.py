# -*- coding: utf-8 -*-
"""
================================================================================
第 17 章 基础规范与良好习惯
17.3 初学者常见反模式
================================================================================
本节包含：
    17.3.1 复制粘贴式编程
    17.3.2 过深嵌套
    17.3.3 变量命名混乱
    17.3.4 宽泛异常捕获

语法边界说明：
    本章是总结章，允许使用第 3~16 章的全部语法（函数、类、模块、异常、文件）。
    本节会用到：函数、列表推导式、字典、try/except/raise（第 15 章）。
    本节所有「反例」都是能正常运行的代码（结果会打印出来），
    因为反模式的害处不是"跑不起来"，而是"跑得起来但很难改"；
    只有会直接报错的写法才写在注释里并标注「不运行」。
    本节不使用测试框架、不使用装饰器（@classmethod / @staticmethod 除外）、
    不引入任何第三方库。
================================================================================
"""

print("=" * 72)
print("17.3.1 复制粘贴式编程")
print("=" * 72)

# ------------------------------------------------------------------------------
# 【知识点 1】反例：同一段逻辑抄三份，提示文字忘了改
# ------------------------------------------------------------------------------
# 需求：三个表单字段的校验（手机号、邮箱），"非空"的判断完全一样。
def check_phone_bad(value):
    if value == "":
        return "手机号不能为空"
    if len(value) != 11:
        return "手机号长度必须是 11 位"
    return ""


def check_email_bad(value):
    """从 check_phone 复制过来的：字段名改了，长度规则和提示忘了改。"""
    if value == "":
        return "邮箱不能为空"
    if len(value) != 11:
        return "手机号长度必须是 11 位"        # ← 复制后漏改，bug 就长这样
    return ""


print("check_phone_bad('') =", check_phone_bad(""))              # 手机号不能为空
print("check_phone_bad('138') =", check_phone_bad("138"))        # 手机号长度必须是 11 位
print("check_email_bad('') =", check_email_bad(""))              # 邮箱不能为空
print("check_email_bad('a@b.com') =", check_email_bad("a@b.com"))
# 手机号长度必须是 11 位          ← 一个合法的邮箱被判为不合法，提示还说的是"手机号"

# 请注意这个 bug 的特征：**程序没有报错**，只是行为错了。
# 复制粘贴的危险不在于"写错语法"，而在于"改的时候漏掉另一份"。

# C++ 对比：
#     // C++ 里复制粘贴同样常见，模板/宏写起来更麻烦，于是更倾向"抄一份改改"。
#     // 但 C++ 一般会把校验逻辑抽成一个函数放进 utils：
#     //   std::string check_required(const std::string& v, const std::string& name);
#     // 差异：C++ 的编译器不会发现"提示文字写错"，Python 也不会——
#     //       这类问题只能靠重构 + 测试发现（17.4 节）。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 2】怎么发现重复，怎么重构
# ------------------------------------------------------------------------------
# 发现重复的四个土办法：
#   1) 在项目里搜索一句提示文字（如"不能为空"），看它出现了几次；
#   2) 看 diff：一次改动里有 3 个几乎一样的 hunk，就是重复信号；
#   3) 数行数：同一段 3 行以上的代码出现 2 次，就值得抽；
#   4) 改需求时问自己"要改几处"——超过一处，就是重复代码。
#
# 重构手法：抽公共部分 + 把差异变成参数（字段名、长度、提示语都是"差异"）。
def check_required(value, field_name):
    """公共部分：非空校验。以后加字段只调用它，不再复制。"""
    if value == "":
        return field_name + "不能为空"
    return ""


def check_phone(value):
    message = check_required(value, "手机号")
    if message:
        return message
    if len(value) != 11:
        return "手机号长度必须是 11 位"
    return ""


def check_email(value):
    message = check_required(value, "邮箱")
    if message:
        return message
    if "@" not in value:
        return "邮箱格式不正确"
    return ""


print("check_phone('') =", check_phone(""))              # 手机号不能为空
print("check_email('') =", check_email(""))              # 邮箱不能为空
print("check_email('a@b.com') =", check_email("a@b.com"))    # （空字符串，表示通过）
print("check_email('atmail.com') =", check_email("atmail.com"))   # 邮箱格式不正确

# 重构后的收益：改"不能为空"这句提示，只需要改 check_required 一处；
# 新增"用户名"字段，也只需要写一个 4 行的函数，而不是再抄 8 行。

# C++ 对比：
#     // C++ 的等价重构是把公共判断提成函数，用参数传差异：
#     //   std::string check_required(const std::string& v, const std::string& name);
#     // 差异：C++ 会为了"避免函数调用开销"而写宏或内联；
#     //       Python 调用开销相对更大，但正确性优先，且可读性收益远超这点开销。

print("=" * 72)
print("17.3.2 过深嵌套")
print("=" * 72)

# ------------------------------------------------------------------------------
# 【知识点 3】反例：五层 if 的「箭头代码」
# ------------------------------------------------------------------------------
# 需求：判断一个用户能否下单（登录、账号有效、余额够、有库存、在售）。
def can_buy_bad(user, product, stock):
    if user is not None:                        # 第 1 层
        if user["active"]:                      # 第 2 层
            if product["on_sale"]:              # 第 3 层
                if stock > 0:                   # 第 4 层
                    if product["price"] <= user["balance"]:     # 第 5 层
                        return "可以下单"
                    else:
                        return "余额不足"
                else:
                    return "库存不足"
            else:
                return "商品已下架"
        else:
            return "账号已冻结"
    else:
        return "未登录"


buyer = {"name": "张三", "active": True, "balance": 500}
poor = {"name": "王五", "active": True, "balance": 100}
frozen = {"name": "李四", "active": False, "balance": 500}
product = {"name": "键盘", "price": 300, "on_sale": True}
off_shelf = {"name": "鼠标", "price": 100, "on_sale": False}

print("正常下单：", can_buy_bad(buyer, product, 10))          # 可以下单
print("余额不足：", can_buy_bad(poor, product, 10))           # 余额不足
print("未登录：", can_buy_bad(None, product, 10))             # 未登录
print("账号冻结：", can_buy_bad(frozen, product, 10))         # 账号已冻结
print("库存为零：", can_buy_bad(buyer, product, 0))           # 库存不足
print("商品下架：", can_buy_bad(buyer, off_shelf, 10))        # 商品已下架

# 问题不在"能不能跑"，而在阅读成本：
#   · 要判断"库存不足"是什么条件触发的，必须从最外层数到最内层；
#   · 每加一条规则就多缩进一层，很快会超出屏幕右侧；
#   · 缩进越深，读者越容易看错 else 属于哪个 if。

# C++ 对比：
#     // C++ 里同样会写出这种代码，而且为了省函数调用，嵌套往往更深：
#     //   if (user) { if (user->active) { if (product.on_sale) { ... } } }
#     // 差异：C++ 的大括号让层级更明显，但深缩进同样难读，
#     //       Google C++ Style 明确建议"函数缩进不要超过 4 层"。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 4】改造：守卫式（guard clause）+ 提前 return
# ------------------------------------------------------------------------------
# 核心思路：**把"不满足就结束"的情况先挡在门口**，
# 剩下的代码就是"一切正常"的主干，缩进自然变浅。
def can_buy(user, product, stock):
    if user is None:                                # 守卫 1：未登录
        return "未登录"
    if not user["active"]:                          # 守卫 2：账号冻结
        return "账号已冻结"
    if not product["on_sale"]:                      # 守卫 3：商品下架
        return "商品已下架"
    if stock <= 0:                                  # 守卫 4：没库存
        return "库存不足"
    if product["price"] > user["balance"]:          # 守卫 5：钱不够
        return "余额不足"
    return "可以下单"                                # 主干：一切正常


print("正常下单：", can_buy(buyer, product, 10))          # 可以下单
print("未登录：", can_buy(None, product, 10))             # 未登录
print("账号冻结：", can_buy(frozen, product, 10))         # 账号已冻结
print("库存为零：", can_buy(buyer, product, 0))           # 库存不足
print("商品下架：", can_buy(buyer, off_shelf, 10))        # 商品已下架
print("两种写法结论一致：",
      can_buy_bad(buyer, off_shelf, 10) == can_buy(buyer, off_shelf, 10))    # True

# 三条可操作的改造原则：
#   1) 先写"异常/失败"分支，用 return 立刻结束，别用 else 层层包裹；
#   2) 把最深的那一层搬到最外面（顺序不影响结论时）；
#   3) 一行 if 后面只跟一个 return，读者的眼睛不用来回找 else。

# C++ 对比：
#     // C++ 里这叫 early return，同样常见：
#     //   if (!user) return "未登录";
#     //   if (!user->active) return "账号已冻结";
#     // 差异：C++ 多返回路径要担心资源释放（现代 C++ 用 RAII 解决）；
#     //       Python 有自动垃圾回收，提前 return 没有任何负担。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 5】合并同义条件：用 and / or 替掉一层 if
# ------------------------------------------------------------------------------
# 反例：两层 if 做的事完全一样，可以直接合并成一个条件。
def check_bad(score):
    if score < 0:
        return "分数非法"
    if score > 100:
        return "分数非法"
    return "分数合法"


# 正例：区间判断用链式比较（17.1.3），一步挡掉两头。
def check(score):
    if not 0 <= score <= 100:
        return "分数非法"
    return "分数合法"


print("check(-1) =", check(-1), " check(120) =", check(120))    # 分数非法 分数非法
print("check(85) =", check(85))                                  # 分数合法
print("两种写法一致：", check(-1) == check_bad(-1))             # True

# 另一类常见重复：多个条件走同一个分支，用 or 合起来
def discount_bad(level):
    if level == "gold":
        return 0.8
    if level == "silver":
        return 0.8
    return 1.0


def discount(level):
    if level in ("gold", "silver"):        # 成员判断（第 4 章）
        return 0.8
    return 1.0


print("discount('gold') =", discount("gold"), " discount('bronze') =", discount("bronze"))
# 0.8  1.0

# C++ 对比：
#     // C++ 里合并条件同样常见：
#     //   if (level == "gold" || level == "silver") return 0.8;
#     // 差异：C++ 没有 in 运算符，两个值要写两次比较；
#     //       Python 的 `x in (a, b)` 直接表达"属于这个集合"，可读性更好。

print("=" * 72)
print("17.3.3 变量命名混乱")
print("=" * 72)

# ------------------------------------------------------------------------------
# 【知识点 6】反例：data1 / data2 / new_data / tmp 满天飞
# ------------------------------------------------------------------------------
# 需求：求"高于阈值的那些分数的平均值"。
def average_above_bad(data1, data2):
    tmp = []
    for d in data1:
        if d > data2:
            tmp.append(d)
    new_data = 0
    for d in tmp:
        new_data += d
    if len(tmp) == 0:
        return 0
    data3 = new_data / len(tmp)
    return data3


print("average_above_bad(...) =", average_above_bad([55, 80, 92, 60], 60))    # 86.0

# 这段代码没有语法问题，但读起来要不停回查：
#     data1 是分数还是学生？data2 是阈值还是班级？
#     tmp 装的是什么？new_data 是总和还是平均？data3 和 data1 什么关系？
# 名字里没有信息，读者只能靠"读完整段代码 + 记住类型"来理解。

# C++ 对比：
#     // C++ 里 data1/data2 同样会出现，但静态类型至少能告诉你它是 int 还是 vector：
#     //   double averageAbove(const std::vector<int>& data1, int data2);
#     // 差异：C++ 的签名能补一部分信息，Python 的函数签名只有名字——
#     //       所以 Python 里"名字即注释"的重要性更高。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 7】改造：让名字直接说出"是什么、单位、用途"
# ------------------------------------------------------------------------------
def average_above(scores, threshold):
    """大于阈值的分数的平均值；没有符合条件的分数时返回 0.0。"""
    above = [score for score in scores if score > threshold]
    if len(above) == 0:
        return 0.0
    return sum(above) / len(above)


print("average_above([55, 80, 92, 60], 60) =", average_above([55, 80, 92, 60], 60))
# 86.0
print("两个版本结果一致：",
      average_above([55, 80, 92, 60], 60) == average_above_bad([55, 80, 92, 60], 60))
# True

# 命名时的三个自检问题：
#   1) 这个名字能填进一句话吗？—— "above 是高于阈值的分数列表"。
#   2) 同事只看名字，能猜出类型吗？—— scores 是列表，threshold 是数字。
#   3) 名字里有单位吗？—— timeout_seconds 比 timeout 明确。
#
# 关于缩写：常见词可以缩写（max_score、idx），自定义缩写不行（sc_avg 谁也看不懂）。

# C++ 对比：
#     // C++ 里同一条原则表现为"不要用 a/b/tmp 当参数名"，
#     // 而且不少团队要求带单位后缀：timeout_ms、size_bytes。
#     // 差异：C++ 有 const 引用、类型名等额外信息辅助阅读；
#     //       Python 只剩名字，所以名字要承担更多解释责任。

print("=" * 72)
print("17.3.4 宽泛异常捕获")
print("=" * 72)

# ------------------------------------------------------------------------------
# 【知识点 8】裸 except：连"退出程序"都会被吞掉
# ------------------------------------------------------------------------------
# 裸 except 等价于 except BaseException，它会捕获 SystemExit、KeyboardInterrupt，
# 也就是说：用户按 Ctrl+C、程序调用 sys.exit()，都会被它"吃掉"。
try:
    raise SystemExit("模拟用户要求退出")
except:                                     # 裸捕获（反例）
    print("裸 except 把 SystemExit 也接走了，程序没能退出")

print("这行还能执行，说明退出信号被吞了 —— 这是裸 except 最危险的地方")

# 正确做法：如果你真需要兜底，至少写成 except Exception，
# 让"真正的退出信号"继续往上传播。

# C++ 对比：
#     // C++ 的 catch (...) 同样会吞掉一切，但 C++ 没有"键盘中断异常"这种东西，
#     // 信号处理（SIGINT）走的是另一套机制，不会被 catch (...) 拦住。
#     // 差异：Python 把 Ctrl+C 也做成了异常（KeyboardInterrupt），
#     //       所以裸捕获在 Python 里更容易制造"程序杀不掉"的怪现象。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 9】except Exception：把"真正的 bug"也当成"可预期错误"
# ------------------------------------------------------------------------------
def divide_bad(a, b):
    """反例：任何异常都返回 None，调用者无法区分"除零"和"参数传错了类型"。"""
    try:
        return a / b
    except Exception:
        return None


print("divide_bad(10, 2) =", divide_bad(10, 2))          # 5.0
print("divide_bad(10, 0) =", divide_bad(10, 0))          # None（除零，可预期）
print("divide_bad('10', 2) =", divide_bad("10", 2))      # None（这是代码 bug！）

# 三种情况看起来一样，但性质完全不同：
#   5.0  —— 正常
#   None —— 除数为 0，属于"输入问题"，可以提示用户
#   None —— 参数类型错了，属于"程序 bug"，应该让开发者立刻看到
# 宽泛捕获把后两者混成一种，bug 就被"藏"进了正常返回值里。

# C++ 对比：
#     // C++ 对应写法是 catch (...) { return std::nullopt; }
#     // 同样会把 std::bad_alloc、逻辑错误全部吞掉，
#     // 而且 C++ 里吞掉异常后栈已经展开，很难排查。
#     // 差异：C++ 的异常类型通常更"工程化"（自定义异常类），
#     //       Python 内置异常层级很细（ValueError/TypeError/ZeroDivisionError），
#     //       所以"只捕获具体类型"在 Python 里更划算。

print("-" * 72)

# ------------------------------------------------------------------------------
# 【知识点 10】只捕获能处理的异常，其余打印或重抛
# ------------------------------------------------------------------------------
# 三个判断问题：
#   1) 这个异常我知道怎么处理吗？（能提示用户 / 能换条路径）
#   2) 我会不会把 TypeError、AttributeError 这类"代码 bug"一起抓住？
#   3) 抓住之后，是"处理掉"还是"补信息再抛上去"？
def divide(a, b):
    """只处理"除零"这一种可预期错误，其他异常继续往上抛。"""
    try:
        return a / b
    except ZeroDivisionError:
        print("  提示：除数不能为 0，本次返回 None")
        return None


print("divide(10, 2) =", divide(10, 2))        # 5.0
print("divide(10, 0) =", divide(10, 0))
# 提示：除数不能为 0，本次返回 None
# None

# 类型错误不在这个函数的职责内，让它往上抛，交给调用方/开发者：
try:
    divide("10", 2)
except TypeError as error:
    print("上层捕获到 TypeError：", error)
# 上层捕获到 TypeError： unsupported operand type(s) for /: 'str' and 'int'

# 另一种模式：补上"人话"再重抛，保留原始异常信息
def parse_score(text):
    try:
        return int(text)
    except ValueError:
        raise ValueError("分数必须是整数，实际收到：" + repr(text))


for raw in ["88", "缺考"]:
    try:
        print("parse_score(", raw, ") =", parse_score(raw))
    except ValueError as error:
        print("parse_score(", raw, ") 失败：", error)
# parse_score( 88 ) = 88
# parse_score( 缺考 ) 失败： 分数必须是整数，实际收到：'缺考'

# 两条底线：
#   · 不要"既打印又重抛"——日志会重复两遍，排查时误以为出了两次错；
#   · 不要 except Exception: pass —— 这是"静默失败"，比崩溃更难查。

# C++ 对比：
#     // C++ 里对应的规范几乎一样：catch 具体类型，其余交给上层：
#     //   try { return a / b; } catch (const std::runtime_error& e) { throw; }
#     // 差异：C++ 的 what() 只是一个字符串，没法带结构化信息；
#     //       Python 的异常对象本身就是数据载体，可以 access e.args。
#     // 另一处差异：C++ 除零是未定义行为（整数）或抛异常（浮点不一定），
#     //       Python 的 ZeroDivisionError 是确定的、可捕获的。

print("=" * 72)
print("本节小结")
print("=" * 72)
print("1. 复制粘贴的危险不是语法错误，而是「改一处漏两处」，程序照跑、行为已错；")
print("2. 发现重复靠搜索提示文字、看 diff、数行数，超过 2 份就抽公共函数、差异变参数；")
print("3. 箭头代码（多层 if）用守卫式改造：先挡失败分支、提前 return、主干不缩进；")
print("4. 同一分支的多个条件用 or / in 合并，区间判断用 0 <= x <= 100；")
print("5. data1/data2/tmp/new_data 会让读者反复回查，名字要能自己说明「是什么、单位、用途」；")
print("6. 裸 except 等价于捕获 BaseException，连 Ctrl+C 与 sys.exit 都会被吞掉；")
print("7. except Exception 会把 TypeError 这类真 bug 一并藏进正常返回值，极难排查；")
print("8. 只捕获自己会处理的异常（如 ZeroDivisionError / ValueError），其余补信息后重抛或让它上浮。")
