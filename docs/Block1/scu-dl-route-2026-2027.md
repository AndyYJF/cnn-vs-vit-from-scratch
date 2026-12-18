# 川大 AI 大一 · 深度学习自学与实验总路线（2026–2027）

本路线对应 `cnn-vs-vit-from-scratch` 全周期计划（2026-12-08 至 2027 春季第 10 教学周）。12 月 16 日修订版：保留已全部验收的 Day 1–7（阶段 0 Python 基础与面向对象），将期末前多出的一周（12.16–12.22，Day 8–14，45–50m/天）排入 B1-01（NumPy 与广播）+ B1-02（够用的线性代数）并在 Day 14 设期末备考暂停断点；考后 Day 15–16 学 B1-03（偏导数与链式法则），后续 B1-04~B5-04 以 Day 17–37 完整保留并绑定稳定任务标识。高数、C++、英语期末复习优先；备考留白段与春节留白段请点击「暂停学习」。

## 阶段 0 · 期末前把 Python 写起来（DDL 2026-12-28）

### Day 1 · 仓库与 AI 边界工具初始化
任务标识：B0-01
在本地确认 Python 与 Git 可用，新建项目仓库 `cnn-vs-vit-from-scratch` 并配置 `.gitignore`（排除原始数据与权重文件）。按总纲第五部分做好编辑器与 Agent 边界设置：① 提交 `.vscode/settings.json` 写入 `"editor.inlineSuggest.enabled": false` 关掉行内灰字补全（若用 Cursor 关掉 Cursor Tab，PyCharm 关掉 Full Line 整行补全，普通函数名下拉提示可保留）；② 提交根目录 `CLAUDE.md`，完整写入知识库《给 AI 的说明》模板，第 5 条填「期末前 · Python 练习（所有练习代码自己写；AI 仅解释 Python 写法对应 C++ 的什么、解释报错含义）」，并追加一句「不修改 `models/`、`engine/`、`data/` 下的文件」；③ 提交 `AI_BOUNDARY.md`（建立「日期 | 工具 | 问了什么 | 用了它的什么 | 是否越界」记录表头）与初始 `README.md`，推送到远程仓库。
验收：仓库成功 `git push` 到远程，编辑器行内补全已关闭，`CLAUDE.md` 与 `AI_BOUNDARY.md` 已入库。
资料：scu-dl-plan/latest/pages/master-plan.md#tool-settings, scu-dl-plan/latest/pages/master-plan.md#prompt-for-ai, scu-dl-plan/latest/pages/blocks-checklist.md#stage-0-blocks
- 检查本地 Python 与 Git 环境并初始化仓库与 .gitignore | 10 | 资料
- 编写 .vscode/settings.json、CLAUDE.md 与 AI_BOUNDARY.md | 15 | 编码
- 首次 git commit 并 push 到远程仓库核对 | 5 | 验收

### Day 2 · Python 函数与第 1 道 C++ 作业改写
任务标识：B0-02a
【视频使用原则】1.5 倍速只看列出的分 P；前面 p14–50 基础语法、判断和循环能读懂直接跳过；看懂思路后合上视频自己写，写不出再回看对应片段。【视频】黑马程序员 Python 教程 p51–61 函数（https://www.bilibili.com/video/BV1qW4y1a7fU?p=51）。【文字】Python 官方教程中文版选读第 3–4 章函数部分（https://docs.python.org/zh-cn/3/tutorial/index.html）。挑第 1 道自己写过的 C++ 基础作业（例如封装函数求一组数的最大值/最小值，顺带复习 C++ 期末），独立改写成 Python 脚本；报错时先从最后一行读起，按「卡住先自己走三步」排查。
验收：不看视频独立跑通第 1 道 C++ 函数改写脚本并提交仓库，能说清 Python 函数参数、返回值与 C++ 函数的对应关系。
资料：scu-dl-plan/latest/pages/master-plan.md#stage-1-python, scu-dl-plan/latest/pages/master-plan.md#three-steps-when-stuck, scu-dl-plan/latest/pages/daily-split-map.md#stage-0-split-table
- 每日闪卡学习与抽背 | 5 | 闪卡
- 1.5倍速观看黑马 p51-61 函数并选读官方教程 | 12 | 资料
- 合上视频将第 1 道 C++ 函数题独立改写为 Python | 13 | 编码
- 运行脚本验证边界输入并 git commit | 5 | 验收

### Day 3 · Python 列表、切片与 C++ 数组/排序改写
任务标识：B0-02b
【视频】1.5 倍速观看黑马程序员 Python 教程 p62–67 列表（https://www.bilibili.com/video/BV1qW4y1a7fU?p=62）与 p71 切片（https://www.bilibili.com/video/BV1qW4y1a7fU?p=71），已懂部分跳过。【文字】Python 官方教程中文版第 5 章列表部分（https://docs.python.org/zh-cn/3/tutorial/index.html）。挑第 2 道自己写过的 C++ 数组或排序作业（如冒泡/选择排序或数组去重统计），合上视频用 Python 列表、`for` 循环与切片改写并运行。
验收：数组/排序改写脚本独立跑通并提交仓库，能口头说出 Python 列表（动态长度、负索引与左闭右开切片）与 C++ 数组的主要差异。
资料：scu-dl-plan/latest/pages/master-plan.md#stage-1-python, scu-dl-plan/latest/pages/blocks-checklist.md#stage-0-blocks
- 每日闪卡学习与抽背 | 5 | 闪卡
- 1.5倍速观看黑马 p62-67 列表与 p71 切片 | 12 | 资料
- 独立将 C++ 数组或排序作业改写为 Python 列表与切片实现 | 18 | 编码
- 对比 C++ 数组与 Python 列表差异并提交代码 | 5 | 验收

### Day 4 · Python 字典与字符频次统计改写
任务标识：B0-03a
【视频】1.5 倍速观看黑马程序员 Python 教程 p75–76 字典（https://www.bilibili.com/video/BV1qW4y1a7fU?p=75）。【文字】阅读 CS231n Python 教程的 Python 容器（Lists / Dictionaries / Loops / Comprehensions）部分（https://cs231n.github.io/python-numpy-tutorial/）。把 C++ 写过的「统计字符出现次数」作业独立改写成 Python 字典版本，练习键值读写、键存在性判断与 `items()` 遍历。
验收：字符频次统计字典版独立跑通并提交仓库，不查资料能写出字典增改与遍历。
资料：scu-dl-plan/latest/pages/master-plan.md#stage-1-python, scu-dl-plan/latest/pages/daily-split-map.md#stage-0-split-table
- 每日闪卡学习与抽背 | 5 | 闪卡
- 观看黑马 p75-76 字典并读 CS231n Python 容器部分 | 12 | 资料
- 独立将 C++ 统计字符出现次数改写为 Python 字典版 | 13 | 编码
- 测试多组字符串输入并提交仓库 | 5 | 验收

### Day 5 · Python 模块拆分与多文件 import 调用
任务标识：B0-03b
【视频】1.5 倍速观看黑马程序员 Python 教程 p94–95 模块（https://www.bilibili.com/video/BV1qW4y1a7fU?p=94）。【文字】阅读 CS231n Python 教程 Functions 部分（https://cs231n.github.io/python-numpy-tutorial/）。把前几天写好的排序或字符统计函数抽离到独立的工具 `.py` 文件中，在主脚本中通过 `import` / `from ... import ...` 调用，并用 `if __name__ == "__main__":` 保护模块自测代码（为寒假 `models/`、`data/`、`engine/` 模块化工程打底）。
验收：多文件模块导入脚本运行无报错并提交仓库，能说清 `import` 查找路径与 `__name__` 的作用。
资料：scu-dl-plan/latest/pages/master-plan.md#stage-1-python, scu-dl-plan/latest/pages/master-plan.md#repo-and-repro
- 每日闪卡学习与抽背 | 5 | 闪卡
- 观看黑马 p94-95 模块并读完 CS231n 函数小节 | 10 | 资料
- 拆分独立 .py 工具模块并在主脚本中 import 调用 | 15 | 编码
- 验证单模块直接运行与被导入运行均正常并提交 | 5 | 验收

