---
layout: paper
title: "HuGEM: A Humanoid Manipulation Dataset with Paired Goal- and Execution-Level Instructions"
zhname: "HuGEM：配对目标级与执行级指令的人形操作数据集"
category: "Simulation Benchmark"
arxiv: "2612.05026"
original_check: done
original_check_date: 2026-12-08
original_check_scope: "arXiv abs/HTML v1（正文 I–VI 节、表 I–VI、图 1–5 图注）与官方 PDF v1（全 9 页）交叉核验；核对官方项目页 scholarchoi-yjchoi.github.io/HuGEM/ 并克隆核验官方仓库 scholarchoi-yjchoi/HuGEM（README.md、examples/load_dataset.py、tools/score_results.py、tools/validate_protocol.py、tests/test_paper_tables.py、protocol/README.md 及 protocol/results/trials.csv），已实际运行 score_results.py 与 test_paper_tables.py 复现表 V–VI；因 K-Humanoid Hub 数据集当前为私有访问且策略微调权重未公开，未下载原始数据或运行真机推理"
---

# HuGEM: A Humanoid Manipulation Dataset with Paired Goal- and Execution-Level Instructions
**在保持底层行为与物理场景完全一致的前提下，为 Unitree G1 双臂灵巧手 33,365 条真实操作示范同时标注目标级与执行级配对指令，并构建真机跨粒度迁移与执行级可控性基准，揭示「混合粒度训练能维持高任务成功率却显著削弱指定执行细节遵循率」的本质分歧。**

> 📅 总结日期：2026-12-08
>
> 🏷️ 板块：11 Simulation Benchmark · 双粒度语言指令 · 真实人形操作数据集 · 指令遵循可控性 · Unitree G1 + BrainCo Revo 2
>
> 🔁 独立模块轮转：10_Sim-to-Real → **11_Simulation_Benchmark** → 12_Hardware_Design

## 📋 基本信息

