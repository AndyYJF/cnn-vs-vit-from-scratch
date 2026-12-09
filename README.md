# cnn-vs-vit-from-scratch

四川大学人工智能专业大一深度学习自学与对照实验仓库（2026.12 – 2027.05）。

本项目从零手写核心模块，在同一份固定划分的 CIFAR-10 数据集上依次回答三个问题：

1. **我手推算出的梯度对不对？** —— 不借助自动求导，用纯 NumPy 手写两层网络的前向与反向传播，并用 `float64` 数值梯度核对（`v0.1-numpy-mlp`）。
2. **我能否独立搭好训练闭环并训好卷积网络？** —— 搭建零验证泄漏的数据模块与可复用 PyTorch 训练器，从小 CNN 过渡到适配 `32×32` 图像的 ResNet-18（`v0.2-torch-cnn` → `v0.3-resnet18`）。
3. **在同一数据标尺下换成手写视觉 Transformer，会观察到什么？** —— 从零实现切块投影、多头自注意力与 Pre-LN 编码器块，在同一块 GPU、同一会话下与 ResNet-18 做公平基准比较及数据增强对照实验，并诚实分析单组实验尚无法区分的混杂因素（`v0.4-mini-vit` → `v1.0-lab-ready`）。

---

## 一、版本里程碑与当前进度

| 阶段 / 标签 | 核心目标与交付物 | 验收门禁 | 状态 |
|---|---|---|---|
| **阶段 0**（期末前） | Python 基础改写练习、仓库边界初始化、本地 → Git → Colab 跑通 | 闭卷手写统计脚本并在 Colab 复现一致输出 | 进行中 |
| `v0.1-numpy-mlp` | 生成固定划分 `data/split_seed42.npy`；纯 NumPy 两层网络手推反传与训练 | 闭卷重写前向/反向/数值核对（相对误差 `< 1e-6`）+ 5 分钟口述推导形状 | 待开始 |
| `v0.2-torch-cnn` | `nn.Module` 与 NumPy 梯度对齐；防泄漏数据模块、通用训练器与小 CNN | 闭卷重写训练/验证循环 + 5 分钟口述 `model.eval()` 与 `torch.no_grad()` | 待开始 |
| `v0.3-resnet18` | 手写 `BasicBlock` 与 CIFAR 版 ResNet-18（首层 `3×3, stride=1`），SGD + 余弦退火 | 验证集达 `93%–95%`；闭卷重写 `BasicBlock`（含 `1×1` 捷径）+ 5 分钟口述 | 待开始 |
| `v0.4-mini-vit` | 手写 Patch Embedding、多头自注意力与 6 层 Mini-ViT，AdamW + Warmup 训练 | 验证集收敛至 `~80%`；闭卷重写多头自注意力 + 5 分钟口述全链路张量形状 | 待开始 |
| `v1.0-lab-ready` | 同卡同会话耗时/显存补测、Mini-ViT 数据增强对照、统一测测试集与实验报告 | 闭卷写出主表核心结论 + 5 分钟口述图表依据与实验局限 | 待开始 |

---

## 二、统一实验标尺

- **数据集划分**：CIFAR-10（`32×32` RGB，10 类）。从 50,000 张官方训练图中用 `seed=42` 固定划出 **45,000 张训练集**与 **5,000 张验证集**，索引保存至 `data/split_seed42.npy` 并全程沿用。
- **防验证泄漏**：训练集与验证集分别实例化独立的数据集对象（仅训练集开启随机裁剪与水平翻转，验证集严禁随机增强）；10,000 张官方测试集全程封存，直至 `v1.0` 所有模型与超参定型后首次统一评测。

---

## 三、仓库结构（随版本推进逐步加入）

```text
cnn-vs-vit-from-scratch/
├── docs/                       # 总学习计划、学习块清单与工作台路线资料
├── models/                     # 各阶段独立模型（随对应版本加入）
│   ├── numpy_mlp.py            # [v0.1] 纯 NumPy 两层感知机（前向 + 手推反向）
│   ├── small_cnn.py            # [v0.2] 流程验证用小卷积网络
│   ├── resnet_cifar.py         # [v0.3] 适配 32×32 的 BasicBlock 与 ResNet-18
│   └── mini_vit.py             # [v0.4] 从零手写 Mini-ViT（patch=4, dim=128, heads=4, layers=6）
├── data/
│   ├── split_seed42.npy        # [v0.1] 固定训练/验证集划分索引（45k / 5k）
│   └── cifar_datamodule.py     # [v0.2] 双实例防泄漏数据加载与增强开关
├── engine/
│   ├── trainer.py              # [v0.2] 通用训练/验证循环、最佳权重保存与计时
│   └── visualize_attn.py       # [v1.0] 可选：最后一层 [CLS] 注意力热力图可视化
├── train.py                    # [v0.2] 统一命令行训练入口（argparse）
├── requirements.txt            # [v0.2] 实测环境依赖版本记录
├── AGENT.md                    # 给对话式 AI 与代码 Agent 的硬性协作边界
├── AI_BOUNDARY.md              # 每次 AI 求助与越界自查的完整流水记录
└── .vscode/settings.json       # 关闭编辑器行内 AI 代码补全
```

---

## 四、环境与复现指南

本地维护源码与 Git 提交历史，GPU 训练在 Google Colab 执行。各阶段打标签后，可通过以下命令检出对应里程碑复现（具体运行命令与环境版本随阶段实测更新）：

```bash
git fetch --tags
git switch --detach <version-tag>   # 例如 v0.3-resnet18
```

- **实测环境记录**：`待 v0.1 / v0.2 实测后填入（Python / NumPy / PyTorch / torchvision 版本及 GPU 型号）`

---

## 五、实验结果汇总（随实测更新）

> 单轮耗时与峰值显存均在 `v1.0` 阶段于同一次 Colab 会话、同一块 GPU、相同批大小下统一补测。

| 模型 | 版本标签 | 参数量 | 优化器与调度 | 数据增强 | 验证集准确率 | 测试集准确率 | 单轮耗时 | 峰值显存 |
|---|---|---:|---|---|---:|---:|---:|---:|
| 2-Layer MLP (NumPy) | `v0.1-numpy-mlp` | — | — | 无 | — | — | — | — |
| Small CNN | `v0.2-torch-cnn` | — | — | — | — | — | — | — |
| ResNet-18 (CIFAR) | `v0.3-resnet18` | — | SGD + Momentum + Cosine | Crop + Flip | — | — | — | — |
| Mini-ViT (`patch=4`) | `v0.4-mini-vit` | — | AdamW + Warmup + Cosine | Crop + Flip | — | — | — | — |
| Mini-ViT（无增强对照） | `v1.0-lab-ready` | — | AdamW + Warmup + Cosine | 无 | — | — | — | — |

---

## 六、长假断点记录（停手前更新）

- **最后一次运行命令**：`（阶段停手前填写）`
- **最后观察到的数值 / 现象**：`（阶段停手前填写）`
- **回来第一件要核对的事**：`（阶段停手前填写）`

---

## 七、独立实现与 AI 使用边界

本仓库以「关掉 AI 后能否自己独立重做出来」为唯一判断标准：

- 编辑器已通过 [.vscode/settings.json](.vscode/settings.json) 关闭行内补全，`v1.0` 之前任何 AI 生成代码不进入仓库，核心模型、梯度推导、数据划分与训练循环全部亲手编写并通过闭卷重写检验。
- 给 AI / Agent 的阶段约束见 [AGENT.md](AGENT.md)，全程每次 AI 使用均如实记录于 [AI_BOUNDARY.md](AI_BOUNDARY.md)。