### Day 6 · 闭卷列表统计脚本与本地→Git→Colab 闭环
任务标识：B0-04
检验总纲阶段一「学到哪里」的核心标准：① 关掉一切教程与旧代码，闭卷手写一个完整 Python 脚本：用函数计算一个数字列表的均值和最大值，再打印结果；② 本地运行通过后按 Git 流程 `git push` 到远程仓库；③ 打开 Google Colab，先在 Colab 设置里关掉内置 AI 补全和代码生成（报错旁的 AI 解释按钮须自己走完排错三步法再用），然后在 Colab 中 `git clone` / `git pull` 拉取仓库并运行刚写的脚本。（提示：若此时期末复习紧张，完成今天后即可在 Flstudy 点击「暂停学习」专心备考，把 Day 7–8 的类与对象留到考后。）
验收：闭卷独立写出均值与最大值脚本，Colab 成功拉取仓库并跑出与本地完全一致的结果，Colab 内置 AI 补全与代码生成已关闭。
资料：scu-dl-plan/latest/pages/master-plan.md#stage-1-python, scu-dl-plan/latest/pages/master-plan.md#tool-settings, scu-dl-plan/latest/pages/blocks-checklist.md#stage-0-blocks
- 每日闪卡学习与抽背 | 5 | 闪卡
- 闭卷手写数字列表均值与最大值函数脚本并 push | 15 | 编码
- 在 Colab 关闭内置 AI 补全与生成、拉取仓库并跑通脚本 | 15 | 验收

### Day 7 · Python 类与对象初探（对照 C++ 类，可延至考后）
任务标识：B0-05a
【视频】1.5 倍速观看黑马程序员 Python 教程 p111–114 类和对象（https://www.bilibili.com/video/BV1qW4y1a7fU?p=111）。【文字】选读 Python 官方教程中文版第 9 章类初探（https://docs.python.org/zh-cn/3/tutorial/classes.html）与 CS231n Classes 小节。对照 C++ 面向对象里的类声明、构造函数、`this` 指针和成员变量，逐一弄清 Python 里 `class`、`__init__`、`self` 分别对应什么，亲手写一个最简玩具类验证实例化与方法调用。
验收：玩具类脚本运行正常，能不看资料讲清 `__init__` 与 `self` 对应 C++ 的构造函数与 `this`。
资料：scu-dl-plan/latest/pages/master-plan.md#stage-1-python, scu-dl-plan/latest/pages/master-plan.md#how-to-remember
- 每日闪卡学习与抽背 | 5 | 闪卡
- 观看黑马 p111-114 类和对象并对照阅读第 9 章 | 15 | 资料
- 手写最小 Python 类练习 __init__ 与 self 绑定 | 10 | 编码

## 阶段 0 进阶 · 期末前抢跑 NumPy 与线性代数（12.16–12.22，45–50m/天）

### Day 8 · 切换阶段边界 + NumPy 数组起步与二维切片视图
任务标识：B1-01-d1
鉴于 Day 7 已提前独立完成 `Rectangle` 与 `Student` 两个完整 Python 类，今天直接开启阶段 1 前置抢跑周：① 先闭卷快检种子闪卡「C++ 类改写 Python 时构造函数和成员变量写在哪」，并把仓库根目录 `AGENT.md` 第 5 条更新为「阶段 1 前置 · NumPy 与线性代数（所有实验代码与手算推导自己完成；AI 可讲概念并出题，检查写完的推导时只指出第一处错误位置）」；② 在本地环境确认 `numpy` 可导入，1.5 倍速观看技术蛋老师《Python Numpy 入门精华》前半段（数组创建、`ndim`/`shape`/`dtype`、基础索引与切片，https://www.bilibili.com/video/BV1xK411X7ZQ），阅读 CS231n 教程 NumPy Arrays 与 Array indexing 小节（https://cs231n.github.io/python-numpy-tutorial/）；③ 亲手写脚本练习二维矩阵切片（如取某一列 `a[:, 1]`、取子块 `a[0:2, 1:3]`、布尔掩码索引），并实验修改切片视图对原数组的影响。
验收：`AGENT.md` 第 5 条已更新，NumPy 创建与二维切片/布尔索引练习脚本独立跑通并提交仓库，能说清 `shape` 各维含义及切片共享内存视图特性。
资料：scu-dl-plan/latest/pages/master-plan.md#stage-2-winter, scu-dl-plan/latest/pages/master-plan.md#ai-stage-division, scu-dl-plan/latest/pages/daily-split-map.md#stage-1-split-table
- 每日闪卡学习与抽背 | 5 | 闪卡
- 更新 AGENT.md 第 5 条并观看技术蛋 NumPy 前半与 CS231n 数组索引 | 20 | 资料
- 独立编写 ndarray 创建、二维行列切片、布尔索引与视图共享内存验证脚本 | 20 | 编码
- 运行核对输出并 git commit | 5 | 验收

### Day 9 · NumPy 逐元素运算、reshape vs 转置与按特定轴求和
任务标识：B1-01-d2
【视频】观看技术蛋老师《Python Numpy 入门精华》后半段（数组数学运算、变形与聚合，https://www.bilibili.com/video/BV1xK411X7ZQ）以及李沐 05 线性代数 p3 按特定轴求和（https://www.bilibili.com/video/BV1eK4y1U7Qy?p=3，8 分钟；注意李沐 2021 录播与网页新版章节号不同，按标题对应）。【文字】阅读 CS231n NumPy Array math 小节与《动手学深度学习》1.3 线性代数前半（标量、向量、矩阵、张量与降维求和，https://zh.d2l.ai/chapter_preliminaries/linear-algebra.html）。把二维矩阵 `[N, D]` 的每一行看作 1 个样本、每一列看作 1 个特征，动手写脚本：① 对比 `sum(axis=0)` 与 `sum(axis=1)` 分别消掉了哪一维、剩下什么形状；② 拿一个非对称 `2×3` 矩阵对比 `reshape(3, 2)` 与转置 `.T` 的元素排列差异（绝不能把 `reshape` 当转置用！）。
验收：按轴求和与变形对比脚本跑通入库，不运行代码能直接说出形状 `[2, 3]` 在 `axis=0`、`axis=1` 求和后的结果形状，并能讲清 `reshape(3, 2)` 与 `.T` 的区别。
资料：scu-dl-plan/latest/pages/master-plan.md#stage-2-winter, scu-dl-plan/latest/pages/daily-split-map.md#stage-1-split-table
- 每日闪卡学习与抽背 | 5 | 闪卡
- 观看技术蛋 NumPy 后半、李沐 05 p3 按轴求和并读 D2L 1.3 前半 | 20 | 资料
- 编写 [2, 3] 矩阵 axis=0/1 求和及 reshape(3, 2) 与 .T 元素排列对比脚本 | 20 | 编码
- 闭卷预判多组按轴运算结果形状并运行核对 | 5 | 验收

### Day 10 · NumPy 广播机制与 keepdims=True 行减均值排雷实验
任务标识：B1-01-d3
【文字】精读 CS231n 教程 NumPy Broadcasting 小节（https://cs231n.github.io/python-numpy-tutorial/）。独立完成总计划最核心的广播排雷实验（寒假手写零均值预处理与防指数溢出 Softmax 都会直接用到）：① 拿一个 `2×3` 矩阵，先在纸上手算「每一行减去该行均值」，再分别写 Python 双重循环版和 NumPy 广播版核对一致；② 换成 `3×3` 方阵，去掉 `keepdims=True` 直接运行 `X - X.mean(axis=1)`——观察「程序完全不报错，但结果偷偷变成按列减」的隐蔽错误；③ 加回 `keepdims=True` 验证恢复按行减，用注释写清 NumPy 从右往左对齐维度的广播规则。
验收：`2×3` 与 `3×3` 行减均值对照代码跑通并提交，能合上笔记口头讲清「为什么保留长度为 1 的维度（`[N, 1]`）才能让广播按行对齐」，并闭卷刷通对应种子闪卡。
资料：scu-dl-plan/latest/pages/master-plan.md#stage-2-winter, scu-dl-plan/latest/pages/master-plan.md#how-to-remember, scu-dl-plan/latest/pages/blocks-checklist.md#stage-1-blocks
- 每日闪卡学习与抽背 | 5 | 闪卡
- 精读 CS231n Broadcasting 规则并纸上手算 2×3 矩阵每行减行均值 | 15 | 资料
- 编写 2×3 循环版 vs 广播版及 3×3 去掉 keepdims=True 隐蔽按列误减对照脚本 | 22 | 编码
- 口头复述右对齐广播机制并抽背 keepdims 种子闪卡 | 8 | 验收

