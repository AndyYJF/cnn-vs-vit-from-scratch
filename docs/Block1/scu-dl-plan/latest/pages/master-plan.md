---
title: 四川大学人工智能专业大一 · 深度学习自学与实验计划
source_url: https://local.flstudy.invalid/scu-dl-plan/master-plan
source_lang: zh-CN
lang: zh-CN
translated: false
fetched_at: 2026-12-09T20:10:00+08:00
source_sha256: ed5ec9d5ebda311b3987e5762b7ef9c67acef193d844e3bc9fd87f8db3b70701
tags: [总计划, 原文全本, CIFAR-10, ResNet, Mini-ViT]
---

## 计划导言与核心三问 {#plan-intro}

**周期**　2026 年 12 月 8 日至 2027 年春季第 10 教学周（5 月 2–8 日）　　**项目**　`cnn-vs-vit-from-scratch`

**起点**　C++ 学到面向对象，还不熟练。高数学到广义积分，没学过线性代数和偏导数。会用 Git。Python 能读懂基本语法，还写不出来。

用同一批 CIFAR-10 图像回答三个逐步深入的问题。我算出的梯度对不对？我能否独立训好一个卷积网络？在同一数据划分下，换成自己写的视觉 Transformer，会观察到什么？期末前先把 Python 写起来。寒假补够用的线性代数和偏导数，留下手写反向传播的两层网络和一条跑通的 PyTorch 训练流程。开学后做 ResNet、Mini-ViT 和实验报告。高数、C++、英语期末复习优先。

## 一、时间与里程碑 {#timeline-and-milestones}

| 学习时段 | 时间预算 | 这段时间专注什么 | 留下什么 |
|---|---|---|---|
| 期末前 · 12 月 8–28 日 | 有余力的学习日 30–45 分钟 | 用 Python 重写几道学过的 C++ 题，跑通一次本地到 Colab 的流程 | 一个放着 Python 练习的仓库 |
| 寒假上段 · 最后一门考完至 2 月 2 日 | 有整块时间的日子 2–4 小时 | NumPy，补够用的线性代数和偏导数，手推并实现两层网络 | `v0.1-numpy-mlp` |
| 寒假下段 · 2 月 14 日至返校（约 2 月 24 日） | 有整块时间的日子 2–4 小时 | 把 Python 类写熟，过渡到 PyTorch，搭好数据划分和训练循环，训一个小 CNN | `v0.2-torch-cnn` |
| 春季 · 第 1–2 教学周 | 暂按每周 4 小时 | 在已有训练流程上换成适配小图像的 ResNet-18 | `v0.3-resnet18`、曲线和复现命令 |
| 春季 · 第 3–6 教学周 | 暂按每周 4 小时 | 复用训练流程，手写并训练 Mini-ViT | `v0.4-mini-vit` |
| 春季 · 第 7–10 教学周 | 暂按每周 4 小时 | 比较两个模型，做一组数据增强对照，写出结果与局限 | `v1.0-lab-ready`、实验报告 |

**两段留白**　12 月 29 日至最后一门考试结束，专心备考，校历上的期末集中考试周是 1 月 3–16 日。2 月 3–13 日按自己的安排过春节。春季三段约 8、16、16 小时，是课表确定前的估算。若春节前 `v0.1` 还没完成，节后先完成它，小 CNN 顺延到春季。若返校时训练流程还不稳，先用春季时间解决它，后面各段和结项日期顺延。每个版本打标签前先过第五部分的检验。ResNet 基线完成后就可以申请旁听组会。

## 二、三个阶段怎么学 {#three-stages}

**视频怎么用。** 每一步先看列出的几 P，再做这一步的练习。用 1.5 倍速，只看列出的部分。视频里的代码看懂思路后合上视频自己写，写不出来再回看那一段。链接直接跳到列出的那一 P。李沐的课录于 2021 年，对应旧版教材，章节号和现在的网页版不同，按标题对应。

### 阶段一 · 期末前把 Python 写起来 {#stage-1-python}

**用学过的 C++ 题练 Python。** 挑三四道自己写过的 C++ 作业，例如求数组最大值、排序、统计字符出现次数、一个带成员函数的简单类，逐道改写成 Python。对照原题改写，也顺带复习了 C++ 期末内容。要练会的是列表、字典、`for` 循环、函数的参数与返回值、`import`，以及 `class`、`__init__`、`self` 分别对应 C++ 里的什么。每道题先自己写，出错时从报错的最后一行读起。

