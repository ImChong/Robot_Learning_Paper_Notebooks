---
layout: paper
title: "PGX: Physically Grounded Execution for Long-Horizon Humanoid Loco-Manipulation"
zhname: "PGX：长时序人形移动操作的物理约束执行"
category: "运动操作与全身控制"
arxiv: "2611.26596"
original_check: done
original_check_date: 2026-11-29
original_check_scope: "官方 HTML v1 I–V 节及项目主页；PDF 未独立复核"
---

# PGX: Physically Grounded Execution for Long-Horizon Humanoid Loco-Manipulation
**将任务阶段管理与空间精度控制交给显式执行器，使 VLA 专注于局部操作技能。**

> 📅 总结日期：2026-11-29
>
> 🏷️ 板块：04 Loco-Manipulation and WBC · 长时序移动操作 · 分层执行 · VLA

## 📋 基本信息

| 项目 | 内容 |
|---|---|
| **作者** | Kai Lu、Chenyang Ma、Ioannis Havoutis（牛津大学） |
| **发布时间** | 2026-11-19（arXiv v1） |
| **发表状态** | arXiv v1 预印本 |
| **模块** | 04 Loco-Manipulation and WBC |
| **论文与主页** | [摘要](https://arxiv.org/abs/2611.26596) · [HTML](https://arxiv.org/html/2611.26596v1) · [项目主页与演示视频](https://kl-research.github.io/pgx/) |
| **核验** | 2026-11-29 阅读 HTML 正文 I–V 节；PDF 未独立复核；项目页未提供专用源码链接，公开实现未确认 |

## ❓ 研究问题

如何减少长时序任务中阶段混淆、底座漂移及行走数据对操作技能学习的干扰？

## 🔧 核心方法

- FSM：以抓取、放置、触发、站位及掉落等物理事件判定进度，超时可重试，阶段混淆可回退。
- VLA：仅承担操作阶段，导航和等待由执行器接管；可复用整段训练权重，也可按谓词切分示范训练。
- WCL：根据物体位置重算站位，操作时屏蔽 VLA 底座速度指令；将世界系接触目标变换至当前底座系，再经 IK 执行。

<div class="mermaid">
flowchart TD
 A["阶段图与物理状态"] --> B["FSM 选择执行器"]
 B --> C{"操作阶段？"}
 C -->|是| D["VLA 动作块"]
 C -->|否| E["导航或等待"]
 D --> F["WCL 与全身控制"]
 E --> F
 F --> G["更新物理状态"]
 G --> H{"完成谓词成立？"}
 H -->|是| I["下一阶段"]
 H -->|否| J["继续或超时恢复"]
 J --> B
 I --> B
</div>

## 📊 实验与贡献

表 I/III：GR00T 在咖啡任务正常初始条件下成功率由 35% 提升至 80%，随机初始条件由 20% 提升至 80%，权重不变。持续扰动下最大底座漂移的 p90 从 54 cm 降至 9 cm。真机实验采用 44 条独立采集的示范，依赖 Vicon 和关节状态，不包含按键阶段。

## 🧮 具体实例

依据 III-B、IV-A 与表 III，咖啡任务包含 8 个阶段，其中 5 个由操作技能处理。仿真采集 50 条示范，切分得到 250 段操作数据；每条平均对应 5 段。策略动作块为 16 步，按 50 Hz 数据频率换算覆盖 0.32 秒（并非实测推理延迟）。GR00T 在正常条件增加 45 个百分点的成功率；随机条件增加 60 个百分点。工程上，状态机应在实际抓取成功后才进入运输，而不是看到夹爪闭合便切换阶段。对按键等精准接触目标，底座位姿变化后需要重算相对目标，避免使用旧的局部坐标。上述算例用于理解动作块和阶段判据的区别，不是新增实验结果。

## ⚠️ 局限与阅读骨架

先读 III-B 的状态机与算法 1，再读 III-C 的技能划分和 III-D 的坐标变换，最后比较表 I 与表 III 的固定权重实验。显式阶段切换增加执行耗时，依赖任务谓词和状态估计；真机技能独立训练，不应称为零样本迁移。源码未确认，不绘制源码时序图。