### Day 11 · 够用的线性代数（一）：向量、基与矩阵线性变换直觉
任务标识：B1-02-d1
明确总纲数学减负边界：反向传播只用到向量、点积、矩阵乘法和转置，用不到行列式和特征值（直接跳过）。【视频】专注观看 3Blue1Brown《线性代数的本质》前 3 集核心动画：p2 向量究竟是什么、p3 线性组合/张成的空间与基、p4 矩阵与线性变换（https://www.bilibili.com/video/av6731067?p=2，共约 32 分钟）。边看边在草稿纸上画出一个 `2×2` 矩阵如何把二维标准基向量 `i, j` 变换到新位置（矩阵的两列就是变换后的两个基向量），并写几行 NumPy 代码验算任意二维向量经过该变换后的落点坐标。
验收：看完 3B1B p2–p4 并留存手绘基向量变换草稿，能用自己的话说清「矩阵的列就是基向量变换后的去向」。
资料：scu-dl-plan/latest/pages/master-plan.md#stage-2-winter, scu-dl-plan/latest/pages/daily-split-map.md#stage-1-split-table
- 每日闪卡学习与抽背 | 5 | 闪卡
- 观看 3B1B《线性代数的本质》p2-p4 建立矩阵线性变换直觉 | 30 | 资料
- 纸上手画 2×2 基向量线性变换并用简短 NumPy 脚本验算向量落点 | 10 | 编码

### Day 12 · 够用的线性代数（二）：矩阵乘法复合变换与点积几何视角
任务标识：B1-02-d2
【视频】观看 3Blue1Brown《线性代数的本质》余下两集必看篇：p5 矩阵乘法与线性变换复合（https://www.bilibili.com/video/av6731067?p=5）以及 p10 点积与对偶性（https://www.bilibili.com/video/av6731067?p=10，两集共约 23 分钟）。在草稿纸上用两个简单的 `2×2` 变换（例如旋转 90° 与水平剪切）画图体会为什么先后顺序不同结果就不同（`A @ B != B @ A`），再写一个简短 NumPy 脚本验证 `A @ B` 与 `B @ A` 的差异，以及两个向量同向、正交、反向时的点积符号。
验收：看完 3B1B p5 与 p10，能从复合变换先后顺序解释矩阵乘法不可随意交换，并用 NumPy 验证点积投影与乘法非交换性。
资料：scu-dl-plan/latest/pages/master-plan.md#stage-2-winter, scu-dl-plan/latest/pages/daily-split-map.md#stage-1-split-table
- 每日闪卡学习与抽背 | 5 | 闪卡
- 观看 3B1B《线性代数的本质》p5 矩阵乘法复合与 p10 点积 | 23 | 资料
- 编写 NumPy 脚本验证 A @ B != B @ A 及向量正交/同向/反向点积 | 12 | 编码
- 归纳点积代数计算与几何投影的对应关系 | 5 | 验收

### Day 13 · 够用的线性代数（三）：矩阵乘法计算视角与批量形状铁律
任务标识：B1-02-d3
【视频】观看李沐 05 线性代数 p1（https://www.bilibili.com/video/BV1eK4y1U7Qy?p=1，9 分钟，从计算角度理解矩阵乘法：结果里每个元素都是左边一行与右边一列的点积）。【文字】读完《动手学深度学习》1.3 线性代数至乘积一节（https://zh.d2l.ai/chapter_preliminaries/linear-algebra.html）。动手完成两件事：① 在纸上逐元素手算一个 `2×3` 乘 `3×2` 矩阵乘法，再用 NumPy `@` 逐项核对；② 提前演练神经网络单层批量前向公式 `Z = X @ W + b`：设 4 个样本、3 维输入 `X`（形状 `[4, 3]`），权重 `W`（形状 `[3, 2]`），偏置 `b`（形状 `[1, 2]`），写脚本对比逐元素乘 `*` 与矩阵乘法 `@` 的本质区别，牢记形状铁律 `[N, D] @ [D, M] -> [N, M]`（中间维度 `D` 必须相等）。
验收：纸上手算 `2×3 @ 3×2` 与 NumPy `@` 完全一致，熟练运用 `[N, D] @ [D, M] -> [N, M]` 形状核对规则并分清 `*` 与 `@`。
资料：scu-dl-plan/latest/pages/master-plan.md#stage-2-winter, scu-dl-plan/latest/pages/blocks-checklist.md#stage-1-blocks
- 每日闪卡学习与抽背 | 5 | 闪卡
- 观看李沐 05 线性代数 p1 并读完 D2L 1.3 至乘积小节 | 15 | 资料
- 纸上手算 2×3 乘 3×2 并编写 Z = X @ W + b 批量形状与 * vs @ 辨析脚本 | 22 | 编码
- 闭卷快推多组矩阵乘法与转置组合后的输出形状 | 8 | 验收

### Day 14 · 期末前抢跑收官：AI 5 题闭卷小测 + Colab 同步 + 备考暂停封存
任务标识：B0-pre-exam-gate
把本周抢跑完的 `B1-01（NumPy 与广播）` 与 `B1-02（够用的线性代数）` 彻底焊牢后安心进期末备考：① 按总纲第五部分「每周一次 AI 出题」模板，限定范围「Python 类 + NumPy 按轴求和与 keepdims 广播 + 矩阵乘法形状 `[N, D] @ [D, M]`」，闭卷做 5 道题（2 道概念题、2 道手算形状或广播结果、1 道读代码找维度 bug），交卷批改后把错题录入闪卡；② 将本周练习 `git push` 到远程，并在 Colab 中 `git pull` 运行一次确认云端环境同步；③ 在 `README.md` 第六节写下期末前 3 行停手断点记录（最后跑通的脚本、最易混的广播/形状点、考完回来直接从 Day 15 偏导数 `B1-03` 接回），随后在 Flstudy 路线页点击「暂停学习」，进入期末备考留白段，全力冲刺高数、C++、英语期末考！
验收：5 道 AI 闭卷小测完成且错题已入闪卡，本周代码 push 并在 Colab 拉取跑通，`README.md` 期末前停手断点已更新，工作台已切入「暂停学习」。
里程碑：期末前抢跑收官 · Python + NumPy 广播 + 线性代数全部就绪（请点击「暂停学习」全力备考期末）
资料：scu-dl-plan/latest/pages/master-plan.md#pre-tag-gates, scu-dl-plan/latest/pages/blocks-checklist.md#break-checkpoints, scu-dl-plan/latest/pages/daily-split-map.md#stage-1-split-table
- 每日闪卡学习与抽背 | 5 | 闪卡
- 完成 NumPy 广播与矩阵形状 5 道 AI 闭卷小测并将错题录入闪卡 | 25 | 验收
- 推送本周代码并在 Colab git pull 运行一次验证 | 10 | 编码
- 更新 README 期末前停手三行断点记录并点击暂停学习 | 10 | 验收

## 阶段 1 · 寒假上段 v0.1-numpy-mlp（DDL 2027-02-02）

### Day 15 · 考后闭卷接回手感 + 从一元导数推广到偏导数与梯度数组
任务标识：B1-03a
最后一门期末考完恢复学习：先把 `AGENT.md` 第 5 条正式切到「寒假上段 · v0.1（自己完成梯度推导、NumPy 前向与反向、数值核对、训练循环；AI 可讲概念并出题，检查写完的推导只指出第一处错误位置）」。① 考后 15 分钟闭卷热身：不看旧代码手写一段包含「`3×3` 矩阵 `keepdims=True` 行减均值 + `[4, 3] @ [3, 2] + [1, 2]` 批量线性层形状断言」的小脚本，迅速接回考前学好的 NumPy 与线代手感；② 把高数已学的一元导数推广到多元：偏导数就是把其余变量看作常数后求一元导数，梯度就是把各个偏导数排成和参数同形状的数组。【视频】观看宋浩《高等数学》p76 偏导数（https://www.bilibili.com/video/av113229984501716?p=76，35 分钟）与李沐 06 矩阵计算 p1（https://www.bilibili.com/video/BV1eZ4y1w7PY?p=1，13 分钟，从偏导数过渡到向量和矩阵的导数）。【文字】阅读《动手学深度学习》1.4 微积分中的导数、偏导数与梯度小节（https://zh.d2l.ai/chapter_preliminaries/calculus.html），在纸上手算二元函数偏导并用 NumPy 构造同形状梯度数组。
验收：考后闭卷热身脚本一次跑通，能用大白话讲清偏导数与梯度的定义，牢记「损失对任意参数的梯度必须与该参数同形状」。
资料：scu-dl-plan/latest/pages/master-plan.md#stage-2-winter, scu-dl-plan/latest/pages/master-plan.md#ai-stage-division, scu-dl-plan/latest/pages/daily-split-map.md#stage-1-split-table
- 每日闪卡抽背 | 10 | 闪卡
- 闭卷手写 keepdims 行减均值与批量矩阵乘法热身脚本并更新 AGENT.md | 15 | 编码
- 观看宋浩 p76 偏导数与李沐 06 矩阵计算 p1 并读 D2L 1.4 偏导与梯度 | 40 | 资料
- 纸上手算偏导数并用 NumPy 验证梯度数组形状与微小步长下降 | 10 | 编码

