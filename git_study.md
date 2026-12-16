# Git 学习笔记：把本地项目上传到 GitHub

> 目标：从零把 `/Users/wzx/Desktop/项目/Agent开发` 上传到 GitHub。
>
> 当前项目初始状态：

```
/Users/wzx/Desktop/项目/Agent开发/
└── python_study/
    ├── 01_variables_data_types_io.py
    ├── 02_operators_expressions.py
    ├── 03_strings_text_processing.py
    └── hello_word.py
```

**还没有 `.git` 目录**（说明没初始化过仓库），也没有 `.gitignore`。所以要从零走一遍完整流程。

---

## 一、先理解 Git 的四个区域（很重要）

这是理解所有 git 命令的地基：

```
工作区(你改的文件)  →  暂存区(staging)  →  本地仓库(local repo)  →  远程仓库(GitHub)
        git add ────────┘    git commit ────────┘      git push ─────────┘
```

- **工作区**：就是你能看到、能编辑的文件夹
- **暂存区**：`git add` 后，文件进入"待提交清单"，是提交前的预览区
- **本地仓库**：`git commit` 后，形成一条不可变的历史记录（版本快照）
- **远程仓库**：`git push` 后，把本地历史同步到 GitHub

日常循环就是：改代码 → `add` → `commit` → `push`。

---

## 二、第一步：检查环境并配置身份

```bash
git --version
```

如果没装，macOS 执行 `xcode-select --install` 或 `brew install git`。

然后配置提交者身份（**只需一次，全局生效**），提交记录里会带上这个信息：

```bash
git config --global user.name "你的GitHub用户名"
git config --global user.email "你的GitHub注册邮箱"
```

检查配置是否生效：

```bash
git config --global --list
```

> 小知识：`--global` 表示对当前用户所有仓库生效；如果只在某个仓库用不同身份，去掉 `--global` 在该仓库内执行即可。

---

## 三、第二步：创建 `.gitignore`

这一步对本项目很有必要 —— 避免把 `__pycache__`、虚拟环境、macOS 的 `.DS_Store` 这些"垃圾文件"传上去。

新建文件 `/Users/wzx/Desktop/项目/Agent开发/.gitignore`：

```gitignore
# Python
__pycache__/
*.py[cod]
*$py.class
*.so
venv/
.venv/
env/
.idea/
.vscode/
.pytest_cache/

# 环境变量与密钥（绝对不能上传）
.env
.env.local

# macOS
.DS_Store
```

> 注意：`.gitignore` 只对**尚未被 Git 跟踪**的文件生效，所以一定要在第一次 `git add` 之前就建好，否则后面还要额外处理缓存。

---

## 四、第三步：初始化仓库并完成第一次提交

**进入项目目录**（注意路径含中文，务必加引号）：

```bash
cd "/Users/wzx/Desktop/项目/Agent开发"
```

**1. 初始化**，生成 `.git` 目录，把当前文件夹变成 Git 仓库：

```bash
git init
```

**2. 查看状态**，你会看到所有文件都是红色（未跟踪）：

```bash
git status
```

**3. 添加所有文件到暂存区**，`.` 表示当前目录全部：

```bash
git add .
```

**4. 再查一次状态**，文件应该变成绿色（已暂存）。这一步是养成习惯的关键，能确认你到底提交了什么：

```bash
git status
```

**5. 提交，形成第一个版本快照**：

```bash
git commit -m "feat: 初始化 Python 学习项目"
```

**6. 确认提交成功**：

```bash
git log --oneline
```

---

## 五、第四步：在 GitHub 上创建空仓库

