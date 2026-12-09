---
title: 四川大学 AI 大一 · 深度学习自学执行清单（学习块 + DDL 版）
source_url: https://local.flstudy.invalid/scu-dl-plan/blocks-checklist
source_lang: zh-CN
lang: zh-CN
translated: false
fetched_at: 2026-12-09T20:10:00+08:00
source_sha256: 47aba5e673013b54790234986c197339407ad2ecda618ce258050be4e142d38d
tags: [学习块, DDL, DoD]
---

## 执行清单说明 {#checklist-meta}

> **配套总纲**：`scu_ai_dl_study_plan_2026-2027.md`（原计划保留不动，本文件为日常打勾与后续接入学习工作台用的细化执行版）  
> **项目仓库**：`cnn-vs-vit-from-scratch`  
> **执行周期**：2026 年 12 月 8 日 – 2027 年春季第 10 教学周（约 5 月 8 日）  
> **使用方式**：不做死板每日排期；每次有空时按依赖顺序抽取 1 个学习块（Block）完成，在阶段 DDL 前清完即可。

---

## 总览：里程碑与防卡死护栏 {#blocks-overview}

| 阶段 | 版本标签 | 建议 DDL | 块数 | 核心交付物 | 关键节点意义 |
|---|---|---|---:|---|---|
| 阶段 0 | — | **2026-12-28** | 5 | Python 练习仓库 + Colab 跑通 | 期末优先，用碎片时间上手 Python |
| 阶段 1 | `v0.1-numpy-mlp` | **2027-02-02** | 7 | 纯 NumPy 两层网络 + 数值梯度核对 | 攻克反向传播与维度直觉 |
| 阶段 2 | `v0.2-torch-cnn` | **2027-02-24** | 5 | 通用 PyTorch 训练底座 + 小 CNN | 搭好整个春季复用的代码骨架 |
| 阶段 3 | `v0.3-resnet18` | **春季第 2 周周日** | 3 | 适配 32×32 的 ResNet-18（93%–95%） | **★ 达到联系川大导师旁听组会的门槛** |
| 阶段 4 | `v0.4-mini-vit` | **春季第 6 周周日** | 5 | 手写 Mini-ViT（~80%） | 完整掌握注意力机制与张量流 |
| 阶段 5 | `v1.0-lab-ready` | **2027-05-08** | 4 | 控制变量对照表 + 完整实验报告 | 项目闭环，可复现、可展示 |

### AI 使用护栏（分级可执行版） {#ai-guardrails}
- **核心底线**：`v1.0` 之前，AI 生成的代码**不直接进仓库**；编辑器行内补全与 Colab 内置 AI 关闭。核心模型与训练循环必须自己敲完。
- **允许的分步助教**：讲概念、画张量维度示意图、给 1 个数字的玩具推导（≤3 行）、批改你写完的推导（只指出第一处错误）、每周闭卷出 5 道小测题。
- **20 分钟防卡死三步法**：① 读报错最后一行找到自己的代码；② 打印出错前的形状/类型/数值范围；③ 缩小到 1 个批次或几十张图验证。走完三步仍卡住超过 20 分钟，再把排查结果发给 AI 问「下一步最值得查什么」。
- **延期保底原则**：若 `v0.1` 春节前未完，节后先补完，小 CNN 顺延；若 `v0.2` 返校时不稳，先用春季时间修稳，后续 DDL 顺延。

---

## 阶段 0：期末前 · Python 起步 {#stage-0-blocks}

- **时间窗**：2026-12-08 ～ 2026-12-28（**DDL：2026-12-28**）
- **原则**：高数、C++、英语期末复习绝对优先；只在有余力的日子抽 30–45 分钟做 1 块。

- [ ] **`B0-01` 仓库与工具初始化**（预估 `30m`｜前置：无）
  - **动作**：本地确认 Python 与 Git 可用；新建 `cnn-vs-vit-from-scratch` 仓库；提交 `.vscode/settings.json`（写入 `"editor.inlineSuggest.enabled": false`）、`CLAUDE.md`（写入给 AI 的边界说明）与 `AI_BOUNDARY.md`。
  - **完成标准（DoD）**：仓库成功 `git push`，编辑器行内补全已关闭。