### Day 16 · 多路径链式法则、批次偏置求和与反传前 AI 小测
任务标识：B1-03b
多元链式法则只多一条：一个量经过几条路径影响损失，就把各条路径的导数相加；偏置 `b` 被一批样本共用，梯度要沿批次求和，用的正是这条规则。【文字】阅读《动手学深度学习》1.4 链式法则小节（https://zh.d2l.ai/chapter_preliminaries/calculus.html；想看多元复合函数求导完整推导可选看宋浩 p79 https://www.bilibili.com/video/av113229984501716?p=79）。① 在纸上画出「2 个样本共用 1 个偏置 `b`」的计算图，标出两条路径导数如何相加，并写几行 NumPy 代码与 `axis=0` 求和核对；② 执行总纲第五部分「每周一次 AI 出题」：就「偏导数、同形状梯度与多路径链式法则求和」闭卷完成 5 道题，交卷批改后把错题做成闪卡。（提示：完成今天后，可按春节前剩余整块天数用「路线 → 预览路线修订」把后面 Day 17–20 的 B1-04~07 继续拆细到天。）
验收：能画出双样本共用偏置计算图并对应到 NumPy 求和轴，完成 5 道闭卷小测并将错题录入闪卡。
资料：scu-dl-plan/latest/pages/master-plan.md#stage-2-winter, scu-dl-plan/latest/pages/master-plan.md#pre-tag-gates, scu-dl-plan/latest/pages/daily-split-map.md#remaining-blocks-map
- 每日闪卡抽背 | 10 | 闪卡
- 阅读 D2L 1.4 链式法则并在纸上画出双样本共用偏置计算图 | 20 | 资料
- 写 NumPy 小脚本核对多路径偏置梯度沿 batch 轴求和 | 20 | 编码
- 完成微积分与链式法则 AI 5 题闭卷小测并将错题录入闪卡 | 30 | 验收

### Day 17 · 固定数据划分与纯 NumPy 两层网络前向传播
任务标识：B1-04
【视频】3Blue1Brown 神经网络的结构（https://www.bilibili.com/video/BV1bx411M7Zx）、梯度下降法（https://www.bilibili.com/video/BV1Ux411j7ri）、李沐 09 Softmax 回归 p1–2（https://www.bilibili.com/video/BV1K64y1Q7wu?p=1，17 分钟）。【文字】《动手学深度学习》softmax 回归（https://zh.d2l.ai/chapter_linear-classification/softmax-regression.html）。借 `torchvision.datasets.CIFAR10` 下载数据取出 `.data`（形状 `[50000, 32, 32, 3]` 的 uint8 数组）和 `.targets`，之后全部用 NumPy。按总纲第三部分用 `seed=42` 固定留出 5,000 张验证、45,000 张训练，保存划分索引到 `data/split_seed42.npy`（此后全程沿用）。输入先缩放到 `[0, 1]` 并减去训练集均值，展平成 3,072 个数，实现 `X -> 线性层 -> ReLU -> 线性层 -> 10 类分数` 与 softmax 交叉熵损失（softmax 先让每行减去该行最大值防指数溢出，复用 `keepdims=True`）。
验收：`data/split_seed42.npy` 已生成入库，纯 NumPy 前向传播无报错且随机小权重下初始交叉熵损失稳定在 `ln(10) ≈ 2.30` 左右。
资料：scu-dl-plan/latest/pages/master-plan.md#stage-2-winter, scu-dl-plan/latest/pages/master-plan.md#data-baselines-metrics, scu-dl-plan/latest/pages/blocks-checklist.md#stage-1-blocks
- 每日闪卡抽背 | 10 | 闪卡
- 观看 3B1B 神经网络/梯度下降与李沐 Softmax 回归视频并读 D2L | 45 | 资料
- 生成 data/split_seed42.npy 并实现纯 NumPy 两层前向传播与防溢出 Softmax 交叉熵 | 80 | 编码
- 核对各层张量形状与初始损失 ln(10) ≈ 2.30 | 15 | 验收

### Day 18 · 反向传播三级台阶推导与编码实现
任务标识：B1-05
【视频】3Blue1Brown 反向传播 p1–2（https://www.bilibili.com/video/BV16x411V7Qg?p=1，24 分钟）、李沐 10 多层感知机 p2（https://www.bilibili.com/video/BV1hh411U7gn?p=2，23 分钟）。【文字】CS231n 线性层反向传播讲义（http://cs231n.stanford.edu/handouts/linear-backprop.pdf）、《动手学深度学习》反向传播（https://zh.d2l.ai/chapter_multilayer-perceptrons/backprop.html）。没学过矩阵求导也不硬啃矩阵微积分，严格分三级台阶放大推导：① 1 个样本、1 个输出的标量情形；② 1 个样本的向量形式；③ 推广到一批样本的 `Z = XW + b`（可先对 `W` 的某一个元素写偏导数，看清规律后写成矩阵式）。每一步用「损失对参数的梯度必须与该参数同形状」核对 `dW2, db2, dW1, db1`，写入 `models/numpy_mlp.py`。
验收：纸上完成三级台阶手推并在 `models/numpy_mlp.py` 跑通反向传播，`dW2, db2, dW1, db1` 形状与对应参数严丝合缝。
资料：scu-dl-plan/latest/pages/master-plan.md#stage-2-winter, scu-dl-plan/latest/pages/blocks-checklist.md#stage-1-blocks
- 每日闪卡抽背 | 10 | 闪卡
- 观看反向传播视频并精读 CS231n 线性层反传讲义 | 55 | 资料
- 按标量→单样本向量→批次矩阵三级台阶手推并实现 models/numpy_mlp.py 反传 | 100 | 编码
- 断言检查全部梯度形状与参数完全一致 | 15 | 验收

### Day 19 · float64 数值梯度核对与 CIFAR-10 完整训练
任务标识：B1-06
在 `float64` 精度下抽查 1 个权重和 1 个偏置，分别增加和减小微小量 `eps`，用 `(L(theta + eps) - L(theta - eps)) / (2 * eps)` 估出数值斜率，与手推解析梯度比较相对误差。确认无误后在固定划分的 CIFAR-10 上训练两层网络，记录训练损失下降趋势和验证集准确率（两层网络验证准确率一般在 45%–50% 左右，远低于此先查梯度和学习率）。
验收：`float64` 数值梯度核对（含权重与偏置抽查）相对误差在 `1e-6` 以下，验证集准确率达到 45%–50% 左右并保存实验记录。
资料：scu-dl-plan/latest/pages/master-plan.md#stage-2-winter, scu-dl-plan/latest/pages/blocks-checklist.md#stage-1-blocks
- 每日闪卡抽背 | 10 | 闪卡
- 编写 float64 中心差分数值梯度核对并排查至相对误差小于 1e-6 | 60 | 编码
- 在 CIFAR-10 固定划分上训练两层网络并记录损失趋势与验证准确率 | 65 | 编码
- 核对验证准确率达标（45%-50%）并保存结果到 README | 15 | 验收