打开 [github.com/new](https://github.com/new)，注意三个要点：

| 选项 | 建议 |
|---|---|
| Repository name | 用英文，如 `python-study`（仓库名不支持中文） |
| Public / Private | 学习项目选 Public 即可 |
| **Initialize this repository** | ⚠️ **全部不要勾选**（不要加 README、不要加 .gitignore、不要加 License） |

> 为什么必须留空？因为本地已经有提交记录了，如果 GitHub 那边也初始化了 README，两个仓库会有各自独立的历史，push 时就会报 `rejected: fetch first` 的冲突错误。留空能省掉一堆麻烦。

创建后拿到仓库地址，形如：

```
https://github.com/你的用户名/python-study.git
```

---

## 六、第五步：关联远程仓库并推送

**1. 把本地仓库和 GitHub 仓库"接线"**，`origin` 是给这个远程地址起的别名（约定俗成）：

```bash
git remote add origin https://github.com/你的用户名/python-study.git
```

**2. 检查是否关联成功**：

```bash
git remote -v
```

**3. 把默认分支改名为 `main`**（GitHub 现在默认用 `main`，老版本 Git 初始化出来是 `master`）：

```bash
git branch -M main
```

**4. 推送**，`-u` 是把本地 `main` 和远程 `main` 绑定，以后直接 `git push` 就行：

```bash
git push -u origin main
```

### 认证问题（大概率会遇到）

现在 GitHub **不再支持密码认证**，推送时会要求凭据，二选一：

**方案 A：Personal Access Token（HTTPS，最快）**

1. GitHub → Settings → Developer settings → Personal access tokens → Tokens (classic) → Generate new token
2. 勾选 `repo` 权限，生成后**立刻复制**（页面刷新就看不到了）
3. 推送时 `Username` 填你的用户名，`Password` 填这个 **token**（不是登录密码）

**方案 B：SSH 密钥（推荐长期用，配一次免密）**

```bash
ssh-keygen -t ed25519 -C "你的GitHub邮箱"
```

一路回车即可，然后复制公钥内容：

```bash
cat ~/.ssh/id_ed25519.pub
```

把输出粘贴到 GitHub → Settings → SSH and GPG keys → New SSH key。最后把远程地址换成 SSH 形式：

```bash
git remote set-url origin git@github.com:你的用户名/python-study.git
```

> 小知识：HTTPS 方式每次都要 token，SSH 方式用密钥对认证，配好后永久免密，所以长期开发建议用 SSH。

---

## 七、验证成果

推送成功后，刷新 GitHub 页面，应该能看到 `python_study/` 目录和里面的 4 个 py 文件，以及 `.gitignore`。本地再确认一下：

```bash
git status          # 应该显示 nothing to commit, working tree clean
git log --oneline   # 能看到你的提交
```

---

## 八、之后的日常流程（学会这几个就够用了）

```bash
git status                    # 改完代码先看状态
git diff                      # 看具体改了哪几行（未暂存）
git add 文件名                 # 只添加某个文件，比 git add . 更精准
git commit -m "fix: 修复字符串切片bug"
git push                      # 因为之前 -u 绑定了，无需再写 origin main
```

几个配套的"后悔药"命令，学习阶段一定会用上：

```bash
git log --oneline             # 看提交历史
git checkout -- 文件名         # 丢弃工作区对某文件的修改
git reset HEAD 文件名          # 把文件从暂存区撤回（取消 git add）
git remote -v                 # 查看远程地址
```

---

## 九、关于提交信息的规范

`feat:`、`fix:` 是 [Conventional Commits](https://www.conventionalcommits.org/) 约定式提交规范，很多团队在用：

| 前缀 | 用途 |
|---|---|
| `feat:` | 新功能 |
| `fix:` | 修 bug |
| `docs:` | 文档变更 |
| `refactor:` | 重构（不改功能） |
| `chore:` | 杂项（配置、依赖） |

学习阶段不强求，但养成习惯对未来协作很有帮助。

---

## 十、两点提醒

1. 路径 `/Users/wzx/Desktop/项目/Agent开发` 含中文和空格，所有 `cd`、`git remote add` 里的路径/URL 建议**都用引号包起来**，避免 shell 解析出错。
2. 如果 `push` 报 `rejected: fetch first`，说明远程仓库不是空的，需要先 `git pull --rebase origin main` 再推送。