- [ ] **`B0-02` 函数与列表（对照 C++ 改写）**（预估 `45m`｜前置：`B0-01`）
  - **资源**：黑马 Python [p51–61 函数](https://www.bilibili.com/video/BV1qW4y1a7fU?p=51) · [p62–67 列表](https://www.bilibili.com/video/BV1qW4y1a7fU?p=62) · [p71 切片](https://www.bilibili.com/video/BV1qW4y1a7fU?p=71)（1.5 倍速，已懂的跳过）。
  - **动作**：挑 1–2 道写过的 C++ 数组作业（如求数组最大值、排序），不看视频改写成 Python。
  - **完成标准（DoD）**：代码跑通并提交；能说出 Python 列表与 C++ 数组的主要差异。

- [ ] **`B0-03` 字典与模块**（预估 `45m`｜前置：`B0-02`）
  - **资源**：黑马 Python [p75–76 字典](https://www.bilibili.com/video/BV1qW4y1a7fU?p=75) · [p94–95 模块](https://www.bilibili.com/video/BV1qW4y1a7fU?p=94) · [CS231n Python 教程](https://cs231n.github.io/python-numpy-tutorial/)。
  - **动作**：把 C++「统计字符出现次数」改写成 Python 字典版本，拆一个简单 `import` 模块调用。
  - **完成标准（DoD）**：脚本跑通并提交仓库。

- [ ] **`B0-04` 本地 → Git → Colab 闭环跑通**（预估 `30m`｜前置：`B0-03`）
  - **动作**：不看资料手写一个脚本（用函数计算数字列表的均值和最大值并打印），push 到远程仓库；在 Colab 中拉取仓库并运行一次，顺手在 Colab 设置里关掉内置 AI 补全。
  - **完成标准（DoD）**：Colab 成功跑出与本地一致的输出。

- [ ] **`B0-05` Python 类初探（可延至考后）**（预估 `45m`｜前置：`B0-03`）
  - **资源**：黑马 Python [p111–114 类和对象](https://www.bilibili.com/video/BV1qW4y1a7fU?p=111)。
  - **动作**：把 1 个带成员函数的简单 C++ 类改写成 Python `class`。
  - **完成标准（DoD）**：弄清 `__init__` 和 `self` 分别对应 C++ 的构造函数与 `this`。

> **留白段 1（2026-12-29 ～ 最后一门期末考结束）**：暂停本计划与刷卡，专心备考。

---

## 阶段 1：寒假上段 · `v0.1-numpy-mlp` {#stage-1-blocks}

- **时间窗**：最后一门考完 ～ 2027-02-02（**DDL：2027-02-02**）
- **数学防卡死策略**：微积分吃力时不硬啃矩阵微积分，严格按「1 个标量 → 1 个样本向量 → 1 批样本矩阵」三级台阶推导，用形状匹配做自查。

- [ ] **`B1-01` 考后热身 + NumPy 广播与轴**（预估 `2h`｜前置：`B0-04`）
  - **资源**：技术蛋 [NumPy 入门精华](https://www.bilibili.com/video/BV1xK411X7ZQ) · 李沐 [05 线性代数 p3](https://www.bilibili.com/video/BV1eK4y1U7Qy?p=3)（8m）· [CS231n NumPy 部分](https://cs231n.github.io/python-numpy-tutorial/)。
  - **动作**：不看原文重写 1 道期末前的 Python 题热身；拿 2×3 矩阵手算「每行减该行均值」并写循环版与 NumPy 版；换 3×3 方阵去掉 `keepdims=True` 运行一次观察错误结果；区分 `reshape`、转置与 `@`。
  - **完成标准（DoD）**：能口头解释为什么保留长度为 1 的维度能让广播按行对齐，并记入闪卡。

- [ ] **`B1-02` 够用的线性代数**（预估 `2h`｜前置：`B1-01`）
  - **资源**：3Blue1Brown《线性代数的本质》[p2–5](https://www.bilibili.com/video/av6731067?p=2) · [p10 点积](https://www.bilibili.com/video/av6731067?p=10)（共 55m）· 李沐 [05 线性代数 p1](https://www.bilibili.com/video/BV1eK4y1U7Qy?p=1)（9m）。
  - **动作**：纸上手算一个 `2×3` 乘 `3×2` 矩阵乘法，再用 NumPy `@` 核对。
  - **完成标准（DoD）**：熟练运用 `[N, D] @ [D, M] -> [N, M]` 形状规则（跳过行列式与特征值）。

- [ ] **`B1-03` 偏导数与链式法则直觉**（预估 `2h`｜前置：`B1-02`）
  - **资源**：宋浩《高数》[p76 偏导数](https://www.bilibili.com/video/av113229984501716?p=76)（35m）· 李沐 [06 矩阵计算 p1](https://www.bilibili.com/video/BV1eZ4y1w7PY?p=1)（13m）· [D2L 1.4 微积分](https://zh.d2l.ai/chapter_preliminaries/calculus.html)（可选：宋浩 [p79 多元复合函数求导](https://www.bilibili.com/video/av113229984501716?p=79)）。
  - **动作**：在纸上画「2 个样本共用 1 个偏置 `b`」的计算图，标出两条路径的梯度为什么沿 batch 求和。
  - **完成标准（DoD）**：能用大白话讲清“偏导数”和“多路径链式法则求和”。

- [ ] **`B1-04` 固定数据划分 + 纯 NumPy 前向传播**（预估 `2.5h`｜前置：`B1-03`）
  - **资源**：3B1B [神经网络的结构](https://www.bilibili.com/video/BV1bx411M7Zx) · [梯度下降法](https://www.bilibili.com/video/BV1Ux411j7ri) · 李沐 [09 Softmax 回归 p1–2](https://www.bilibili.com/video/BV1K64y1Q7wu?p=1)（17m）。
  - **动作**：借 `torchvision.datasets.CIFAR10` 下载数据取 `.data` 和 `.targets`；用 `seed=42` 生成并保存 45,000 训练 / 5,000 验证划分索引至 `data/split_seed42.npy`（后续全程复用）；输入缩放至 `[0, 1]` 并减均值，展平为 3,072 维；用纯 NumPy 实现 `X → Linear → ReLU → Linear → Softmax + 交叉熵`（Softmax 先减行最大值防溢出）。
  - **完成标准（DoD）**：`data/split_seed42.npy` 入库；前向可稳定跑出初始 loss（约 $\ln 10 \approx 2.30$）。

- [ ] **`B1-05` 反向传播三步推导与实现**（预估 `3h`｜前置：`B1-04`）
  - **资源**：3B1B [反向传播 p1–2](https://www.bilibili.com/video/BV16x411V7Qg?p=1)（24m）· 李沐 [10 多层感知机 p2](https://www.bilibili.com/video/BV1hh411U7gn?p=2)（23m）· [CS231n 线性层反传讲义](http://cs231n.stanford.edu/handouts/linear-backprop.pdf)。
  - **动作**：按「1 样本 1 输出标量 → 1 样本向量 → 批次矩阵 `Z = XW + b`」三步推完两层梯度；每一步核对梯度形状是否与对应参数完全相同；写入 `models/numpy_mlp.py`。
  - **完成标准（DoD）**：`dW2, db2, dW1, db1` 形状与参数一一匹配，代码无报错运行一次反传。

- [ ] **`B1-06` 数值梯度核对 + 完整训练**（预估 `2.5h`｜前置：`B1-05`）
  - **动作**：在 `float64` 精度下抽查 1 个权重和 1 个偏置，用 $(L(\theta+\epsilon)-L(\theta-\epsilon))/(2\epsilon)$ 估斜率并与手推梯度对比；确认无误后在 CIFAR-10 上训练并记录训练损失与验证准确率。
  - **完成标准（DoD）**：数值核对相对误差 `< 1e-6`；验证准确率达到 **45%–50%** 左右（远低于此先查梯度与学习率）。

- [ ] **`B1-07` `v0.1` 验收门禁与春节断点记录**（预估 `2h`｜前置：`B1-06`）
  - **门禁 1（闭卷重写）**：不看代码、不开 AI，重写两层网络前向、反向与数值核对（参考 60m），相对误差 `< 1e-6`。
  - **门禁 2（5 分钟口述）**：对着空白页讲清从损失推到第一层权重梯度的每一步及形状。
  - **收尾**：在 README 写下春节前 3 行断点记录（最后怎么跑、看到了什么、回来先查什么）；打标签 `git tag v0.1-numpy-mlp`。

> **留白段 2（2027-02-03 ～ 2027-02-13）**：春节休息，暂停刷卡与写码。

---

## 阶段 2：寒假下段 · `v0.2-torch-cnn` {#stage-2-blocks}

- **时间窗**：2027-02-14 ～ 返校（约 2027-02-24，**DDL：2027-02-24**）
- **核心目标**：补齐 Python 面向对象，平滑切换到 PyTorch，搭出整个春季复用的训练底座。

- [ ] **`B2-01` 节后接回 + Python 类重写**（预估 `2.5h`｜前置：`B1-07`）
  - **资源**：黑马 Python [p116 封装](https://www.bilibili.com/video/BV1qW4y1a7fU?p=116) · [p118 继承](https://www.bilibili.com/video/BV1qW4y1a7fU?p=118)（共 40m）· [Python 教程第 9 章](https://docs.python.org/zh-cn/3/tutorial/classes.html)。
  - **动作**：凭记忆写出两层网络每步形状并重跑 `v0.1`；把 `v0.1` 的线性层和 ReLU 改写成 Python 类，各带 `forward` 和 `backward` 方法，把反传需要的输入存在 `self` 上。
  - **完成标准（DoD）**：类版本两层网络可正常跑通并复现 `v0.1` 行为。

- [ ] **`B2-02` PyTorch `nn.Module` 对齐实验**（预估 `2.5h`｜前置：`B2-01`）
  - **资源**：小土堆 [p16 nn.Module](https://www.bilibili.com/video/BV1hE411t7RN?p=16)（16m）· 刘二大人 [p4 反向传播](https://www.bilibili.com/video/BV1Y7411d7Ys?p=4)（47m，注意用 `torch.no_grad()` 替代旧版 `.data`）· [PyTorch Learn the Basics](https://docs.pytorch.org/tutorials/beginner/basics/intro.html)。
  - **动作**：用 PyTorch 写同一个两层网络，灌入与 NumPy 版相同的输入和权重（注意 `nn.Linear` 权重形状为 `[out, in]`），核对前向输出与 1 个权重的梯度。
  - **完成标准（DoD）**：两种实现的输出和梯度一致（排除了权重转置与 batch 求和/平均差异）。

- [ ] **`B2-03` 防泄漏数据模块**（预估 `2h`｜前置：`B2-02`）
  - **资源**：小土堆 [p14 torchvision 数据集](https://www.bilibili.com/video/BV1hE411t7RN?p=14) · [p15 DataLoader](https://www.bilibili.com/video/BV1hE411t7RN?p=15)。
  - **动作**：编写 `data/cifar_datamodule.py`，读取 `data/split_seed42.npy`；建**两个**数据集实例（一个带增强、一个不带），用同一份索引分别切出训练集和验证集（避免对带增强数据集直接 `random_split` 导致验证集被增强）。
  - **完成标准（DoD）**：验证集确认无随机增强，DataLoader 可正常输出 `[B, 3, 32, 32]` 与标签。

- [ ] **`B2-04` 通用训练器 + 小 CNN 小批过拟合测试**（预估 `3h`｜前置：`B2-03`）
  - **资源**：李沐 [19 卷积层 p1–2](https://www.bilibili.com/video/BV1L64y1m7Nh?p=1)（26m）· 小土堆 [p27–32 完整训练与验证套路](https://www.bilibili.com/video/BV1hE411t7RN?p=27)（注意改用固定验证集，不用测试集）。
  - **动作**：编写 `engine/trainer.py`（支持配置优化器与学习率调度、保存最佳权重、计时，验证时同时用 `model.eval()` 和 `torch.no_grad()`）和 `train.py`（`argparse` 接收模型/种子/增强等）；编写 `models/small_cnn.py`（2–3 层卷积 + 全连接）；关闭增强，用固定几十张图做过拟合测试。
  - **完成标准（DoD）**：小 CNN 能快速记住固定几十张图（训练集准确率趋近 100%）。

- [ ] **`B2-05` 小 CNN 完整训练与 `v0.2` 验收门禁**（预估 `2h`｜前置：`B2-04`）
  - **动作**：在 Colab 跑完整训练集，保存曲线与复现命令，记下 `requirements.txt` 版本。
  - **门禁 1（闭卷重写）**：不看代码、不开 AI，重写训练循环和验证循环（参考 30m）。
  - **门禁 2（5 分钟口述）**：逐行解释训练循环，讲清 `model.eval()` 和 `torch.no_grad()` 各管什么。
  - **收尾**：打标签 `git tag v0.2-torch-cnn`。

---

## 阶段 3：春季第 1–2 周 · `v0.3-resnet18`（★ 联系导师节点） {#stage-3-blocks}

- **时间窗**：春季第 1–2 教学周（**DDL：春季第 2 周周日**）
- **预算**：每周约 4 小时（共 3 块）。

- [ ] **`B3-01` 手写适配 32×32 的 ResNet-18**（预估 `3h`｜前置：`B2-05`）
  - **资源**：李沐 [29 残差网络 p1–2](https://www.bilibili.com/video/BV1bV41177ap?p=1)（24m）· [28 批量归一化 p1](https://www.bilibili.com/video/BV1X44y1r77r?p=1)（18m）· [D2L 残差网络](https://zh.d2l.ai/chapter_convolutional-modern/resnet.html)。
  - **动作**：画一次 `F(x) + x`，明确通道数或分辨率变化时 1×1 捷径分支如何对齐；在 `models/resnet_cifar.py` 中写 `BasicBlock` 与 ResNet-18（首层 `3×3, stride=1`，略去大步长池化）；跑固定几十张图过拟合检查。
  - **完成标准（DoD）**：小批过拟合通过，形状与参数无报错。

- [ ] **`B3-02` ResNet-18 完整训练与调优**（预估 `2.5h`｜前置：`B3-01`）
  - **资源**：[D2L 现代 CNN 训练方案](https://zh.d2l.ai/chapter_convolutional-modern/training-recipes.html)。
  - **动作**：复用 `trainer.py`，使用带动量的 SGD + 余弦学习率 + 随机裁剪与水平翻转，在 Colab 跑满轮数，记录单轮耗时、超参、曲线和复现命令。
  - **完成标准（DoD）**：验证准确率达到 **93%–95%**，README 更新曲线与复现命令。

- [ ] **`B3-03` `v0.3` 验收门禁 + 套磁邮件准备**（预估 `2.5h`｜前置：`B3-02`）
  - **门禁 1（闭卷重写）**：闭卷重写 `BasicBlock`（含通道/分辨率改变时的捷径分支，参考 20m）。
  - **门禁 2（5 分钟口述）**：讲清捷径分支何时需要 1×1 卷积，以及训练/验证曲线说明了什么。
  - **收尾与套磁**：打标签 `git tag v0.3-resnet18`；按总纲第六部分从川大 AI 学院名录选 1–2 位感兴趣的导师，读 1 篇近期工作，起草约 300 字申请旁听组会的邮件（附仓库链接、ResNet 曲线图和 1 个具体问题）。

---

## 阶段 4：春季第 3–6 周 · `v0.4-mini-vit` {#stage-4-blocks}

- **时间窗**：春季第 3–6 教学周（**DDL：春季第 6 周周日**）
- **预算**：每周约 4 小时（共 5 块）。起始配置：`patch=4, dim=128, heads=4, layers=6, mlp_dim=512`。

- [ ] **`B4-01` ViT 论文图解与张量形状推演**（预估 `3h`｜前置：`B3-03`）
  - **资源**：3B1B [直观解释注意力机制](https://www.bilibili.com/video/BV1TZ421j7Ke) · 李沐 [67 自注意力 p1](https://www.bilibili.com/video/BV19o4y1m7mo?p=1)（28m）· [68 Transformer p1](https://www.bilibili.com/video/BV1Kq4y1H7FL?p=1)（21m）· [ViT 论文精读](https://www.bilibili.com/video/BV15P4y137jb)（72m，配合 [ViT 原论文第 3 节与图 1](https://arxiv.org/pdf/2010.11929)）。
  - **动作**：在纸上画出 `[B, 3, 32, 32]` 到 `[B, 10]` 每一步的张量形状，再把 `patch` 改为 8 重算一遍。
  - **完成标准（DoD）**：纸上推演结果与总纲第三部分《Mini-ViT 张量形状速查表》完全一致。

- [ ] **`B4-02` 切块投影与位置嵌入**（预估 `2.5h`｜前置：`B4-01`）
  - **资源**：[D2L 视觉 Transformer](https://zh.d2l.ai/chapter_transformers/vision-transformer.html)。
  - **动作**：用 `kernel_size=4, stride=4` 的卷积做切块投影，展平空间维并转置为 `[B, 64, 128]`；拼接可学习 `[CLS]` token 并加上可学习位置嵌入。
  - **完成标准（DoD）**：输入随机 `[B, 3, 32, 32]` 稳定输出 `[B, 65, 128]`。

- [ ] **`B4-03` 手写多头自注意力（MSA）**（预估 `3h`｜前置：`B4-02`）
  - **资源**：[D2L 多头注意力](https://zh.d2l.ai/chapter_attention/multihead-attention.html)。
  - **动作**：用基础 `nn.Linear` 实现 QKV 投影、拆成 4 头 `[B, 4, 65, 32]`、计算 `Q @ Kᵀ / √32`、沿最后一维做 Softmax、加权 V 并拼回 `[B, 65, 128]` 加输出投影。
  - **完成标准（DoD）**：单测输入 `[B, 65, 128]` 前向/反向无报错，注意力权重每行求和为 1。

- [ ] **`B4-04` Encoder Block 与完整 Mini-ViT**（预估 `3h`｜前置：`B4-03`）
  - **资源**：[D2L Transformer 块](https://zh.d2l.ai/chapter_transformers/transformer-block.html)。
  - **动作**：拼装 6 层 Pre-LN Encoder Block（LayerNorm → MSA → 残差 → LayerNorm → MLP(512) → 残差）+ 最终归一化 + `[CLS]` 分类头，写入 `models/mini_vit.py`；跑固定几十张图过拟合测试。
  - **完成标准（DoD）**：小批过拟合成功，确认梯度可正常传回切块层与位置嵌入。

- [ ] **`B4-05` AdamW+Warmup 训练与 `v0.4` 验收门禁**（预估 `3.5h`｜前置：`B4-04`）
  - **动作**：复用 `trainer.py`，但优化器切换为 **AdamW + Warmup + 余弦退火**（不照搬 ResNet 的 SGD），训练至收敛并记录配置与曲线。
  - **门禁 1（闭卷重写）**：闭卷重写多头自注意力（含拆头与拼回的形状变换，参考 30m）。
  - **门禁 2（5 分钟口述）**：完整口述 `[B, 3, 32, 32]` 到 `[B, 10]` 每一步的形状变化。
  - **收尾**：验证准确率达到 **80% 上下**（从零训小 ViT 的正常水平）；打标签 `git tag v0.4-mini-vit`。

---

## 阶段 5：春季第 7–10 周 · `v1.0-lab-ready` {#stage-5-blocks}

- **时间窗**：春季第 7–10 教学周（**DDL：2027-05-08，第 10 周周日**）
- **预算**：每周约 4 小时（共 4 块）。本阶段允许 AI 辅助写画图与日志外围代码（需逐行读懂并标注 `# AI 辅助`）。

- [ ] **`B5-01` 同卡同会话基准补测**（预估 `2.5h`｜前置：`B4-05`）
  - **动作**：在同一次 Colab 会话、同一块 GPU、相同批大小下，对 ResNet-18 和 Mini-ViT 各跑几百步，补测单轮耗时、GPU 峰值显存、参数量；用评估模式和相同无增强预处理比较两者的训练/验证差距。
  - **完成标准（DoD）**：主比较表的所有数值口径统一并填齐。

- [ ] **`B5-02` 数据增强对照实验（必做）**（预估 `3.5h`｜前置：`B5-01`）
  - **资源**：李沐 [36 数据增广 p1](https://www.bilibili.com/video/BV17y4y1g76q?p=1)（13m）· [D2L 图像增广](https://zh.d2l.ai/chapter_computer-vision/image-augmentation.html)。
  - **动作**：保持种子、轮数、优化器和学习率不变，仅翻转 Mini-ViT 的「随机裁剪 + 水平翻转」开关再跑一次（若相差 `< 1` 个百分点，换一个种子两边各补跑一次）。
  - **完成标准（DoD）**：记录验证准确率相差多少百分点、曲线从第几轮开始分离。

- [ ] **`B5-03` 统一测测试集 + 可选扩展**（预估 `3h`｜前置：`B5-02`）
  - **动作**：所有模型配置定型后，**首次且统一**在 10,000 张测试集上测最终准确率；若有余力，二选一做扩展：① Patch `4×4` vs `8×8` 对照；② 写 `engine/visualize_attn.py` 画最后一层 `[CLS]` 注意力热力图（8×8 叠加回原图）。
  - **完成标准（DoD）**：测试集结果入表，所有图注写清配置与种子。

- [ ] **`B5-04` 实验报告与 `v1.0` 终审结项**（预估 `4h`｜前置：`B5-03`）
  - **动作**：完成实验报告正文（观察到的差异、现有实验**区分不了**哪些原因、按 `AI_BOUNDARY.md` 写的 AI 使用说明）；核对仓库可按 README 命令一键复现。
  - **门禁 1（闭卷复述）**：不看报告，写出主表的每个核心结论。
  - **门禁 2（5 分钟口述）**：逐条说明每个结论依据哪张图，以及还有哪些混杂因素区分不了。
  - **收尾**：打标签 `git tag v1.0-lab-ready`，正式结项。

---

## 附录：日常速记区（后续可直接迁入工作台） {#appendix-notes}

### 1. 长假断点记录 {#break-checkpoints}
- **期末前停手记录（12 月底）**：
  - 最后一次跑通的练习：
  - 容易忘的 Python 语法点：
- **春节前停手记录（2 月初）**：
  - 最后一次运行命令：
  - 看到的数值/现象：
  - 节后回来第一件要查的事：

### 2. 闪卡草稿箱（每日开头 5–10 分钟闭卷刷） {#flashcard-drafts}
- [ ] C++ 类改写 Python 时，构造函数和成员变量分别写在哪？
- [ ] 每行是一个样本，为什么减去行均值时要加 `keepdims=True`？
- [ ] 一个偏置被两个样本共用，反传时两份梯度怎样合到一起？
- [ ] 验证时已经加了 `torch.no_grad()`，为什么带 BatchNorm 的模型还要调用 `model.eval()`？
- [ ] （后续每次做错或卡住的问题直接往这里追加）