### Day 20 · v0.1 双门禁验收与春节前断点封存
任务标识：B1-07
严格执行总纲第五部分打标签前的两项检验（两件都过才打标签，没过隔天再试，讲不顺的地方做成闪卡）：① 闭卷重写：不看代码、不开 AI，闭卷重写两层网络的前向、反向和数值核对（参考时限约 60 分钟，超时如实记下用时，相对误差 `< 1e-6`）；② 5 分钟口述：对着空白页或录屏，讲清从损失推到第一层权重梯度的每一步及每一步形状。通过后在 `README.md` 写下春节前 3 行断点记录（最后一次怎么运行、看到了什么、回来先查什么），打标签 `git tag v0.1-numpy-mlp` 并推送。随后若进入春节留白段 2（2 月 3–13 日），在 Flstudy 点击「暂停学习」安心过年。
验收：闭卷重写相对误差 `< 1e-6`，5 分钟口述通关，README 三行春节断点与 `v0.1-numpy-mlp` 标签已提交。
里程碑：v0.1-numpy-mlp · 手推反向传播与数值梯度核对闭环（春节留白段 2 月 3–13 日请点击「暂停学习」）
面试：5分钟闭卷口述：从交叉熵损失推到第一层权重梯度的每一步公式与张量形状
资料：scu-dl-plan/latest/pages/master-plan.md#pre-tag-gates, scu-dl-plan/latest/pages/master-plan.md#how-to-remember, scu-dl-plan/latest/pages/blocks-checklist.md#break-checkpoints
- 每日闪卡抽背 | 10 | 闪卡
- 闭卷重写两层网络前向、反向与数值核对（相对误差 < 1e-6） | 60 | 编码
- 5分钟空白页口述梯度推导与形状并登记面试记录、卡壳点入闪卡 | 25 | 验收
- 写入 README 春节前 3 行断点记录并打标签 v0.1-numpy-mlp | 25 | 验收

## 阶段 2 · 寒假下段 v0.2-torch-cnn（DDL 2027-02-24）

### Day 21 · 春节后接回手感 + Python 类重写两层网络
任务标识：B2-01
春节后恢复学习，先把 `CLAUDE.md` 第 5 条更新为「寒假下段 · v0.2（自己完成 Python 类、数据模块、训练与验证循环、小 CNN；AI 仅像查文档一样解释 PyTorch 接口并给与任务无关 ≤3 行示例，看报错指出下一处该查的地方）」。① 长假接回：先凭记忆在纸上写出两层网络每一步的形状，再运行 `v0.1` 对照春节前 3 行记录；② 【视频】黑马 Python 教程 p116 封装（https://www.bilibili.com/video/BV1qW4y1a7fU?p=116）与 p118 继承（https://www.bilibili.com/video/BV1qW4y1a7fU?p=118，共 40 分钟）；【文字】Python 官方教程中文版第 9 章类（https://docs.python.org/zh-cn/3/tutorial/classes.html）；③ 把 `v0.1` 的线性层和 ReLU 改写成 Python 类，各带 `forward` 和 `backward` 方法，前向时把反向要用的输入存在 `self` 上。
验收：凭记忆默写 `v0.1` 形状无误，类版本两层网络独立跑通并复现 `v0.1` 行为。
资料：scu-dl-plan/latest/pages/master-plan.md#stage-2-winter, scu-dl-plan/latest/pages/master-plan.md#ai-stage-division, scu-dl-plan/latest/pages/blocks-checklist.md#stage-2-blocks
- 每日闪卡抽背 | 10 | 闪卡
- 凭记忆默写 v0.1 全链路形状、重跑 v0.1 并更新 CLAUDE.md 第 5 条 | 20 | 验收
- 观看黑马 p116 封装、p118 继承并精读官方教程第 9 章类 | 40 | 资料
- 将线性层与 ReLU 改写为带 forward/backward 与 self 缓存的 Python 类并验证 | 75 | 编码

### Day 22 · PyTorch nn.Module 换框架数值对齐实验
任务标识：B2-02
换框架是最容易卡住的一步。【视频】小土堆 p16 `nn.Module` 的使用（https://www.bilibili.com/video/BV1hE411t7RN?p=16，16 分钟）、刘二大人《PyTorch 深度学习实践》p4 反向传播（https://www.bilibili.com/video/BV1Y7411d7Ys?p=4，47 分钟，同一计算图先手算再交 autograd；注意课里用 `.data` 更新权重是旧写法，自己的代码必须用 `torch.no_grad()`）。【文字】PyTorch Learn the Basics 选读 Tensors、Build the Neural Network、Autograd、Optimization（https://docs.pytorch.org/tutorials/beginner/basics/intro.html）。继承 `nn.Module`（`__init__` 先调 `super().__init__()`）表达同一个两层网络，把相同的输入、权重和损失求平均方式交给 NumPy 与 PyTorch 两种实现：若输出不同，先查 `nn.Linear` 权重转置（形状为 `[输出维度, 输入维度]`）和偏置广播；若输出相同而梯度相差批大小，先查求和与求平均。
验收：PyTorch 版与 NumPy 版两层网络在相同输入与权重下的前向输出及抽查权重梯度完全一致。
资料：scu-dl-plan/latest/pages/master-plan.md#stage-2-winter, scu-dl-plan/latest/pages/blocks-checklist.md#stage-2-blocks
- 每日闪卡抽背 | 10 | 闪卡
- 观看小土堆 p16、刘二大人 p4 并选读 PyTorch Basics 教程 | 65 | 资料
- 编写 nn.Module 两层网络并与 NumPy 版逐项对齐前向输出和权重梯度 | 60 | 编码
- 总结 nn.Linear 权重转置与 loss 求平均对齐要点 | 15 | 验收

### Day 23 · 防验证集增强泄漏的 CIFAR-10 数据模块
任务标识：B2-03
【视频】小土堆 p14 `torchvision` 数据集（https://www.bilibili.com/video/BV1hE411t7RN?p=14）与 p15 `DataLoader`（https://www.bilibili.com/video/BV1hE411t7RN?p=15）。【文字】PyTorch Basics 的 Datasets & DataLoaders 小节与总纲第三部分《数据、对照与指标》。编写 `data/cifar_datamodule.py`：读取 `v0.1` 保存的 `data/split_seed42.npy`（45,000 训练 / 5,000 验证），建立两个独立的 `CIFAR10` 数据集实例（一个带随机裁剪/翻转增强开关供训练，一个严格不带随机增强供验证），再用同一份索引分别取出训练子集与验证子集（严禁对带增强的数据集直接 `random_split` 导致验证集被随机增强污染），测试集 10,000 张封存留到 `v1.0` 最后统一评估。
验收：`data/cifar_datamodule.py` 按批稳定输出 `[B, 3, 32, 32]` 与标签，反复抽检同一验证样本确认绝对无随机增强变化。
资料：scu-dl-plan/latest/pages/master-plan.md#data-baselines-metrics, scu-dl-plan/latest/pages/master-plan.md#repo-and-repro, scu-dl-plan/latest/pages/blocks-checklist.md#stage-2-blocks
- 每日闪卡抽背 | 10 | 闪卡
- 观看小土堆 p14-15 并核对总纲统一标尺防泄漏要求 | 35 | 资料
- 编写 data/cifar_datamodule.py 双实例索引切分与增强开关 | 60 | 编码
- 编写断言检查验证集多次读取像素完全一致（零增强泄漏） | 15 | 验收

### Day 24 · 通用可配置训练器 + 小 CNN 固定小批过拟合测试
任务标识：B2-04
【视频】李沐 19 卷积层 p1–2（https://www.bilibili.com/video/BV1L64y1m7Nh?p=1，26 分钟）、小土堆 p27–32 完整的训练与验证套路（https://www.bilibili.com/video/BV1hE411t7RN?p=27，注意小土堆每轮直接在测试集评估，你的版本必须改用固定验证集！）。【文字】《动手学深度学习》图像卷积（https://zh.d2l.ai/chapter_convolutional-neural-networks/conv-layer.html）。自己手写：① `engine/trainer.py`（串起清梯度、前向算损失、反向求导、更新参数、最佳权重保存与计时；验证时同时使用 `model.eval()` 和 `torch.no_grad()`；优化器与学习率调度做成可配置以便春季 ViT 切 AdamW）；② `train.py`（用 `argparse` 接收模型、种子、增强开关等配置）；③ `models/small_cnn.py`（2–3 层卷积 + 全连接层）。按总纲排错原则：先关掉随机增强，让小 CNN 反复学习固定的几十张图，确认能快速记住（过拟合）后再进全量训练。
验收：`engine/trainer.py`、`train.py` 与 `models/small_cnn.py` 跑通，关增强后在固定几十张图上训练集准确率能迅速逼近 100%。
资料：scu-dl-plan/latest/pages/master-plan.md#stage-2-winter, scu-dl-plan/latest/pages/master-plan.md#repo-and-repro, scu-dl-plan/latest/pages/blocks-checklist.md#stage-2-blocks
- 每日闪卡抽背 | 10 | 闪卡
- 观看李沐卷积层 p1-2、小土堆 p27-32 并阅读 D2L 图像卷积 | 85 | 资料
- 独立编写 engine/trainer.py、train.py 与 models/small_cnn.py | 80 | 编码
- 关闭增强跑通固定几十张图的小批过拟合自检 | 15 | 验收

