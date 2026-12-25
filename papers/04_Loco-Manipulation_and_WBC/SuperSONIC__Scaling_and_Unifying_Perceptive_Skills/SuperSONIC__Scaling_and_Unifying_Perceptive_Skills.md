---
layout: paper
title: "SuperSONIC: Scaling and Unifying Perceptive Skills for Humanoid Loco-manipulation"
zhname: "SuperSONIC：人形机器人移动操作的感知技能扩展与统一"
category: "全身控制"
original_check: done
original_check_date: 2026-12-25
original_check_scope: "通读 NVIDIA 技术报告 PDF v0 全 123 页（正文第 1–9 节、参考文献及附录 A–H），对照官方项目页与源码发布状态"
---

# SuperSONIC: Scaling and Unifying Perceptive Skills for Humanoid Loco-manipulation
**SuperSONIC 用共享的运动与意图 token，把导航、上下楼梯和操作物体统一到同一个感知策略与全身控制器上，再用闭环仿真强化学习改善执行。**

> 📅 总结日期：2026-12-25

## 📋 基本信息

| 项目 | 内容 |
| --- | --- |
| **中文标题** | SuperSONIC：人形机器人移动操作的感知技能扩展与统一 |
| **作者** | Zhengyi Luo（项目负责人）、Jinhyung Park、Fernando Castañeda、Chenran Li、Qingwei Ben、Ye Yuan、Tingwu Wang、Zhenhao Zhou、Xueting Li、David Sami、Jingbo Wang 等（NVIDIA，以上 11 位为共同第一作者） |
| **发布时间** | 2026-12-18（NVIDIA Technical Report v0） |
| **发表状态** | NVIDIA GEAR 官方技术报告 v0 |
| **所属模块** | 04 运动操作与全身控制（Loco-Manipulation and WBC） |
| **技术报告** | [官方 PDF v0（123 页）](https://nvlabs.github.io/SuperSONIC/SuperSONIC_v0.pdf) |
| **项目主页** | [SuperSONIC](https://nvlabs.github.io/SuperSONIC/) |

### 原文核验状态

| 来源 | 2026-12-25 核验结果 |
| --- | --- |
| 官方 PDF | 通读 v0 全 123 页，核对正文、参考文献及附录 A–H。标题与发布日期取自封面。 [报告封面](https://nvlabs.github.io/SuperSONIC/SuperSONIC_v0.pdf#page=1) |
| 完整 HTML | 未发现公开的报告全文 HTML。官方项目页提供方法概述与实验展示，详细公式和评测口径以 PDF 为准。 |
| 项目主页 | 核对报告入口、三层系统概述、数据与实机结果展示。 [NVIDIA 项目页](https://nvlabs.github.io/SuperSONIC/) |
| 正式源码 | 项目页将代码标为待发布，检索 GitHub 未发现 NVIDIA 发布的 SuperSONIC 训练、评测与部署仓库。方法图依据报告架构和部署章节绘制。 |

## ❓ 研究问题

人形机器人走近柜子、开门、拿出物品再走上楼梯时，身体平衡、落脚点和手部接触需要同时协调。SuperSONIC 研究怎样把不同任务的目标与动作写成同一套接口，也研究怎样扩充接触轨迹与视觉场景，让同一个感知策略可以处理新的物体、地形和任务组合。 [报告 §1–2](https://nvlabs.github.io/SuperSONIC/SuperSONIC_v0.pdf#page=3)

## 🔧 核心方法

1. **System 0 用两个 token 组表达全身运动和接触意图。** 人体或机器人动作编码器生成 64 维运动 token（两个 32 维向量），表达身体该怎么动。意图编码器用 32 维表达夹爪开合标志、相对当前手位姿的双手目标轨迹，以及用当前根节点航向坐标系表示的 14 个连杆目标位置轨迹。两个存在位控制是否提供手部和连杆轨迹。三个编码器共用有限标量量化器（FSQ），每个坐标有 32 档。控制解码器结合运动 $z_t$、意图 $c_t$ 与最近 10 步本体状态 $s_t^{\mathrm{p}}$，以 50 Hz 输出 $a_t=\mathcal{D}^{\mathrm{c}}(z_t,c_t,s_t^{\mathrm{p}})$，即 29 个身体关节的 PD 位置目标。 [报告 §4.1–4.2、图 20](https://nvlabs.github.io/SuperSONIC/SuperSONIC_v0.pdf#page=21)
2. **全身控制器在七种跟踪任务上共享 actor。** 参考库含 1,442,473 段动作、约 3,328 小时，覆盖普通动作、拾放、越地形、坐下及开启三类机构。训练用 PPO 和逐任务的特权 critic，各任务共享 actor。两条辅助解码支路分别从运动 token 还原机器人参考、从意图 token 还原可用的意图输入。另用配对动作对齐人体与机器人编码，人体编码器只由对齐项更新。 [报告 §4.3–4.4、表 26–29](https://nvlabs.github.io/SuperSONIC/SuperSONIC_v0.pdf#page=23)
3. **把不同来源的示范对齐到同一动作接口。** 真机遥操作由视觉语言模型切成原子技能，关键帧的选点传播成逐帧视觉目标。对早期控制器采集的数据，固定源和目标控制器，在同一记录的本体状态上拟合目标运动 token，同时匹配 29 个关节的名义 PD 力矩与施加相同小扰动后的力矩变化。合成数据先在物理仿真里执行并筛选轨迹，再保留接触几何重渲染背景和光照。报告统计合成 334.8 万段、8,827.9 小时。 [报告 §3](https://nvlabs.github.io/SuperSONIC/SuperSONIC_v0.pdf#page=6) · [§5.4.1、图 28](https://nvlabs.github.io/SuperSONIC/SuperSONIC_v0.pdf#page=32) · [附录表 12](https://nvlabs.github.io/SuperSONIC/SuperSONIC_v0.pdf#page=61)
4. **System 1 从技能目标与近期观测预测动作块。** 语言描述要做什么，相机图像中的十字点选择对象或目的地，摇杆模式还可提供路点、速度和关键姿态。导航与地形使用头部 RGB 和同步灰度双目，操作用头部和腕部 RGB。报告比较两种感知模型：基于 GR00T 2 Lightning 的流匹配模型联合去噪动作与未来视频 latent，Qwen3.5-9B 则分组预测离散动作。两者都能预测 80 个控制步的指令。夹爪命令有独立通道。监督训练只有地形任务使用随时间变化的意图目标。 [报告 §5.1–5.4](https://nvlabs.github.io/SuperSONIC/SuperSONIC_v0.pdf#page=25) · [附录 D.3](https://nvlabs.github.io/SuperSONIC/SuperSONIC_v0.pdf#page=104)
5. **闭环后训练与长任务编排。** 冻结 System 0，在导航、越地形、拾取和放置上，用同初态、目标和环境参数的一组 rollout 的终局回报更新 System 1。自回归版用 GRPO，流匹配版用 Flow-GRPO。部署时，长任务可交给 System 2 按空间记忆和观察进度选择下一项技能，在相机图像中定位目标并检查执行结果。报告中的 API 编排案例使用预先扫描的场景地图辅助导航。操作员也可直接给同一种子技能命令。 [报告 §5.5–6](https://nvlabs.github.io/SuperSONIC/SuperSONIC_v0.pdf#page=33) · [部署接口，附录 F](https://nvlabs.github.io/SuperSONIC/SuperSONIC_v0.pdf#page=113)

<div class="mermaid">
flowchart TD
    request["长程任务指令"] --> plan["System 2<br/>结合地图、观察和进度选择技能"]
    operator["操作员直接给目标"] --> goal["语言动作 + 可选选点或运动约束"]
    plan --> goal
    goal --> perceptive["System 1 感知策略<br/>预测 80 步动作块"]
    perceptive -->|运动与意图 token| control["System 0 全身控制<br/>50 Hz 解码"]
    perceptive -->|独立的双夹爪命令| g1["Unitree G1 执行"]
    control -->|29 个身体关节位置目标| g1
    g1 -->|本体状态| control
    g1 -->|相机与本体观测| perceptive
    g1 -.->|观测与执行结果| plan
</div>

## 📊 实验与核心贡献

| 核验对象 | 报告结果 |
| --- | --- |
| **System 0 与意图输入** | 未见过的 PHUMA 轨迹完成率为 95.2%（73,076 段）。在训练参考的仿真消融中，保留全局轨迹但移除手部轨迹，开门成功率从 100% 降至 36%，这种输入组合在开门训练中未出现。在 1,024 段较长地形动作上，移除全局连杆轨迹使完成率由 77.3% 降到 30.3%。 [表 2–3](https://nvlabs.github.io/SuperSONIC/SuperSONIC_v0.pdf#page=37) · [表 49](https://nvlabs.github.io/SuperSONIC/SuperSONIC_v0.pdf#page=122) |
| **后训练消融** | 固定 System 0，流匹配版后训练后，仿真放置成功率由 77.7% 升至 96.1%，地面放置由 66.6% 升至 96.4%。标准楼梯在严格判据下由 75.34% 升至 88.56%，判据还检查不稳落脚、持续偏航及碰栏。 [图 33](https://nvlabs.github.io/SuperSONIC/SuperSONIC_v0.pdf#page=38) · [表 5](https://nvlabs.github.io/SuperSONIC/SuperSONIC_v0.pdf#page=39) · [表 41](https://nvlabs.github.io/SuperSONIC/SuperSONIC_v0.pdf#page=113) |
| **真机操作** | 桌面拾取 94%、地面拾取 78%、不同支撑面拾取 87%、按点放置 88%，每类均 100 次。门、柜、抽屉开启为 78%（105 次）。每次试验允许首次尝试加最多两次自主重试。 [表 7](https://nvlabs.github.io/SuperSONIC/SuperSONIC_v0.pdf#page=42) |
| **真机行走** | 受控四级楼梯单次完成 99/100，现场不同楼梯单次完成 171/176。导航训练为全仿真，在两间未见过的真机房间完成 178/184 次。成功要求停在目标 1.7 米内，同时排除重大碰撞与超过 5 秒的停顿。 [表 8–10](https://nvlabs.github.io/SuperSONIC/SuperSONIC_v0.pdf#page=43) |

长任务演示中，一个 API 智能体在 7.5 分钟内完成五件物品的归位，另一个 GUI 智能体在 7.7 分钟内完成六次拾放分拣。两次展示都用相同的感知策略和全身控制器执行各个子技能。 [报告 §7.4、图 39](https://nvlabs.github.io/SuperSONIC/SuperSONIC_v0.pdf#page=44)

## 🧮 计算实例

用报告的自回归接口走一遍 1.6 秒动作。在 50 Hz 下，每步 20 ms，一次预测覆盖 80 步。每个身体控制步有 64 个运动坐标和 32 个意图坐标，共 96 个，各从 32 档中选一档。模型把同一步的 96 个坐标放在同一个序列位置上。每组并行预测 20 个这类位置，再给两只夹爪各留一个事件位置，共 22 个位置，覆盖 0.4 秒。四组按顺序生成，正好覆盖 80 个身体控制步。 [报告 §5.2、式 (5)](https://nvlabs.github.io/SuperSONIC/SuperSONIC_v0.pdf#page=27)

看其中一只夹爪。若示范前 10 步张开、后 10 步闭合，表 33 的事件只能在第 4、8、12 或 16 步后切换。第 8 步后闭合会提前 2 步，第 12 步后闭合会推迟 2 步。两者的匹配误差相同，论文按初态保持更久的规则选事件 7，在 0.24 秒后闭合，比示范晚 40 ms。身体运动依然逐步给出，夹爪用一个事件覆盖这 20 步。 [附录 D.4、表 33](https://nvlabs.github.io/SuperSONIC/SuperSONIC_v0.pdf#page=105)

## ⚠️ 局限与结论

共享动作接口让同一低层控制器接住不同技能，也让同一感知模型可以利用多种来源的示范。部署的双指夹爪与 G1 本体定义了当前操作范围，报告将双手协作、多物体接触和极拥挤场景列为开放问题。长任务示例说明可以编排技能，持续记忆和跨时段的纠错仍是系统的关键难点。读结果时应同时看任务范围和判据，尤其是允许自主重试的拾放、按整段完成计分的楼梯，以及使用训练参考的 System 0 消融。 [报告 §7.3](https://nvlabs.github.io/SuperSONIC/SuperSONIC_v0.pdf#page=41) · [§9](https://nvlabs.github.io/SuperSONIC/SuperSONIC_v0.pdf#page=46)
