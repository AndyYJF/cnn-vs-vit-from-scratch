---
title: 工作台总览与导航
source_url: https://local.flstudy.invalid/scu-dl-plan/
source_lang: zh-CN
lang: zh-CN
translated: false
fetched_at: 2026-12-16T19:40:00+08:00
source_sha256: d02c8eb8ba45d2f56197f538f9f004c1a1b4485ee6b55f54e227e3ab8025f6b6
tags: [总览, Flstudy, 导航]
---

## 项目与工作台总览 {#overview}

本知识库由 `docs/Main/scu_ai_dl_study_plan_2026-2027.md` 与 `docs/Main/scu_ai_dl_study_plan_blocks_2026-2027.md` **100% 逐字无损转换**生成，专为 Flstudy 学习工作台提供路线联动阅读、全局 `rg` 搜索、符号速查与 AI 检索引用。

> [!IMPORTANT]
> **主线项目**：`cnn-vs-vit-from-scratch` ｜ **周期**：2026 年 12 月 8 日至 2027 年春季第 10 教学周（5 月 2–8 日）  
> **优先级底线**：高数、C++、英语期末复习绝对优先；两段留白期间在 Flstudy「路线」页点击 **「暂停学习」** 冻结进度，不消耗连续推迟额度。

## 文档结构与一键跳转 {#doc-navigation}

| 页面 | 收录内容 | 日常使用时机 |
|---|---|---|
| [深度学习自学与实验总计划（原文全本）](master-plan.md#plan-intro) | 时间与里程碑、三阶段学法、实验对照与张量形状速查表、闪卡记忆法、AI 边界与双门禁、川大导师联系名录 | 每日任务点击「资料」按钮直接定位对应章节；查表、查提示词、准备打标签门禁 |
| [学习块 + DDL 执行清单（原文全本）](blocks-checklist.md#checklist-meta) | `B0-01`～`B5-04` 全部 29 个学习块的预估用时、前置依赖、资源链接、动作与完成标准（DoD） | 核对每个阶段原始学习块边界、DDL 与附录断点/闪卡草稿箱 |
| [前两阶段按天细化映射与修订手册](daily-split-map.md#split-overview) | 阶段 0（`Day 1–7` 已完成）+ 期末前抢跑周（`B1-01`～`02` → `Day 8–14`）+ 考后阶段 1（`Day 15–20`）逐日对照，及后续 `Day 21–37` 路线修订指南 | 对账每日任务与原学习块的映射关系；寒假继续用「预览路线修订」拆细后续块 |

## 高频速查入口 {#quick-links}

- **AI 边界提示词（建库当天写入 `CLAUDE.md`）**：[给 AI 的说明](master-plan.md#prompt-for-ai) · [每个阶段的分工](master-plan.md#ai-stage-division) · [四种工具设置](master-plan.md#tool-settings)
- **卡住排错与版本验收**：[卡住时先自己走三步（20 分钟规则）](master-plan.md#three-steps-when-stuck) · [每个版本打标签前的双门禁检验](master-plan.md#pre-tag-gates)
- **实验标尺与形状核对**：[CIFAR-10 统一标尺与三组对照表](master-plan.md#data-baselines-metrics) · [Mini-ViT 张量形状速查表](master-plan.md#mini-vit-shapes) · [仓库目录与复现规范](master-plan.md#repo-and-repro)
- **记忆与联系导师**：[四类高频闪卡制卡模板](master-plan.md#how-to-remember) · [川大 AI 学院导师方向与 300 字邮件规范](master-plan.md#contact-advisors)

## Flstudy 工作台节奏配合规则 {#flstudy-workflow}

1. **碎片日与不学习日**：期末前只在有余力的日子花 25–40 分钟完成 1 个 `Day`；临时没空的单日点 **「推迟一天」**（最多连续 3 天，隔一天正常学习或暂停即重置连续计数）；连续多日备考、期末考试周（12 月 29 日～考完）和春节（2 月 3–13 日）直接点 **「暂停学习」**。
2. **服务端每日闪卡与种子卡**：绑定同步服务端后，服务端每天按当前 `Day` 核心任务自动准备当日新卡；完成当日新卡与到期旧卡后，今日任务中的「闪卡」Todo 自动勾选。平时答错或卡住的问题随时在「闪卡」页点「新建闪卡 → 保存并立即复习」。
3. **后续学习块渐进拆细**：12 月 16 日第一次修订已保留 `Day 1–7` 全部验收进度，将期末前额外一周（`12.16–12.22`，`Day 8–14`，45–50m/天）排入 `B1-01`（NumPy 与广播）+ `B1-02`（够用的线性代数）并在 `Day 14` 设期末备考暂停断点；考后 `Day 15–16` 学 `B1-03`（偏导数与链式法则），`Day 17–37` 完整保留 `B1-04`～`B5-04` 并绑定唯一 `任务标识`。