### Day 25 · 小 CNN 完整训练与 v0.2 双门禁验收
任务标识：B2-05
在 Colab 上用完整 45,000 张训练集跑通小 CNN 训练与 5,000 张验证集评估，记录 GPU 型号、PyTorch/torchvision/numpy 版本（写入 `requirements.txt`）、超参数、训练/验证曲线与复现命令到 `README.md`（若返校时训练流程还不稳，按总纲保底原则先用春季时间修稳，后续顺延）。完成打标签前双门禁：① 闭卷重写训练循环和验证循环（参考约 30 分钟）；② 5 分钟口述每一行做什么，以及 `model.eval()` 和 `torch.no_grad()` 各管什么（同时自检对应种子闪卡）。通过后打标签 `git tag v0.2-torch-cnn`。
验收：Colab 完整曲线与复现命令入库，闭卷重写与 5 分钟口述双门禁通过，`v0.2-torch-cnn` 标签已推送。
里程碑：v0.2-torch-cnn · 春季通用 PyTorch 训练底座与小 CNN 闭环
面试：5分钟闭卷口述：逐行解释训练与验证循环，讲清 model.eval() 与 torch.no_grad() 各管什么
资料：scu-dl-plan/latest/pages/master-plan.md#pre-tag-gates, scu-dl-plan/latest/pages/master-plan.md#repo-and-repro, scu-dl-plan/latest/pages/blocks-checklist.md#stage-2-blocks
- 每日闪卡抽背 | 10 | 闪卡
- 在 Colab 跑完小 CNN 全量训练并整理曲线、复现命令与 requirements.txt | 50 | 编码
- 闭卷重写训练循环和验证循环 | 30 | 编码
- 5分钟口述双门禁登记并打标签 v0.2-torch-cnn | 30 | 验收

## 阶段 3 · 春季第 1–2 周 v0.3-resnet18（★ 联系川大导师节点）

### Day 26 · 手写适配 32×32 小图像的 ResNet-18
任务标识：B3-01
进入春季阶段，先把 `CLAUDE.md` 第 5 条更新为「春季 · v0.3–v0.4（自己完成 BasicBlock、注意力与编码器块、训练配置选择；AI 可讨论论文和设计取舍，写完并测过之后审阅代码只指出问题位置）」。【视频】李沐 29 残差网络 p1–2（https://www.bilibili.com/video/BV1bV41177ap?p=1，24 分钟）、28 批量归一化 p1（https://www.bilibili.com/video/BV1X44y1r77r?p=1，18 分钟）、可选 ResNet 论文逐段精读（https://www.bilibili.com/video/BV1P3411y7nn，54 分钟）。【文字】《动手学深度学习》残差网络（https://zh.d2l.ai/chapter_convolutional-modern/resnet.html）。先在纸上画出一次 `F(x) + x`，特别留意通道数或空间分辨率改变时捷径分支怎样用 `1×1` 卷积与主分支对齐；在 `models/resnet_cifar.py` 中用 `nn.Module` 手写 `BasicBlock` 与适配 32×32 的 ResNet-18（首层改用 `3×3, stride=1` 卷积，略去开头大步长卷积与最大池化）；先关增强做固定几十张图过拟合检查。
验收：`models/resnet_cifar.py` 通过固定几十张图过拟合测试，主分支与捷径分支形状在所有 stage 切换处严格对齐。
资料：scu-dl-plan/latest/pages/master-plan.md#stage-3-spring, scu-dl-plan/latest/pages/master-plan.md#ai-stage-division, scu-dl-plan/latest/pages/blocks-checklist.md#stage-3-blocks
- 每日闪卡抽背 | 10 | 闪卡
- 观看残差网络与 BatchNorm 视频、读 D2L 并手画 F(x)+x 捷径对齐图 | 50 | 资料
- 在 models/resnet_cifar.py 中手写 BasicBlock 与 CIFAR 版 ResNet-18 | 100 | 编码
- 跑通固定几十张图过拟合自检并更新 CLAUDE.md 第 5 条 | 20 | 验收

### Day 27 · ResNet-18 完整训练、曲线解读与复现固化
任务标识：B3-02
【文字】阅读《动手学深度学习》现代卷积神经网络训练方案（https://zh.d2l.ai/chapter_convolutional-modern/training-recipes.html）。数据模块和训练循环直接沿用 `v0.2`，配置带动量的 SGD、余弦学习率调度以及随机裁剪、水平翻转增强；先从当前 Colab GPU 实测单轮耗时估算完整训练时长，训练足够轮数直至收敛（CIFAR-10 验证准确率通常在 93%–95%，若差得多先回到固定小批图片排查）。在 `README.md` 留下一条完整可复现命令、验证曲线图以及自己对曲线（收敛速度、训练/验证差距）的文字解释。
验收：ResNet-18 验证准确率达到 93%–95%，README 已记录单轮耗时、GPU 型号、曲线、个人解读与一键复现命令。
资料：scu-dl-plan/latest/pages/master-plan.md#stage-3-spring, scu-dl-plan/latest/pages/master-plan.md#repo-and-repro, scu-dl-plan/latest/pages/blocks-checklist.md#stage-3-blocks
- 每日闪卡抽背 | 10 | 闪卡
- 阅读现代 CNN 训练方案并配置带动量 SGD + 余弦退火 + 随机裁剪翻转 | 30 | 资料
- 在 Colab 实测单轮耗时并跑完 ResNet-18 全量训练 | 90 | 编码
- 保存曲线、撰写曲线文字解释并固化复现命令到 README | 20 | 验收

### Day 28 · v0.3 双门禁验收 + 起草川大导师组会旁听邮件
任务标识：B3-03
完成 `v0.3` 打标签前双门禁：① 闭卷重写 `BasicBlock`，含通道或分辨率改变时的捷径分支（参考约 20 分钟）；② 5 分钟口述捷径分支什么时候需要 `1×1` 卷积，以及本次训练/验证曲线说明了什么。通过后打标签 `git tag v0.3-resnet18`。随后打开知识库总纲第六部分《开学后怎样用这个项目联系导师》，从川大人工智能学院四大主题导师主页名录中选 1–2 位确实感兴趣的老师，认真读一篇老师近期工作，带着一张自己的 ResNet 实验图和一个具体问题，起草一封约 300 字的组会旁听申请邮件（写明学院年级与背景、一两句说清读过哪项工作、贴仓库与已完成结果、提出旁听一次组会或推荐入门论文等容易回应的请求）。
验收：`BasicBlock` 闭卷重写与 5 分钟口述通过，`v0.3-resnet18` 标签已打，约 300 字川大导师旁听申请邮件草稿已完成。
里程碑：v0.3-resnet18 · 达成 93%–95% 基线并解锁川大 AI 学院导师旁听组会申请节点
面试：5分钟闭卷口述：BasicBlock 捷径分支何时需要 1×1 卷积，以及 ResNet 训练与验证曲线说明了什么
资料：scu-dl-plan/latest/pages/master-plan.md#pre-tag-gates, scu-dl-plan/latest/pages/master-plan.md#contact-advisors, scu-dl-plan/latest/pages/blocks-checklist.md#stage-3-blocks
- 每日闪卡抽背 | 10 | 闪卡
- 闭卷重写 BasicBlock（含通道与分辨率变化 1×1 捷径分支） | 25 | 编码
- 5分钟口述双门禁登记并打标签 v0.3-resnet18 | 25 | 验收
- 查阅川大 AI 学院导师名录、精读 1 篇近期工作并起草 300 字旁听邮件 | 90 | 资料

## 阶段 4 · 春季第 3–6 周 v0.4-mini-vit（起始配置 patch=4, dim=128, heads=4, layers=6）