| 项目 | 内容 |
|---|---|
| **中文标题** | HuGEM：配对目标级与执行级指令的人形操作数据集 |
| **英文标题** | HuGEM: A Humanoid Manipulation Dataset with Paired Goal- and Execution-Level Instructions |
| **作者** | Yeongjae Choi†¹、Woo-han Yun†¹,²、Jaeho Shin²、Jaehong Kim¹、ByungOk Han\*¹,²（† 共同一作；\* 通讯作者） |
| **机构** | ¹ 韩国电子通信研究院（ETRI）；² 韩国科学技术联合大学院大学（UST） |
| **发布时间** | 2026-12-03（arXiv v1） |
| **收录说明** | Submitted to IEEE（预印本首页脚注标注） |
| **论文** | [arXiv:2612.05026](https://arxiv.org/abs/2612.05026) · [PDF v1（9 页）](https://arxiv.org/pdf/2612.05026) · [HTML v1](https://arxiv.org/html/2612.05026v1) |
| **项目主页** | [scholarchoi-yjchoi.github.io/HuGEM/](https://scholarchoi-yjchoi.github.io/HuGEM/) |
| **开源代码** | [scholarchoi-yjchoi/HuGEM](https://github.com/scholarchoi-yjchoi/HuGEM)（Apache 2.0：含 LeRobot 数据加载示例、两套评测套件定义、`trials.csv` 逐次记录与评分校验脚本；微调训练代码与策略权重未公开） |
| **数据集** | [K-Humanoid Hub（k-humanoid.ai）](https://k-humanoid.ai)（CC BY-NC 4.0；`load_dataset.py` 注释提示当前为私有访问，需通过 `etri-robotai-cli` 下载） |
| **原文核验** | **PDF**：官方 v1 全 9 页已通读核验（2026-12-08）<br>**HTML**：官方 v1 全文 I–VI 节及表 I–VI 已交叉核验（2026-12-08）<br>**项目主页**：已在线访问核对 4 套派生数据集与任务描述（2026-12-08）<br>**源码**：已克隆 `scholarchoi-yjchoi/HuGEM` 审阅全部脚本与 `trials.csv` 并运行评分复现测试（2026-12-08） |

## 🎯 一句话总结

在双手灵巧人形操作中，同一个任务目标往往对应多种有效执行方式（用左手还是右手抓取、是否双手交接）；**HuGEM** 通过为同一条真实示范同时配对「目标级（what）」与「执行级（how）」两条指令，并在实机上把**任务成功率（TSR）**与**指令遵循率（IFR）**拆开评测，证明仅看成功率会掩盖策略忽略语言约束、退化为「顺从训练集右手偏置」的问题。

## ❓ 研究问题

现有大规模机器人操作数据集（Open X-Embodiment、DROID、RoboMIND、AgiBot World、Humanoid Everyday 等）主要聚焦任务、场景与本体规模扩展，语言通常随任务或片段变化，缺少**固定底层物理轨迹、仅系统性改变指令行为粒度（instruction granularity）**的受控数据与实机基准（Sec. I，Table I）。这留下两个关键问题：

1. **跨粒度迁移（Cross-Granularity Transfer）是否对称？** 当测试时指令比训练时更粗（缺少手部/区域/交接细节）或更细（附加执行约束）时，策略任务成功率会如何变化？
2. **任务完成（Task Success）是否等价于指令遵循（Instruction Following）？** 双臂机器人可用多种路径完成同一目标；当策略拿到混合粒度训练后，即使在目标级与执行级指令下都拿到高成功率，它到底是在听从指令改变动作，还是只挑了自己最偏好的默认轨迹完成任务？

## 🔧 核心方法

### 1. 任务设计与双粒度配对指令（Sec. II-A–B，Table II–III）

HuGEM 面向桌面双臂灵巧操作（下肢、腰部与头部固定），在 `2,249 cm²` 可达桌面工作空间内划分为 `upper/lower × left/center/right` 共 6 个源区域，设计 4 个任务家族：

| 任务家族 | 物体与目标 | 执行级指令额外指定的细节 | 目标级数 | 执行级变体数 |
|---|---|---|---:|---:|
| **Task 1: object → basket** | 苹果/柿子/桃 → 左蓝篮；洋葱/黄瓜/南瓜 → 右红篮 | 6 源区域、起始手、是否交接（对侧手必交接；中间区域左右皆可）、目标侧及放置手 | 6 | $6 \times (4\times 1 + 2\times 2) = 48$ |
| **Task 2: wiping** | 抹布擦拭电磁炉（左/右）或擦拭对侧 4 块桌面区域 | 电磁炉侧别（2）、抹布源区（4）或被擦区（4）、起始手、必有交接、执行手 | 2 | $2\times 4 + 4 = 12$ |
| **Task 3: pot relocation** | 汤锅在右桌面与左电磁炉之间搬移 | 搬移方向（2）、起始/放置手（左或右，无交接） | 2 | $2 \times 2 = 4$ |
| **Task 4: vegetable → pot** | 洋葱/黄瓜/南瓜放入桌面右锅或电磁炉左锅 | 蔬菜（3）、目标锅位置（2）、4 个对侧源区（固定右手、无交接） | 6 | $3 \times 2 \times 4 = 24$ |
| **合计** | **8 类物体、6 处目标位置** | — | **16** | **88** |

同一条真实示范轨迹同时配对一条**目标级指令**（如 `"pick up the apple and place it in the blue basket."`）与一条**执行级指令**（如 `"pick up the apple on the upper right of the table using the right hand, hand the apple over to the left hand, and place the apple in the blue basket at the left using the left hand."`），使语言粒度可在不改变机器人物理行为的情况下受控切换。

### 2. 真机采集、LeRobot v3.0 格式与统计（Sec. II-C–D，Table IV）

- **硬件与遥操作**：Unitree G1 + 双侧 6-DoF BrainCo Revo 2 五指灵巧手；使用开源 `xr_teleoperate`（v1.5）+ Apple Vision Pro（头显实时视觉回传、腕部 IK 与 `dex-retargeting` 手部映射），主动控制双 7-DoF 臂 + 双 6-DoF 手共 **26 自由度**。
- **数据格式与时基说明**：以 LeRobotDataset v3.0（`lerobot==0.6.1`）存储；`observation.state`（实测关节角）与 `action`（目标关节角）均为 26 维、**60 Hz**；4 路 `640×480` RGB（头显双目 `cam_left_high`/`cam_right_high` + 双腕 `cam_left_wrist`/`cam_right_wrist`）为 **30 Hz**。转换时将 30 Hz 图像复制对齐 60 Hz 控制流，`meta/info.json` 声明 `fps=30`，故 LeRobot 读出的时间戳是真实物理时长的 2 倍（源码 `real_seconds = frames / 60`）。
- **数据集规模（33,365 条 / 76.5 真实小时 / 均值 8.2 s）**：Task 1 共 12,037 条（25.4 h，7.6 s）、Task 2 共 6,685 条（29.8 h，16.0 s）、Task 3 共 5,304 条（9.1 h，6.2 s）、Task 4 共 9,339 条（12.2 h，4.7 s）。全集含 **13,667 条（41.0%）交接示范**、**20,222 条（60.6%）右手先抓示范**，以及 **1,648 条（4.9%）失误恢复示范**；全部轨迹均以成功完成任务终止。

### 3. 双互补真机评测基准与指标（Sec. III-A–C，Eq. 1）

每条测试条件允许**最多 3 次尝试**（每次上限 1 分钟，失败后人工复原场景）；3 次内任一次完成任务即记为该场景成功：

1. **跨粒度迁移测试（Cross-Granularity Transfer，`cross_task_suite.json`）**：4 个任务各取 10 个预定义配置（共 **40 场景**），每个配置分别在目标级和执行级指令下各测一次，考察训练与评测粒度错配时的**任务成功率（TSR）**。
2. **执行级可控性测试（Execution-Level Controllability，`matched_pair_suite.json`）**：从 Task 1 选取 6 种物体 × 2 个源位置 = **12 个固定物理配置**，每个配置测试两条目标相同但执行方式相反的执行级指令（同侧手直接放置 vs 对侧手抓取+交接放置），共 **24 次**执行级评测（并各重复测 2 次目标级指令作对照）。
3. **指标定义**：
   - **TSR（Task Success Rate）**：3 次尝试内完成任务的场景占比。
   - **IFR（Instruction-Following Rate，Eq. 1）**：仅对执行级指令定义，要求任务成功**且**首次成功尝试完整实现了指令规定的全部执行细节（如起始手、交接、源区与目标侧）：
     $$\mathrm{IFR} = \frac{1}{N _ E} \sum _ {i=1}^{N _ E} \Phi _ i$$

### 4. 四种策略训练对照（Sec. IV-A，Eq. 2）

所有策略均从相同的 3B 参数 `nvidia/GR00T-N1.7-3B` 权重微调，动作视界 $H = 16$，冻结视觉编码器与语言模型，仅训练投影器（projector）、扩散动作头（diffusion action head）及特征连接层的 LayerNorm（4× B300 GPU，全局 batch 512，AdamW，$lr = 7\times 10^{-5}$，weight decay $10^{-5}$，3% warmup + 余弦衰减，seed 42）：

- $\pi _ {\mathrm{S}}$（`HuGEM-Goal`）：33,365 对，全用目标级指令，训练 90,000 步；
- $\pi _ {\mathrm{L}}$（`HuGEM-Execution`）：33,365 对，全用执行级指令，训练 90,000 步；
- $\pi _ {\mathrm{M1}}$（`HuGEM-Mixed-1x`）：33,365 对，每条轨迹随机只配一种粒度（约各半），训练 90,000 步（与前两者轨迹与更新次数完全相同）；
- $\pi _ {\mathrm{M2}}$（`HuGEM-Mixed-2x`）：66,730 对，每条轨迹同时配对两条指令，训练 180,000 步（2× 预算，保持相同 epoch 数）。

### 方法流程图（依据论文 Sec. II–IV 与 Fig. 2、Fig. 4）

<div class="mermaid">
flowchart TD
    TEL["Unitree G1 + BrainCo Revo 2 遥操作采集<br/>xr_teleoperate v1.5 + Apple Vision Pro (26 DoF, 60Hz)"] --> RAW["33,365 条真实操作示范 (76.5 h, 4 路 30Hz RGB)"]
    RAW --> PAIR["双粒度配对标注<br/>16 条目标级指令 + 88 条执行级变体"]
    PAIR --> SPLIT1["HuGEM-Goal / Execution / Mixed-1x (33,365 对)"]
    PAIR --> SPLIT2["HuGEM-Mixed-2x (66,730 对, 双倍训练步数)"]
    SPLIT1 --> FT["GR00T N1.7-3B 微调 (冻结 VLM, 训练 Projector+Action Head, H=16)"]
    SPLIT2 --> FT
    FT --> BENCH1["跨粒度迁移基准 (40 场景, cross_task_suite)"]
    FT --> BENCH2["执行级可控性基准 (12 配对=24 评测, matched_pair_suite)"]
    BENCH1 --> MET1["TSR: 对比粒度错配下任务完成率"]
    BENCH2 --> MET2["TSR + IFR: 拆解「完成任务」与「遵从执行细节」"]
</div>

### 源码核验与运行时序图（依据 `scholarchoi-yjchoi/HuGEM` 实读代码）

官方仓库 `scholarchoi-yjchoi/HuGEM` 公开了 **LeRobot v3.0 数据加载示例**、**两套评测协议 JSON 与布局定义**以及 **表 V–VI 的逐次真机试验记录与自动评分测试**（GR00T N1.7 微调训练与推理权重未在该仓库释放）。已实读全部脚本并本地运行 `score_results.py` 与 `test_paper_tables.py`：

<div class="mermaid">
sequenceDiagram
    participant User as 研究者 / 评测者
    participant Loader as examples/load_dataset.py
    participant Val as tools/validate_protocol.py
    participant Trials as protocol/results/trials.csv
    participant Score as tools/score_results.py
    participant Test as tests/test_paper_tables.py

    User->>Loader: summary / batch / pair / mixed2x (--root 本地目录)
    Loader->>Loader: LeRobotDataset(..., video_backend="pyav") + real_seconds(frames/60)
    Loader-->>User: 26D state/action + 4 路 RGB + 配对 goal/execution 指令
    User->>Val: 传入 --goal-root 与 --execution-root
    Val->>Val: 读取 meta/tasks.parquet 与 cross_task/matched_pair JSON
    Val-->>User: 逐场景核验指令、target、hand、requested_handover 一致性
    User->>Score: python tools/score_results.py protocol/results/trials.csv
    Score->>Trials: 按 (suite, policy, instruction_level, scene_id) 聚合前 3 次 attempt
    Score->>Score: 判定 first_success 与 first_success["followed_request"] == "1"
    Score-->>User: 输出各策略 TSR 与 matched_pair IFR
    User->>Test: python tests/test_paper_tables.py
    Test->>Score: 调用 score(load(trials.csv)) 并断言对齐论文 Table V & VI
</div>

## 📊 实验与主要贡献

### 1. 跨粒度迁移测试（Sec. IV-B，Table V）

40 场景跨粒度迁移结果如下（真实机器人每条件最多 3 次尝试）：

| 训练策略 | 目标级测试 TSR (%) | 执行级测试 TSR (%) | 跨粒度表现分析 |
|---|---:|---:|---|
| Goal-level ($\pi _ {\mathrm{S}}$) | 92.5 | 70.0 | 有额外执行细节时仍能保持一定成功率（-22.5 pt） |
| Execution-level ($\pi _ {\mathrm{L}}$) | **27.5** | 80.0 | **严重非对称退化**：缺少执行细节时掉至 27.5%（-52.5 pt） |
| Mixed-1× ($\pi _ {\mathrm{M1}}$) | 85.0 | 82.5 | 同训练预算下两类指令均维持 >82% 成功率 |
| Mixed-2× ($\pi _ {\mathrm{M2}}$)† | **95.0** | **90.0** | 双倍配对与步数后两类指令均达到最高 TSR |

### 2. 执行级可控性测试（Sec. IV-C，Table VI）

在 12 组固定场景 × 2 种相反执行指示（共 24 次评测）下，**高 TSR 并不代表高 IFR**：

| 策略 / 测试指令 | TSR (%) | IFR (%) | 关键发现 |
|---|---:|---:|---|
| Execution-level ($\pi _ {\mathrm{L}}$) / Execution-level | 91.7 | **91.7** | 只要做对就能跟住细节（TSR 与 IFR 一致） |
| Mixed-1× ($\pi _ {\mathrm{M1}}$) / Execution-level | 95.8 | **62.5** | 完成率高，但 33.3 pt 的成功未按指令指定手/交接执行 |
| Mixed-2× ($\pi _ {\mathrm{M2}}$)† / Execution-level | **100.0** | **50.0** | **全部完成任务，但一半违背执行约束**（TSR 最高、IFR 最低） |
| Goal-level ($\pi _ {\mathrm{S}}$) / Goal-level | 100.0 | — | 说明 12 个场景本身在执行难度上并不构成障碍 |
| Mixed-1× / Mixed-2× / Goal-level | 100.0 | — | — |

### 3. 数据集右手偏置与指令遵循退化归因（Sec. IV-D，Fig. 5）

- **左右手拆分揭示偏差**：当执行级指令要求**右手先抓**时，$\pi _ {\mathrm{M1}}$ 与 $\pi _ {\mathrm{M2}}$ 的 IFR 分别为 **91.7%**（11/12）与 **83.3%**（10/12）；一旦指令要求**左手先抓**，两者 IFR 暴跌至 **33.3%**（4/12）与 **16.7%**（2/12），而纯执行级策略 $\pi _ {\mathrm{L}}$ 在左右手先抓上均为 **91.7%**（11/12）。
- **无执行约束时的默认行为**：在目标级指令下，86.1% 的评测以右手抓取开局。
- **局部均衡不够，全局偏置会跨任务泄漏**：尽管 Task 1 配对训练样本本身接近均衡（50.9% 右手开局），但全数据集 **60.6%** 示范以右手开局（尤其 Task 4 全部为右手）。在混合粒度训练下，策略会借助目标级指令的歧义吸收全局动作分布偏好，并在执行级提示出现时仍滑向偏置行为。

## 🧮 具体实例：按 `trials.csv` 复算 TSR、IFR 与右手偏置

以下数字全部依据论文 Table IV、Sec. IV-D 及官方仓库 `protocol/results/trials.csv` 逐条复核与复算（已运行 `python3 tests/test_paper_tables.py` 与统计脚本确认吻合）：

1. **执行级可控性（`matched_pair`，共 24 次评测）的 TSR 与 IFR 拆解**：
   - $\pi _ {\mathrm{M1}}$（`mixed_1x`）在 24 个执行级场景中共成功 23 个，故 $\mathrm{TSR} = 23 / 24 = \mathbf{95.83\% \approx 95.8\%}$；但在首次成功尝试中，12 个右手先抓场景有 **11** 个遵循指令（$11/12 = \mathbf{91.7\%}$），12 个左手先抓场景仅 **4** 个遵循指令（$4/12 = \mathbf{33.3\%}$），因此整体 $\mathrm{IFR} = (11 + 4) / 24 = 15 / 24 = \mathbf{62.5\%}$。
   - $\pi _ {\mathrm{M2}}$（`mixed_2x`）24 个场景全部成功（$\mathrm{TSR} = 24 / 24 = \mathbf{100.0\%}$），但右手先抓遵循 **10/12**（$\mathbf{83.3\%}$）、左手先抓仅遵循 **2/12**（$\mathbf{16.7\%}$），导致 $\mathrm{IFR} = (10 + 2) / 24 = 12 / 24 = \mathbf{50.0\%}$——正好落在「无视手部约束、随机或按偏置选一种方式把物体放进篮子」的水平附近。
   - $\pi _ {\mathrm{L}}$（`execution_only`）无论右手先抓还是左手先抓均为 **11/12**（$\mathbf{91.7\%}$），总体 $\mathrm{TSR} = \mathrm{IFR} = 22 / 24 = \mathbf{91.7\%}$。
2. **LeRobot v3.0 帧率翻倍换算核对**：
   - 全集 4 个任务总时长为 $25.4 + 29.8 + 9.1 + 12.2 = \mathbf{76.5\text{ h}}$（33,365 条、平均 $8.2\text{ s/demo}$）。按实际控制频率 $60\text{ Hz}$ 计，全集约含 $76.5 \times 3600 \times 60 \approx 1.6524 \times 10^7$ 帧；因转成 LeRobot v3.0 时把 $30\text{ Hz}$ 图像复制以匹配 $60\text{ Hz}$ 关节流，而 `meta/info.json` 仍标为 `fps = 30`，故读取出的时间戳时长为真实物理时长的 **2 倍**（约 $153\text{ h}$），源码 `examples/load_dataset.py` 用 `real_seconds(frames) = frames / 60` 还原真实秒数。

## ⚠️ 局限与阅读骨架

结合论文 Sec. V（Limitations）与当前开源交付物状态，边界如下：

1. **形态与任务范围受限**：数据与评测仅覆盖单台固定下肢/腰/头的 Unitree G1 桌面双臂操作与 4 类预定义任务；执行级可控性测试仅在 Task 1 的 12 个配置上进行，结论能否直接推广至全身移动操作或开放环境尚待验证。
2. **单一策略家族验证**：全部微调实验均基于 `GR00T N1.7-3B` 且冻结 VLM 主干，不同架构（或全参数微调、带空间注意力显式监督的策略）在混合粒度下的可控性表现仍需进一步测试。
3. **代码与数据开放边界**：当前 GitHub 仓库已开放数据加载示例、评测协议与 `trials.csv` 全部试次结果，但策略微调训练脚本与权重未公开，且 K-Humanoid Hub 数据集在 `load_dataset.py` 注释中仍标明处于私有受控访问阶段。

### 阅读骨架

1. **问题**：语言指令从「只说目标」变到「指定用哪只手、是否交接」时，策略能否跨粒度泛化？高任务成功率是否意味着真正听懂了执行细节？
2. **方法**：33,365 条真实 G1 遥操作示范配对 16 条目标级 + 88 条执行级指令；分别设计 40 场景跨粒度迁移测试（TSR）与 24 评测匹配对可控性测试（TSR + IFR）。
3. **实验**：执行级策略缺细节时 TSR 骤降至 27.5%；混合粒度策略两头 TSR 都 >82% 甚至 100%，但 IFR 跌至 62.5%/50.0%，症结在于全局 60.6% 右手偏置压倒了左手指令约束。
4. **局限**：限于固定底座 G1 桌面四类任务与 GR00T N1.7 单一模型；开源仓库可完整复现表 V–VI 统计，训练脚本与权重尚未释出。