**学到哪里。** 不看资料能写出一个脚本：用函数算一个数字列表的均值和最大值，再打印结果。本地装好 Python 写练习，按已有的 Git 经验推到仓库，在 Colab 拉取并运行一次。考后先不看原文把其中一道重写一遍，就能看出哪部分需要复习。

**视频**　黑马程序员 Python 教程 [p51–61 函数](https://www.bilibili.com/video/BV1qW4y1a7fU?p=51) · [p62–67 列表](https://www.bilibili.com/video/BV1qW4y1a7fU?p=62) · [p71 切片](https://www.bilibili.com/video/BV1qW4y1a7fU?p=71) · [p75–76 字典](https://www.bilibili.com/video/BV1qW4y1a7fU?p=75) · [p94–95 模块](https://www.bilibili.com/video/BV1qW4y1a7fU?p=94) · [p111–114 类和对象](https://www.bilibili.com/video/BV1qW4y1a7fU?p=111)。前面 p14–50 的基础语法、判断和循环，能读懂就跳过。类和对象几 P 来不及就留到考后。

**文字**　[CS231n Python 教程的 Python 部分](https://cs231n.github.io/python-numpy-tutorial/) · [Python 官方教程中文版，选读第 3–5、9 章](https://docs.python.org/zh-cn/3/tutorial/index.html)

### 阶段二 · 寒假从梯度推导走到 PyTorch 训练流程 {#stage-2-winter}

**节前先学 NumPy 的批量运算。** 拿一个两行三列的矩阵，先手算「每一行减去该行均值」，然后写循环版和 NumPy 版。再换成三行三列的方阵，去掉 `keepdims=True` 运行一次：程序不报错，但结果是按列减的。解释为什么保留长度为 1 的维度能让广播按行对齐。再用一个小例子区分 `reshape`、转置和矩阵乘法 `@`。

**视频**　技术蛋老师 [Python Numpy 入门精华](https://www.bilibili.com/video/BV1xK411X7ZQ) · 李沐 [05 线性代数 p3 按特定轴求和](https://www.bilibili.com/video/BV1eK4y1U7Qy?p=3)（8 分钟）

**文字**　[CS231n 教程的 NumPy 部分](https://cs231n.github.io/python-numpy-tutorial/) · [《动手学深度学习》1.3 线性代数，读到乘积一节](https://zh.d2l.ai/chapter_preliminaries/linear-algebra.html)

**补够用的线性代数。** 反向传播只用到向量、点积、矩阵乘法和转置，用不到行列式和特征值。先看 3Blue1Brown《线性代数的本质》里讲向量、线性组合、矩阵与线性变换、矩阵乘法、点积的五集，建立几何直觉。再从计算角度理解矩阵乘法：结果里每个元素都是左边一行与右边一列的点积。在纸上算一个 2×3 乘 3×2，再用 `@` 核对。记住形状规则：`[N, D] @ [D, M]` 得到 `[N, M]`，中间的维度必须相等。

**视频**　3Blue1Brown《线性代数的本质》[p2–5](https://www.bilibili.com/video/av6731067?p=2) · [p10 点积与对偶性](https://www.bilibili.com/video/av6731067?p=10)（共约 55 分钟）· 李沐 [05 线性代数 p1](https://www.bilibili.com/video/BV1eK4y1U7Qy?p=1)（9 分钟，从计算角度讲）

**把一元导数推广到偏导数。** 偏导数就是把其余变量看作常数后求一元导数。梯度把各个偏导数排成和参数同形状的数组。多元链式法则只多一条：一个量经过几条路径影响损失，就把各条路径的导数相加。偏置被一批样本共用，梯度要沿批次求和，用的就是这条规则。

**视频**　宋浩《高等数学》[p76 偏导数](https://www.bilibili.com/video/av113229984501716?p=76)（35 分钟）· 李沐 [06 矩阵计算 p1](https://www.bilibili.com/video/BV1eZ4y1w7PY?p=1)（13 分钟，从偏导数过渡到向量和矩阵的导数）。想看多元链式法则的完整推导，可选宋浩 [p79 多元复合函数求导](https://www.bilibili.com/video/av113229984501716?p=79)（67 分钟）。

**文字**　[《动手学深度学习》1.4 微积分，读偏导数、梯度和链式法则](https://zh.d2l.ai/chapter_preliminaries/calculus.html)

**再把一个梯度算明白。** 把 CIFAR-10 图像展平成 3,072 个数，写出 `X → 线性层 → ReLU → 线性层 → 10 类分数`，用 softmax 交叉熵训练。数据可以借 `torchvision.datasets.CIFAR10` 下载，取出 `.data`（形状 `[50000, 32, 32, 3]` 的 uint8 数组）和 `.targets`，之后全部用 NumPy。验证集按第三部分的方式固定划分，索引从这里起一直沿用。推导分三步放大：先看一个样本、一个输出的标量情形，再写一个样本的向量形式，最后推广到一批样本的 `Z = XW + b`。没学过矩阵求导也能推：对 `W` 的某一个元素写出偏导数，看清规律后写成矩阵式，再用形状核对，损失对 `W` 的梯度必须和 `W` 同形状。输入先缩放到 [0, 1] 并减去均值。softmax 先让每行减去该行最大值以防指数溢出，用的就是前面的 `keepdims`。

**视频**　3Blue1Brown [神经网络的结构](https://www.bilibili.com/video/BV1bx411M7Zx) · [梯度下降法](https://www.bilibili.com/video/BV1Ux411j7ri) · [反向传播 p1–2](https://www.bilibili.com/video/BV16x411V7Qg?p=1)（24 分钟）· 李沐 [09 Softmax 回归 p1–2](https://www.bilibili.com/video/BV1K64y1Q7wu?p=1)（17 分钟）· [10 多层感知机 p2](https://www.bilibili.com/video/BV1hh411U7gn?p=2)（23 分钟）

**文字**　[CS231n 线性层反向传播讲义](http://cs231n.stanford.edu/handouts/linear-backprop.pdf) · [《动手学深度学习》softmax 回归](https://zh.d2l.ai/chapter_linear-classification/softmax-regression.html) · [反向传播](https://zh.d2l.ai/chapter_multilayer-perceptrons/backprop.html)

**用数值方法核对。** 取一个权重，分别增加和减小一个小量，用两次损失之差估出斜率，与手推值对照。用 float64 计算，比较相对误差，偏置也抽查一个。`v0.1` 保留这次核对、训练损失趋势和验证准确率。两层网络的验证准确率一般在 45%–50% 左右，远低于此先查梯度和学习率。

**节后先把类写熟。** PyTorch 的模型都写成类，面向对象是你目前最不熟的部分。先把 `v0.1` 的线性层和 ReLU 改写成 Python 类，各带 `forward` 和 `backward` 方法，前向时把反向要用的输入存在 `self` 上。练熟后再看 `nn.Module`：写法相同，只是要继承它，在 `__init__` 里先调用 `super().__init__()`，反向交给 autograd。

**视频**　黑马程序员 Python 教程 [p116 封装](https://www.bilibili.com/video/BV1qW4y1a7fU?p=116) · [p118 继承](https://www.bilibili.com/video/BV1qW4y1a7fU?p=118)（共 40 分钟）· 小土堆 [p16 nn.Module 的使用](https://www.bilibili.com/video/BV1hE411t7RN?p=16)（16 分钟）

**文字**　[Python 官方教程中文版第 9 章 类](https://docs.python.org/zh-cn/3/tutorial/classes.html)

**最容易卡住的是换框架。** 用 PyTorch 表达同一个两层网络，把相同的输入、权重和损失求平均方式交给两种实现，比较输出及一个权重的梯度。若输出已不同，先查权重的转置（`nn.Linear` 的权重形状是 `[输出维度, 输入维度]`）和偏置的广播。若输出相同而梯度恰好相差一个批大小，先查求和与求平均。

**视频**　刘二大人《PyTorch 深度学习实践》[p4 反向传播](https://www.bilibili.com/video/BV1Y7411d7Ys?p=4)（47 分钟，同一个计算图先手算，再交给 autograd。课里用 `.data` 更新权重是旧写法，自己的代码用 `torch.no_grad()`）

**文字**　[PyTorch Learn the Basics，选读 Tensors、Datasets & DataLoaders、Build the Neural Network、Autograd、Optimization](https://docs.pytorch.org/tutorials/beginner/basics/intro.html)

**搭好训练流程，训一个小 CNN。** 理解卷积如何保留空间关系。把数据读取、固定划分和增强开关写进数据模块，用 `DataLoader` 按批送入图像和标签。自己写训练循环，串起清梯度、前向算损失、反向求导和更新参数。验证时同时使用 `model.eval()` 和 `torch.no_grad()`。`train.py` 用 `argparse` 接收模型、种子、增强开关等配置，训练器里的优化器和学习率调度也做成可配置，春季的 ViT 要换成 AdamW。先训一个两三层卷积加全连接层的小 CNN，目的是把整条流程跑通。`v0.2` 留下小 CNN 的曲线和复现命令。

**视频**　李沐 [19 卷积层 p1–2](https://www.bilibili.com/video/BV1L64y1m7Nh?p=1)（26 分钟）· 小土堆 [p14 torchvision 数据集](https://www.bilibili.com/video/BV1hE411t7RN?p=14) · [p15 DataLoader](https://www.bilibili.com/video/BV1hE411t7RN?p=15) · [p27–32 完整的训练与验证套路](https://www.bilibili.com/video/BV1hE411t7RN?p=27)（共约 2 小时 20 分钟）。小土堆用的正是 CIFAR-10 和一个小 CNN，但每轮直接在测试集上评估；你的版本改用固定验证集，测试集留到最后。

**文字**　[《动手学深度学习》图像卷积](https://zh.d2l.ai/chapter_convolutional-neural-networks/conv-layer.html)

**训练异常时先缩小问题。** 关掉随机增强，让模型反复学习固定的几十张图。如果连这批图都记不住，先核对标签、参数更新和训练模式。小批数据能学会以后，再扩大到完整训练集，记录训练和验证曲线。

### 阶段三 · 开学后从 ResNet 到 ViT 再到比较 {#stage-3-spring}

**第 1–2 周换上 ResNet-18。** 用 `nn.Module` 写 `BasicBlock`。CIFAR-10 只有 32×32 像素，首层用 3×3、步幅 1 的卷积，略去开头的大步长池化。画出一次 `F(x) + x`，特别留意通道数或分辨率改变时捷径分支怎样与主分支对齐。数据模块和训练循环直接沿用 `v0.2`。用带动量的 SGD、余弦学习率和随机裁剪、翻转训练足够轮数，验证准确率通常在 93%–95%，差得多时先回到固定小批图片检查。完整训练用时从当前 Colab GPU 的实测单轮耗时估算。`v0.3` 留下一条可复现命令、一张曲线和自己对曲线的解释。

**视频**　李沐 [29 残差网络 p1–2](https://www.bilibili.com/video/BV1bV41177ap?p=1)（24 分钟）· [28 批量归一化 p1](https://www.bilibili.com/video/BV1X44y1r77r?p=1)（18 分钟）· 可选 [ResNet 论文逐段精读](https://www.bilibili.com/video/BV1P3411y7nn)（54 分钟）

**文字**　[《动手学深度学习》残差网络](https://zh.d2l.ai/chapter_convolutional-modern/resnet.html) · [现代卷积神经网络训练方案](https://zh.d2l.ai/chapter_convolutional-modern/training-recipes.html)

**第 3–6 周做 Mini-ViT。** 先读 ViT 论文第 3 节和图 1，画出一张 32×32 图像如何变成词元序列。中文主教材用《动手学深度学习》的视觉 Transformer 和多头注意力两节，需要对照模块顺序时翻原论文。注意力里只有矩阵乘法、转置和 softmax，寒假补的线性代数够用。用 PyTorch 的线性层、卷积等基础模块，自己实现切块投影、位置嵌入、多头自注意力、带前馈网络和残差的编码器块，以及分类头。起始配置定为 Patch 边长 4、嵌入维度 128、4 个头、6 层、前馈层宽 512。沿用同一份数据划分和训练循环，但优化器换成 AdamW，先预热几轮再按余弦下降，轮数通常比 ResNet 多。照搬 ResNet 的 SGD 设置是小 ViT 学不动的最常见原因。换了配方仍学不动，再核对 softmax 沿哪一维、分类头取的是哪个词元，并回到固定小批图片检查。从零训练的小 ViT 在 CIFAR-10 上明显不如 ResNet，常见在 80% 上下。`v0.4` 留下模型、实际配置和验证曲线。

**视频**　3Blue1Brown [直观解释注意力机制](https://www.bilibili.com/video/BV1TZ421j7Ke) · 李沐 [67 自注意力 p1](https://www.bilibili.com/video/BV19o4y1m7mo?p=1)（28 分钟）· [68 Transformer p1](https://www.bilibili.com/video/BV1Kq4y1H7FL?p=1)（21 分钟）· [ViT 论文逐段精读](https://www.bilibili.com/video/BV15P4y137jb)（72 分钟，配合论文第 3 节看）

**文字**　[ViT 原论文第 3 节与图 1](https://arxiv.org/pdf/2010.11929) · [《动手学深度学习》视觉 Transformer](https://zh.d2l.ai/chapter_transformers/vision-transformer.html) · [多头注意力](https://zh.d2l.ai/chapter_attention/multihead-attention.html) · [Transformer 块](https://zh.d2l.ai/chapter_transformers/transformer-block.html)

**第 7–10 周做比较。** 用已有两次基线训练填主表，耗时和显存在同一次会话里对两个模型补测，再围绕 Mini-ViT 的数据增强补一次训练。先写出观察到的差异，再说明现有实验还区分不了哪些原因。一张如实记录无提升的图也能用来结项。若数据或代码暴露了更具体的问题，先解释它，再决定是否做扩展。

**视频**　李沐 [36 数据增广 p1](https://www.bilibili.com/video/BV17y4y1g76q?p=1)（13 分钟）

**文字**　[《动手学深度学习》图像增广](https://zh.d2l.ai/chapter_computer-vision/image-augmentation.html)

## 三、做实验时翻这里 {#experiment-handbook}

### 数据、对照与指标 {#data-baselines-metrics}

**统一标尺。** CIFAR-10 含 50,000 张训练图和 10,000 张测试图，均为 32×32 RGB、10 类。从训练图中固定留出 5,000 张验证，余下 45,000 张训练，例如用 `seed=42` 生成并保存划分索引。随机裁剪、翻转只用于训练：建两个数据集实例，一个带增强、一个不带，用同一份索引分别取出训练部分和验证部分。直接对带增强的数据集用 `random_split`，验证集也会被增强。用验证集选择配置和最佳权重，所有待汇报模型定型后再统一测测试集。

| 要回答的问题 | 怎么做 | 能从结果里读出什么 |
|---|---|---|
| **主比较** · 在这套设置下 CNN 与 ViT 各学得怎样？ | 复用两份基线，记录各自的训练配置、验证准确率和参数量。两次训练相隔几周，分到的 GPU 可能不同，所以单轮耗时和 GPU 峰值显存要在同一次会话、同一块 GPU、相同批大小下，对两个模型各跑几百步补测。比较训练与验证差距时，让两边都用评估模式和相同的无随机增强预处理 | 区分「训练集也学不好」与「训练集学得好、验证集掉得多」。单次比较只能描述这两组配置 |
| **首轮必做** · 数据增强对我的 Mini-ViT 有什么影响？ | 将随机裁剪与水平翻转视作一组，复用已有 Mini-ViT 配置，只补跑一次相反的开关。保持种子、轮数、优化器和学习率设置相同 | 给出验证准确率相差多少个百分点、曲线从哪里开始分开，并注明是本次种子的结果。相差不到 1 个百分点时，换一个种子两边各补跑一次再下结论 |
| **可选** · Patch 大小如何影响效果与开销？ | 比较 4×4 与 8×8 两个切块尺寸，保持嵌入维度、头数、层数和训练设置一致，在同一类 GPU 上记录准确率、耗时、显存 | 计入分类词元后，序列长度从 65 变为 17。注意力矩阵随长度平方变化，整轮加速比靠实测 |

若对结果有进一步疑问，还可以沿两个方向追问。研究正则化时，可单独改变 AdamW 的权重衰减或单独改变学习率调度。做热力图时，可取最后一层 `[CLS]` 对图像块的注意力，注明选用的头或按头平均，再把 64 个值还原为 8×8、叠加到原图。图呈现该层的注意力分布。

### Mini-ViT 张量形状速查 {#mini-vit-shapes}

以批大小 `B`、Patch 边长 4、嵌入维度 128、4 个头为例。读表时试着把 Patch 改成 8，只重算会变的维度。

| 步骤 | 运算 | 得到的形状 |
|---|---|---|
| 切块与序列化 | 从 `[B, 3, 32, 32]` 用核与步幅均为 4 的卷积投影，展平空间维并转置 | `[B, 64, 128]` |
| 位置与分类词元 | 在序列开头拼接 `[CLS]`，加上可学习的位置嵌入 | `[B, 65, 128]` |
| 拆成多头 | 线性投影得到 Q、K、V，每个头分到 32 维 | 各为 `[B, 4, 65, 32]` |
| 注意力权重 | 计算 `Q @ Kᵀ / √32`，在最后一维对各键做 softmax | `[B, 4, 65, 65]` |
| 多头输出 | 权重乘 V，将各头拼回并做输出投影 | `[B, 65, 128]` |
| 编码器块 | 先经 LayerNorm 和注意力再加残差，再经 LayerNorm 和前馈网络再加残差 | `[B, 65, 128]` |
| 分类 | 取最终 `[CLS]` 表示，经归一化和分类头 | `[B, 10]` |

### 仓库与复现 {#repo-and-repro}

| 仓库位置 | 何时用、放什么 |
|---|---|
| `models/numpy_mlp.py`、`models/small_cnn.py`、`models/resnet_cifar.py`、`models/mini_vit.py` | 各模型独立，随对应版本加入 |
| `data/cifar_datamodule.py`、`data/split_seed42.npy` | 前者管理 CIFAR-10 读取、固定划分和增强开关，后者是 `v0.1` 生成的划分索引。原始数据与权重由 `.gitignore` 排除 |
| `engine/trainer.py`、`train.py` | 前者供 PyTorch 模型共用，处理训练、验证、最佳权重和计时，优化器和学习率调度可配置。后者作为命令行入口，用 `argparse` 接收模型、种子、增强等配置 |
| `README.md`、`requirements.txt`、`AI_BOUNDARY.md` | README 放运行命令、环境、实际超参数、结果表和曲线。`requirements.txt` 记下实验时的 `torch`、`torchvision`、`numpy` 版本。`AI_BOUNDARY.md` 按第五部分的格式记录每次 AI 使用 |
| `CLAUDE.md`、`.vscode/settings.json` | 建仓库当天提交。前者写明给 Agent 的边界，后者关掉编辑器的行内补全 |
| `engine/visualize_attn.py` | 选做注意力热力图时再加入 |

本地保留源码和 Git 历史，Colab Pro+ 执行 GPU 训练。权重和日志保存在会话结束后仍能访问的位置。一次实验记下标签或提交号、GPU 型号、PyTorch 版本、训练轮数、批大小、优化器、学习率及实测结果。Colab 预装的 PyTorch 会随时间更新，重跑结果有出入时先对照版本。要重跑已记录版本，可在克隆的仓库中执行 `git fetch --tags`、`git switch --detach v0.3-resnet18`，再运行该版本 README 里的命令。

## 四、怎样记住 {#how-to-remember}

学习日从 **5–10 分钟**闪卡开始。把当日真正答错或卡住的问题做成卡，先闭卷回答再翻面。隔几天换个数字或一小段代码重做，尤其适合下面四种情况。

| 什么时候用 | 卡片正面 | 翻面后怎么动手 |
|---|---|---|
| 能读懂代码，自己写不出 | 「把一个 C++ 类改写成 Python，构造函数和成员变量分别写在哪？」 | 合上原文，把最近写的一个类重写一遍再运行 |
| 总是弄混维度 | 「每行是一个样本，为什么减去行均值时要保留那一维？」 | 用 2×3 矩阵手算，再用 3×3 方阵去掉 `keepdims` 运行一次，指出结果哪里错了 |
| 会背公式，换例子就卡住 | 「一个偏置被两个样本共用，反传时两份梯度怎样合到一起？」 | 画两条路径，再和 NumPy 的求和轴核对 |
| 会调用接口，排错时想不到 | 「验证时关了梯度，为什么带 BatchNorm 的模型还要切换到评估模式？」 | 对照自己的验证循环，解释哪个调用影响层的行为、哪个影响梯度记录 |

**长假怎么接回来。** 期末前留下几道 Python 练习。春节前用 README 的三行记下最后一次怎么运行、看到了什么、回来先查什么。春节后先凭记忆写出两层网络每一步的形状，再运行 `v0.1`。两段留白期间都可以暂停刷卡。

## 五、AI 边界与检验 {#ai-boundary-and-gates}

**判断标准**　关掉 AI 之后，这一步能不能自己重做出来。

### 每个阶段的分工 {#ai-stage-division}

| 阶段 | 自己完成，AI 不碰 | AI 可以做 |
|---|---|---|
| 期末前 · Python 练习 | 所有练习代码，包括把 C++ 改写成 Python | 解释某个 Python 写法对应 C++ 的什么；解释报错是什么意思 |
| 寒假上段 · `v0.1` | 梯度推导、NumPy 前向与反向、数值核对、训练循环 | 讲偏导数、矩阵乘法、softmax 等概念并出题；检查你写完的推导，只指出第一处错误的位置 |
| 寒假下段 · `v0.2` | Python 类、数据模块、训练与验证循环、小 CNN | 像查文档一样解释 PyTorch 接口和参数，可给与任务无关、三行以内的示例；看报错指出下一处该查的地方 |
| 春季 · `v0.3`–`v0.4` | `BasicBlock`、注意力与编码器块、训练配置的选择 | 讨论论文和设计取舍；你写完并测过之后审阅代码，只指出问题位置 |
| 春季 · `v1.0` | 实验设计、结论、报告正文、给导师的邮件 | 写画图和日志的外围代码；改语病和图注；对你写好的结论挑漏洞 |

**全程适用的两条。** 每样东西第一次都自己写，画图、命令行参数、日志这类外围代码也一样，自己写过一次以后才可以交给 AI。`v1.0` 之前，AI 给出的代码一律不进仓库；`v1.0` 阶段允许的外围代码要逐行读懂，并在上方注释 `# AI 辅助`。

### 每种工具怎么设 {#tool-settings}

- **对话式 AI**　把本部分末尾的「给 AI 的说明」设成自定义指令或项目说明，每进入新阶段改第 5 条。
- **编辑器补全**　仓库里放 `.vscode/settings.json`，写入 `"editor.inlineSuggest.enabled": false`，关掉 Copilot 等行内补全的灰字提示。Cursor 在自己的设置里关掉 Cursor Tab，PyCharm 在设置里搜 Full Line 关掉整行补全。普通的函数名下拉提示可以保留。到 `v1.0` 写画图脚本时再按需打开。
- **Colab 内置 AI**　在 Colab 设置里关掉 AI 补全和代码生成。报错旁边的 AI 解释按钮，按下面的三步自己走完再用。
- **能改文件的 Agent**　不在这个仓库里让它写代码。仓库根目录的 `CLAUDE.md` 写入「给 AI 的说明」，再加一句「不修改 `models/`、`engine/`、`data/` 下的文件」，Claude Code 每次进入仓库都会读到。春季请它审阅时只让它读，不让它改。

### 卡住时先自己走三步 {#three-steps-when-stuck}

① 读报错的最后一行，找到指向自己代码的那一行。② 在出错位置之前打印相关数组或张量的形状、类型和数值范围。③ 把问题缩小到一个批次、几十张图或一个函数，写下自己的猜测再验证。走完三步、卡住超过 20 分钟，再这样问 AI：「这是我的输入形状、预期结果和实际结果，我已经排除了____。请指出最值得核对的下一步，把实现留给我。」

### 打标签前的检验 {#pre-tag-gates}

每个版本打标签前做两件事。先不看代码、不开 AI，闭卷重写下表的核心部分并跑通。再对着空白页或录屏，用 5 分钟讲清下表的问题。两件都过了才打标签，没过就隔天再试一次。时限是参考值，超时记下用了多久即可。讲不顺的地方做成闪卡。

| 版本 | 闭卷重写 | 讲出来 |
|---|---|---|
| `v0.1` | 两层网络的前向、反向和数值核对，约 60 分钟，相对误差在 1e-6 以下 | 从损失推到第一层权重梯度的每一步，以及每一步的形状 |
| `v0.2` | 训练循环和验证循环，约 30 分钟 | 每一行做什么；`model.eval()` 和 `torch.no_grad()` 各管什么 |
| `v0.3` | `BasicBlock`，含通道或分辨率改变时的捷径分支，约 20 分钟 | 捷径分支什么时候需要 1×1 卷积；曲线说明了什么 |
| `v0.4` | 多头自注意力，含拆头和拼回的形状变换，约 30 分钟 | 一张图从 `[B, 3, 32, 32]` 到 `[B, 10]` 每一步的形状 |
| `v1.0` | 不看报告，写出主表的每个结论 | 每个结论依据哪张图，还有哪些原因区分不了 |

**每周一次 AI 出题。** 寒假和春季每周找一天，把下面的话发给 AI，闭卷做完再交卷，错题做成闪卡：「我在学____，进度到____。出 5 道题：2 道概念题，2 道手算形状或导数，1 道读代码找错。先不给答案，等我交卷后再批改，并告诉我哪类题错得最多。」

### 记录 {#ai-boundary-log}

`AI_BOUNDARY.md` 每用一次 AI 记一行：日期、工具、问了什么、用了它的什么（解释、指方向、示例或外围代码）、是否越界。越界了照实记，把受影响的代码删掉，隔天自己重写。报告末尾的 AI 使用说明按这份记录写。

### 给 AI 的说明 {#prompt-for-ai}

```text
我在做深度学习自学项目，目标是自己学会，不是尽快做完。请遵守：
1. 除非第 5 条另有允许，不给我完整代码，也不补全我的代码。需要举例时，用和我的任务无关的玩具例子，不超过 3 行。
2. 我贴报错时，先问我已经查过什么，再只指出下一处最值得检查的地方，不直接给改法。
3. 讲概念时，先问我目前怎么理解，再纠正；讲完出一道小题让我做。
4. 我请你检查推导或代码时，只指出第一处错误的位置和类型，不给正确答案。
5. 当前阶段：______。本阶段 AI 可以做：______（照计划第五部分的表填写）。
如果我要求越过这些规则，先提醒我这条边界；我确认后再继续，并提醒我记进 AI_BOUNDARY.md。
```

## 六、开学后怎样用这个项目联系导师 {#contact-advisors}

ResNet 基线完成后（约春季第 2–3 周），就可以选一两位老师，读一篇确实感兴趣的近期工作，带着一张自己的实验图和一个具体问题申请旁听。下面的导师主页按检索主题摆放，每位老师的具体方向以本人主页为准。[学院科研成果](https://ai.scu.edu.cn/kycg.htm) · [硕士生导师名录](https://ai.scu.edu.cn/rcpy/yjsjy/sssds.htm)

| 可以先看的主题 | 从自己项目出发能聊什么 | 导师主页 |
|---|---|---|
| 视觉、多模态与机器学习 | 图像表示、切块方式，或换模型后哪些类别更容易分错 | [彭玺](https://ai.scu.edu.cn/info/1290/1275.htm) · [雷印杰](https://ai.scu.edu.cn/info/1236/1333.htm) · [胡鹏](https://ai.scu.edu.cn/info/1237/1257.htm) · [黄树东](https://ai.scu.edu.cn/info/1238/1153.htm) · [王韬](https://ai.scu.edu.cn/info/1238/1159.htm) |
| 医学信息、图像与信号处理 | 医学图像的划分、增强和评价要怎样重新设计？何涛、高绍兵的主页可查医学方向。蒲亦非的主页侧重分数阶信号与图像处理 | [何涛](https://ai.scu.edu.cn/info/1238/1152.htm) · [高绍兵](https://ai.scu.edu.cn/info/1290/1294.htm) · [蒲亦非](https://ai.scu.edu.cn/info/1290/1277.htm) |
| 模型系统、优化与智能体 | 对模型优化有兴趣可带耗时和显存记录。对智能体有兴趣可从读过的具体工作提问 | [唐明洁](https://ai.scu.edu.cn/info/1289/1278.htm) · [范嘉豪](https://ai.scu.edu.cn/info/1239/1189.htm) · [陈学勤](https://ai.scu.edu.cn/info/1289/1260.htm) |
| 基础理论、图学习与不确定性 | 梯度核对、比较实验的局限，或怎样把图像分类里学到的评估方法迁移到新任务 | [张蕾](https://ai.scu.edu.cn/info/1235/1143.htm) · [琚玮](https://ai.scu.edu.cn/info/1289/1268.htm) · [袁钟](https://ai.scu.edu.cn/info/1289/1287.htm) |

**邮件控制在约 300 字。** 写明学院、年级和相关背景，用一两句说清读过老师哪项工作，贴仓库与已经完成的结果，最后提出一个容易回应的请求，例如旁听一次组会或推荐一篇入门论文。若 Mini-ViT 尚在推进，就介绍当前的 ResNet 结果和自己接下来要验证的问题。