### Day 29 · ViT 论文精读与 Patch=4 / Patch=8 张量形状全推演
任务标识：B4-01
【视频】3Blue1Brown 直观解释注意力机制（https://www.bilibili.com/video/BV1TZ421j7Ke）、李沐 67 自注意力 p1（https://www.bilibili.com/video/BV19o4y1m7mo?p=1，28 分钟）、68 Transformer p1（https://www.bilibili.com/video/BV1Kq4y1H7FL?p=1，21 分钟）、ViT 论文逐段精读（https://www.bilibili.com/video/BV15P4y137jb，72 分钟，配合论文第 3 节看）。【文字】ViT 原论文第 3 节与图 1（https://arxiv.org/pdf/2010.11929）。先在纸上画出起始配置（批大小 `B`、Patch 边长 4、嵌入维度 128、4 个头、6 层、前馈层宽 512）下一张 `32×32` 图像从 `[B, 3, 32, 32]` 变成词元序列直到分类头 `[B, 10]` 的每一步张量形状；再把 Patch 改成 8，只重算会变的维度（序列长度从 65 变为 17），与知识库第三部分《Mini-ViT 张量形状速查》逐行核对。
验收：纸上独立推演的 `Patch=4` 与 `Patch=8` 全链路张量形状与总纲速查表 100% 一致。
资料：scu-dl-plan/latest/pages/master-plan.md#stage-3-spring, scu-dl-plan/latest/pages/master-plan.md#mini-vit-shapes, scu-dl-plan/latest/pages/blocks-checklist.md#stage-4-blocks
- 每日闪卡抽背 | 10 | 闪卡
- 观看 3B1B 注意力、李沐自注意力/Transformer 与 ViT 论文精读并读原论文第 3 节 | 120 | 资料
- 纸上手推 Patch=4 与 Patch=8 从输入到分类头全部张量形状并对表自检 | 40 | 验收
- 将拆头维度与注意力矩阵序列长度平方关系整理入闪卡 | 10 | 验收

### Day 30 · 手写切块投影（Patch Embedding）与位置/CLS 嵌入
任务标识：B4-02
【文字】《动手学深度学习》视觉 Transformer（https://zh.d2l.ai/chapter_transformers/vision-transformer.html），模块细节需要时对照 ViT 原论文。用 PyTorch 基础卷积/线性层自己实现：① 切块与序列化：从 `[B, 3, 32, 32]` 用核与步幅均为 4 的卷积投影，展平空间维并转置得到 `[B, 64, 128]`（同时支持传入 `patch_size=8` 时自动得到 `[B, 16, 128]`）；② 在序列开头拼接可学习的 `[CLS]` 分类词元，加上可学习的位置嵌入，得到 `[B, 65, 128]`。编写形状与梯度回传单元测试。
验收：随机输入 `[B, 3, 32, 32]` 经切块、拼接 `[CLS]` 与位置嵌入后稳定输出 `[B, 65, 128]`（`patch=8` 时为 `[B, 17, 128]`），反向求导无报错。
资料：scu-dl-plan/latest/pages/master-plan.md#mini-vit-shapes, scu-dl-plan/latest/pages/blocks-checklist.md#stage-4-blocks
- 每日闪卡抽背 | 10 | 闪卡
- 阅读 D2L 视觉 Transformer 切块投影与位置嵌入实现原理 | 35 | 资料
- 手写 PatchEmbedding、[CLS] 词元拼接与可学习位置嵌入模块 | 85 | 编码
- 编写 Patch=4 与 Patch=8 输出形状及梯度回传单测 | 20 | 验收

### Day 31 · 手写多头自注意力（Multi-Head Self-Attention）
任务标识：B4-03
【文字】《动手学深度学习》多头注意力（https://zh.d2l.ai/chapter_attention/multihead-attention.html）。注意力里只有矩阵乘法、转置和 softmax，寒假补的线性代数完全够用。禁用 `nn.MultiheadAttention` 黑盒，只用 `nn.Linear` 等基础模块手写：① 线性投影得到 Q、K、V，拆成 4 个头（每头分到 32 维，形状各为 `[B, 4, 65, 32]`）；② 计算缩放点积 `Q @ K^T / sqrt(32)` 得到 `[B, 4, 65, 65]`，明确在最后一维对各键（Key）做 softmax（同时预留保存/返回注意力权重的开关，方便后续选做热力图）；③ 权重乘 V 后将 4 个头拼回 `[B, 65, 128]` 并做输出线性投影。
验收：单测输入 `[B, 65, 128]` 输出 `[B, 65, 128]`，注意力权重形状 `[B, 4, 65, 65]` 且最后一维求和严格为 1，前向与反向均无报错。
资料：scu-dl-plan/latest/pages/master-plan.md#mini-vit-shapes, scu-dl-plan/latest/pages/master-plan.md#stage-3-spring, scu-dl-plan/latest/pages/blocks-checklist.md#stage-4-blocks
- 每日闪卡抽背 | 10 | 闪卡
- 阅读 D2L 多头注意力并复核 transpose/reshape 拆头拼回顺序 | 40 | 资料
- 用基础 nn.Linear 手写 MultiHeadSelfAttention（预留注意力权重读取） | 110 | 编码
- 单测验证输出形状、softmax 归一化轴与梯度流通 | 20 | 验收

### Day 32 · Pre-LN 编码器块拼装与完整 Mini-ViT 小批过拟合
任务标识：B4-04
【文字】《动手学深度学习》Transformer 块（https://zh.d2l.ai/chapter_transformers/transformer-block.html），对照 ViT 原论文模块顺序：拼装 6 层 Pre-LN 编码器块（先经 `LayerNorm` 和多头自注意力再加残差，再经 `LayerNorm` 和宽 512 的前馈网络再加残差，全程保持 `[B, 65, 128]`），最后取最终 `[CLS]` 词元表示经 `LayerNorm` 与线性分类头输出 `[B, 10]`，完整写入 `models/mini_vit.py` 并接入 `train.py`。关掉随机数据增强，在固定几十张 CIFAR-10 图片上运行过拟合自检。
验收：`models/mini_vit.py` 成功跑通固定几十张图的小批过拟合（若学不动先查 softmax 维度、`[CLS]` 索引与残差连接），各层参数均有非零梯度。
资料：scu-dl-plan/latest/pages/master-plan.md#stage-3-spring, scu-dl-plan/latest/pages/master-plan.md#mini-vit-shapes, scu-dl-plan/latest/pages/blocks-checklist.md#stage-4-blocks
- 每日闪卡抽背 | 10 | 闪卡
- 阅读 D2L Transformer 块并对照原论文核对 Pre-LN 残差顺序 | 30 | 资料
- 实现 EncoderBlock 与完整 MiniViT 写入 models/mini_vit.py 并接入 train.py | 110 | 编码
- 关掉增强跑通固定几十张图的小批过拟合检查 | 30 | 验收

### Day 33 · AdamW+Warmup 完整训练与 v0.4 双门禁验收
任务标识：B4-05
沿用同一份 `split_seed42.npy` 数据划分和 `trainer.py` 训练循环，但将优化器切换为 **AdamW**，学习率采用「先线性预热（Warmup）几轮再按余弦下降」，训练轮数通常比 ResNet 更多（切记：照搬 ResNet 的 SGD 设置是小 ViT 学不动的最常见原因！若换配方仍学不动，再核对 softmax 沿哪一维、分类头取的是哪个词元，并回到固定小批图片检查）。从零训练的小 ViT 在 CIFAR-10 上明显不如 ResNet，常见验证准确率在 80% 上下。收敛后完成 `v0.4` 打标签前双门禁：① 闭卷重写多头自注意力（含拆头和拼回的形状变换，参考约 30 分钟）；② 5 分钟口述一张图从 `[B, 3, 32, 32]` 到 `[B, 10]` 每一步的形状。通过后打标签 `git tag v0.4-mini-vit`（若春季第 2–3 周尚未发导师邮件，也可带着阶段性进展联系导师）。
验收：Mini-ViT 验证准确率收敛至 80% 上下，实际超参与曲线已记录，MSA 闭卷重写与全链路形状 5 分钟口述通过，已打标签 `v0.4-mini-vit`。
里程碑：v0.4-mini-vit · 从零手写视觉 Transformer 收敛与张量流全通关
面试：5分钟闭卷口述：一张图像从 [B, 3, 32, 32] 到 [B, 10] 经过 Mini-ViT 每一步的运算与张量形状
资料：scu-dl-plan/latest/pages/master-plan.md#stage-3-spring, scu-dl-plan/latest/pages/master-plan.md#pre-tag-gates, scu-dl-plan/latest/pages/blocks-checklist.md#stage-4-blocks
- 每日闪卡抽背 | 10 | 闪卡
- 配置 AdamW + Warmup + 余弦退火并在 Colab 训练 Mini-ViT 至收敛 | 120 | 编码
- 闭卷重写多头自注意力（含拆头和拼回形状变换） | 35 | 编码
- 5分钟口述全链路形状双门禁登记并打标签 v0.4-mini-vit | 45 | 验收

## 阶段 5 · 春季第 7–10 周 v1.0-lab-ready（DDL 2027-05-08）

### Day 34 · 同卡同会话公平基准补测与训练/验证差距对齐
任务标识：B5-01
进入 `v1.0` 结项阶段，更新 `CLAUDE.md` 第 5 条为「春季 · v1.0（自己完成实验设计、结论、报告正文、给导师的邮件；AI 可写画图和日志外围代码、改语病和图注、对写好的结论挑漏洞——所有 AI 外围代码必须逐行读懂并在上方注释 `# AI 辅助`，且此前自己已写过一次）」。按总纲第三部分《主比较》要求：① 复用 ResNet-18 与 Mini-ViT 两份基线，汇总训练配置、验证准确率和参数量；② 因为两次训练相隔几周分到的 Colab GPU 可能不同，必须在**同一次会话、同一块 GPU、相同批大小**下对两个模型各跑几百步，公平补测单轮耗时和 GPU 峰值显存；③ 比较训练与验证差距时，让两边都切到 `eval()` 评估模式并使用相同的无随机增强预处理，从而严谨区分「训练集也学不好」与「训练集学得好、验证集掉得多」。
验收：主比较表的参数量、验证准确率、无增强训练/验证差距、同卡同批单轮耗时与峰值显存全部按统一口径实测填齐。
资料：scu-dl-plan/latest/pages/master-plan.md#data-baselines-metrics, scu-dl-plan/latest/pages/master-plan.md#ai-stage-division, scu-dl-plan/latest/pages/blocks-checklist.md#stage-5-blocks
- 每日闪卡抽背 | 10 | 闪卡
- 更新 CLAUDE.md 至 v1.0 分工并编写参数量、耗时、峰值显存与无增强差距评测脚本 | 50 | 编码
- 在 Colab 同一次会话同一块 GPU 上完成 ResNet-18 与 Mini-ViT 公平补测 | 70 | 编码
- 核对主比较表全部口径与环境元数据并写入记录 | 20 | 验收

### Day 35 · Mini-ViT 数据增强控制变量对照实验（首轮必做）
任务标识：B5-02
【视频】李沐 36 数据增广 p1（https://www.bilibili.com/video/BV17y4y1g76q?p=1，13 分钟）。【文字】《动手学深度学习》图像增广（https://zh.d2l.ai/chapter_computer-vision/image-augmentation.html）与总纲第三部分《首轮必做》。将「随机裁剪 + 水平翻转」视作一组，严格复用已有 Mini-ViT 配置，保持随机种子、训练轮数、AdamW 优化器和学习率调度完全相同，只补跑一次相反的数据增强开关。给出验证准确率相差多少个百分点、两条曲线从第几轮开始分开，并注明本次种子；若两边相差不到 1 个百分点，换一个新种子两边各补跑一次再下结论（如实记录无提升的图同样是合格科研产出）。
验收：控制变量对照实验跑完（差值 `< 1%` 时已完成第二种子复核），对照曲线、分离轮次与百分点差异已如实记录。
资料：scu-dl-plan/latest/pages/master-plan.md#data-baselines-metrics, scu-dl-plan/latest/pages/master-plan.md#stage-3-spring, scu-dl-plan/latest/pages/blocks-checklist.md#stage-5-blocks
- 每日闪卡抽背 | 10 | 闪卡
- 观看李沐数据增广 p1、读 D2L 图像增广并核对控制变量清单 | 30 | 资料
- 在 Colab 补跑 Mini-ViT 相反增强开关对照实验（差值小于 1 个百分点时换种子复核） | 140 | 编码
- 绘制增强对照曲线并注明分离轮次、差值与随机种子 | 30 | 验收

### Day 36 · 首次统一测测试集 + 可选追问扩展（Patch 8×8 或注意力热力图）
任务标识：B5-03
所有待汇报模型与超参配置基于验证集完全定型后，**首次且统一**在封存至今的 10,000 张 CIFAR-10 测试集上评测最终准确率并落表。若数据或代码暴露了具体问题先解释它；若有余力，从总纲第三部分选做一项追问扩展：① 比较 `4×4` 与 `8×8` 两个 Patch 尺寸（保持嵌入维度、头数、层数和训练设置一致，同卡记录准确率、整轮实测加速比与显存，验证序列长度 `65 -> 17` 的开销变化）；② 编写 `engine/visualize_attn.py`，取最后一层 `[CLS]` 对 64 个图像块的注意力（注明所选头或按头平均），还原为 `8×8` 热力图叠加回原图；或单独改变 AdamW 权重衰减/学习率调度探究正则化。（任何 AI 辅助画图脚本须逐行读懂、顶部标 `# AI 辅助` 并登记 `AI_BOUNDARY.md`。）
验收：所有定型模型的最终测试集准确率统一测完入表，图表与可选扩展附完整配置/种子图注，`AI_BOUNDARY.md` 记录完整无遗漏。
资料：scu-dl-plan/latest/pages/master-plan.md#data-baselines-metrics, scu-dl-plan/latest/pages/master-plan.md#ai-boundary-log, scu-dl-plan/latest/pages/blocks-checklist.md#stage-5-blocks
- 每日闪卡抽背 | 10 | 闪卡
- 对所有定型最佳权重首次且统一运行 CIFAR-10 10k 测试集评估 | 50 | 编码
- 可选追问扩展（Patch 4×4 vs 8×8 对照或 engine/visualize_attn.py 热力图）与图表绘制 | 100 | 编码
- 逐行检查图表代码 # AI 辅助标注并核对 AI_BOUNDARY.md 全程记录 | 20 | 验收

### Day 37 · 实验报告定稿、可复现核验与 v1.0 终审结项
任务标识：B5-04
撰写完整实验报告与最终 `README.md`：① 先基于图表如实写出观察到的差异，再诚实说明**现有单次/当前设置实验还区分不了哪些原因**（例如归纳偏置差异、参数量差异、优化器配方搜索不充分等）；② 按 `AI_BOUNDARY.md` 如实附上报告末尾的 AI 使用说明；③ 在全新目录或 Colab 会话按 `git fetch --tags`、`git switch --detach <tag>` 实测 README 复现命令与 `requirements.txt`。最后完成 `v1.0` 终审双门禁：① 不看报告，闭卷写出主表的每个核心结论；② 5 分钟口述每个结论依据哪张图，以及还有哪些原因区分不了。全部通过后打标签 `git tag v1.0-lab-ready`，项目正式结项！
验收：实验报告与 README 定稿，全新环境按标签复现核验通过，`v1.0` 闭卷写结论与 5 分钟口述双门禁通过，`v1.0-lab-ready` 标签已推送。
里程碑：v1.0-lab-ready · cnn-vs-vit-from-scratch 完整结项（可复现仓库 + 严谨对照报告就绪）
面试：5分钟闭卷口述：汇报主表每个结论对应哪张实验图，并指出当前实验尚无法区分哪些原因
资料：scu-dl-plan/latest/pages/master-plan.md#pre-tag-gates, scu-dl-plan/latest/pages/master-plan.md#repo-and-repro, scu-dl-plan/latest/pages/blocks-checklist.md#stage-5-blocks
- 每日闪卡抽背 | 10 | 闪卡
- 撰写完整实验报告正文、局限性分析与 AI 使用说明 | 130 | 编码
- 按 git switch --detach 流程核验各版本 README 复现命令与 requirements.txt | 50 | 验收
- 完成闭卷写主表结论 + 5分钟口述双门禁并打标签 v1.0-lab-ready | 50 | 验收
