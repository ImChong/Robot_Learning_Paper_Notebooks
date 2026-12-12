---
layout: paper
title: "RoboMo: Bridging Humanoid Motion Generation and Whole-Body Dynamics via a Motion-Tracker-Guided Differentiable World Model"
zhname: "RoboMo：通过动作跟踪器引导的可微世界模型桥接人形动作生成与全身动力学"
category: "全身控制"
arxiv: "2612.06159"
original_check: done
original_check_date: 2026-12-12
original_check_scope: "arXiv abs/HTML v1 与 PDF v1（全 12 页：Sec. I–V、式 (1)–(8)、表 I–V、图 1–10）及项目主页 Robo-Mo.github.io 交叉核验；GitHub Robo-Mo/Robo-Mo.github.io 仅含项目主页模板，未发现 RoboMo 开源代码仓库，未运行仿真/实机复现"
---

# RoboMo: Bridging Humanoid Motion Generation and Whole-Body Dynamics via a Motion-Tracker-Guided Differentiable World Model
**仅满足运动学合理性的生成动作，上机后仍容易因动力学不可行而跌倒。RoboMo 在 1/4 时序压缩的运动 VAE 潜空间中用掩码条件扩散统一「生成与长时序过渡补全」，并引入由底层跟踪策略 GRIT 引导的可微世界模型做闭环动力学展开与截断反向传播（TBPTT 2.56 s），将跟踪误差直接回传给生成器，在 Unitree G1 上实现文本与音乐驱动的稳定长时序全身控制。**

> 📅 总结日期：2026-12-12
>
> 🏷️ 板块：04 Loco-Manipulation and WBC · 全身控制 · 条件动作生成 · 可微世界模型 · 长时序运动合成
>
> 🔁 独立模块轮转：14_Human_Motion → **04_Loco-Manipulation_and_WBC** → 05_Locomotion

## 📋 基本信息

| 项目 | 内容 |
|---|---|
| **中文标题** | RoboMo：通过动作跟踪器引导的可微世界模型桥接人形动作生成与全身动力学 |
| **英文标题** | RoboMo: Bridging Humanoid Motion Generation and Whole-Body Dynamics via a Motion-Tracker-Guided Differentiable World Model |
| **作者** | Chenhui Dong、Zhipeng Wang（通讯作者）、Haozhe Xu、Wenhao Feng、Yifei Zhao、Yanmin Zhou、Bin He |
| **机构** | 同济大学（智能自主系统前沿科学中心 / 自主智能无人系统全国重点实验室 / 智能科学与技术学院 / 电子与信息工程学院）· 上海人工智能实验室 |
| **发布时间** | 2026-12-03（arXiv v1） |
| **发表/版权说明** | arXiv 预印本（`arXiv:2612.06159v1 [cs.RO]`，未标注会议/期刊录用信息） |
| **论文** | [arXiv 摘要](https://arxiv.org/abs/2612.06159) · [HTML v1](https://arxiv.org/html/2612.06159v1) · [PDF v1（12 页）](https://arxiv.org/pdf/2612.06159) |
| **项目主页** | [Robo-Mo.github.io](https://Robo-Mo.github.io) |
| **开源源码** | 截至 2026-12-12 未发现 RoboMo 开源代码仓库（`github.com/Robo-Mo/Robo-Mo.github.io` 仅包含项目主页网页模板；底层依赖的重定向工具 GMR 与跟踪策略 `mrzuang/GRIT_teleop_deploy` 为外部组件），故不绘制源码运行时序图 |
| **原文核验** | **done（2026-12-12）**：已核对 arXiv 摘要页、通读官方 PDF v1 全 12 页与 HTML v1（Sec. I–V、式 (1)–(8)、表 I–V、图 1–10）及项目主页 `Robo-Mo.github.io`；确认无公开 RoboMo 源码仓库，未运行仿真/实机复现 |

## 🎯 一句话总结

针对现有条件式人形动作生成器「只管运动学、不管动力学执行」以及「长时序拼接不连贯」的两大痛点，**RoboMo** 在 1/4 时间分辨率的运动 VAE 潜空间内，通过**掩码条件扩散**把单段生成与邻段过渡补全统一到同一模型中；同时借鉴 SuperMimic 思路构建**动作跟踪器引导的可微世界模型**，以 11 帧历史状态、当前动作与 14 帧参考窗口自回归预测底层策略 GRIT 的闭环执行轨迹，将物理跟踪误差通过 `2.56 s` 窗口的截断反向传播（TBPTT）与扩散时间步自适应权重 $\lambda _ {\text{phy}}^{(t)} = \bar{\alpha}_t$ 回传给生成器，在无需任务级 RL 后训练的前提下，将文本/音乐驱动动作在 Isaac Gym 与 MuJoCo 中的跟踪成功率分别提升至 **99.16% / 98.91%**（文本）和 **92.79% / 91.89%**（音乐），并完成 Unitree G1 实机部署。

## ❓ 研究问题

1. **高层生成器与底层控制器脱节**：现有分层系统通常独立训练动作生成器与跟踪策略，生成器仅依赖重定向人类动捕数据学习运动学分布，缺乏真实闭环执行反馈，导致生成的高动态动作（如连续踢腿、下蹲起身、街舞）在物理仿真或真机上失稳跌倒（Sec. I, II-B）。
2. **传统物理仿真不可微与长时序接触梯度不稳定**：标准仿真器难以直接向生成器回传梯度；而直接对多体接触动力学做长时程可微反向传播，又会因非光滑接触跳变和误差累积引发梯度爆炸或有偏估计（Sec. I）。
3. **短片段数据集难以直接支撑长时序连贯生成**：HumanML3D 等训练语料以短片段为主（平均 `7.1 s`），直接生成长序列容易在动作切换处出现生硬跳变或语义退化，简单的线性插值（Lerp）则脱离真实运动分布（Sec. I, IV-D）。

## 🔧 核心方法

### 1. 模态条件编码与潜空间掩码扩散（Sec. III-A, III-B）

- **多模态条件表征**：文本分支采用冻结的 **CLIP ViT-B/32** 提取词元级语义特征并经 MLP 投影到生成空间；音乐分支拼接声学特征 **MFCC**（$f_M$）、音高旋律特征 **Chroma CENS**（$f_C$）与节奏节拍特征 **Onset/Beat**（$f_B$），构成 $C _ {\text{music}} = [f_M; f_C; f_B]$。
- **运动 VAE 压缩**：利用 1D 卷积编码器 $E$ 经过两级时间下采样将动作序列压缩至约 **1/4** 原始时间分辨率，经重参数化 $z_0 = \mu + \sigma \odot \epsilon$ 得到紧凑潜表示。
- **掩码条件扩散统一生成与预测**：引入二值时间掩码 $M$（$M_t=0$ 表示已知上下文，$M_t=1$ 表示待去噪预测）。去噪网络 $\epsilon_\theta(z_t, t, c, z_0^{\text{known}}, M)$ 接收加噪潜变量 $z_t$、已知上下文 $z_0^{\text{known}} = (1-M) \odot z_0$、扩散步 $t$、条件 $c$ 与掩码 $M$。当 $M \equiv 1$ 时执行完整条件生成；训练时引入随机掩码模式，使同一网络同时具备条件生成与上下文过渡补全能力。

### 2. 动作跟踪器引导的可微世界模型（Sec. III-C）

- **数据采集**：先用 **GMR** 将人类动作重定向为 Unitree G1 参考轨迹，再在物理仿真器（Isaac Gym / MuJoCo）中由通用全身跟踪策略 **GRIT** 执行，记录闭环状态转移轨迹作为监督数据。
- **架构与自回归训练**：借鉴 SuperMimic 的多步自回归世界模型范式并显式加入参考动作窗口输入。世界模型 $f_\omega$ 输入 **11 帧历史状态** $s _ {t-10:t}$、**当前动作** $a_t$ 与 **14 帧参考动作窗口** $g _ {t:t+13}$，预测机器人本体坐标系下的状态增量 $\Delta s_t$，再解析积分得到下一状态 $\hat{s} _ {t+1}$。训练采用 $k = 32$ 步递归自回归展开，最小化多步状态预测均方误差 $L _ {\text{WM}}(\omega) = \mathbb{E} _ {\tau \sim \rho_D} \left[\frac{1}{k}\sum _ {j=1}^k \|\hat{s}_j - s_j\|^2\right]$。

### 3. 动力学反馈联合优化与长时序合成（Sec. III-D, III-E）

- **物理执行反馈损失**：生成器去噪得到的 $\hat{z}_0$ 经解码器 $D$ 还原为参考轨迹后，输入冻结的可微世界模型做闭环展开，计算参考观测 $\hat{o}_i$ 与世界模型预测执行状态 $o_i$ 之间的加权跟踪误差：

$$L _ {\text{phy}} = \mathbb{E}\left[\frac{1}{N}\sum _ {i=0}^{N-1}\sum _ {m=0}^{D-1} w_m \|\hat{o}_i^{(m)} - o_i^{(m)}\|_2^2\right]$$

- **稳定梯度回传机制**：联合损失包含扩散去噪损失 $L_d$、G1 关节限位与平滑正则项，以及按扩散时间步自适应加权的物理损失 $\lambda _ {\text{phy}}^{(t)} = \bar{\alpha}_t$（高噪声阶段 $t \approx T$ 权重极小，避免噪声参考误导动力学优化），辅以课程学习逐步引入物理约束；针对长序列展开的梯度爆炸风险，采用 **2.56 s 窗口的截断反向传播（TBPTT）**。
- **长时序任务分解与过渡拼接**：将长文本指令分解为子指令 $P = \{p_i\} _ {i=1}^K$ 并独立生成局部潜序列 $\{z_i\} _ {i=1}^K$；随后对相邻段构造中间未知掩码 $M = [0,\dots,0, 1,\dots,1, 0,\dots,0]$，由同一扩散模型基于前后上下文补全过渡段 $z _ {i \to i+1}^{\text{trans}}$，最终按时间拼接得到连续长序列 $Z _ {\text{long}} = z_1 \oplus z _ {1\to 2}^{\text{trans}} \oplus z_2 \oplus \cdots \oplus z_K$。

### 方法流程图（依据论文 Sec. III-A–E 与 Fig. 2–3）

<div class="mermaid">
flowchart TD
    A["输入条件 c（文本经 CLIP ViT-B/32 + MLP / 音乐经 MFCC + Chroma CENS + Beat）"] --> B["潜空间掩码扩散去噪 ε_θ(zt, t, c, z0_known, M)"]
    C["动作 VAE 编码器 E（1D 卷积 1/4 下采样）"] --> B
    B --> D["动作 VAE 解码器 D 输出机器人参考轨迹"]
    D --> E["运动学约束（G1 关节限位 + 平滑正则）"]
    D --> F["可微世界模型 f_ω（输入 11 帧状态 + 动作 + 14 帧参考窗口）"]
    F --> G["自回归闭环执行展开（预测增量 Δst 积分得执行状态）"]
    G --> H["物理执行损失 L_phy（时间步权重 α_bar_t + 2.56s TBPTT 回传）"]
    H --> B
    B --> I["长时序合成：子指令生成 {zi} + 掩码 [0..0, 1..1, 0..0] 补全过渡段"]
    I --> J["底层跟踪策略 GRIT 执行（Isaac Gym / MuJoCo / Unitree G1 实机）"]
</div>

## 📊 实验与主要结论

实验以 **Unitree G1** 为平台，在 **HumanML3D**（文本到动作，剔除短于 `2 s` 及非平面/不可实现接触片段）与 **AIST++ + FineDance**（音乐到舞蹈）上评测，并对比 **AR-based Diffusion**、**PriorMDM** 及消融变体 **w.o. Physical Guidance**、**w.o. Latent Mask / w. Lerp**（Sec. IV-A–D）：

### 1. 文本驱动生成与物理执行（Table I & Table II）

| 方法 | FID ($\downarrow$) | Div ($\rightarrow$) | R-Precision ($\uparrow$) | MM-dist ($\downarrow$) | Isaac Gym Succ ($\uparrow$) | Isaac Gym $E _ {\text{mpjpe}}$ ($\downarrow$) | MuJoCo Succ ($\uparrow$) | MuJoCo $E _ {\text{mpjpe}}$ ($\downarrow$) |
|---|---|---|---|---|---|---|---|---|
| **Dataset** | 0.00 | 4.837 | 0.758 | 3.452 | — | — | — | — |
| **AR-based Diffusion** | 1.457 | 4.923 | 0.743 | 3.561 | 92.80% | 39.59 mm | 93.22% | 40.08 mm |
| **PriorMDM** | 0.562 | 5.002 | 0.805 | 3.421 | 94.89% | 39.94 mm | 95.39% | 38.76 mm |
| **w.o. Physical Guidance** | — | — | — | — | 95.14% | 37.77 mm | 95.90% | 36.36 mm |
| **RoboMo（本文）** | **0.561** | 4.957 | **0.829** | **3.404** | **99.16%** | **35.00 mm** | **98.91%** | **33.34 mm** |

- 在全球根位置误差 $E _ {\text{mgrp}}$ 上，RoboMo 相比无物理引导消融从 `312.62 mm` 降至 **213.44 mm**（Isaac Gym）和从 `283.69 mm` 降至 **214.51 mm**（MuJoCo）。

### 2. 音乐驱动舞蹈与物理执行（Table III & Table IV）

| 方法 | FID ($\downarrow$) | Div ($\rightarrow$) | BAS ($\uparrow$) | Isaac Gym Succ ($\uparrow$) | Isaac Gym $E _ {\text{mpjpe}}$ ($\downarrow$) | MuJoCo Succ ($\uparrow$) | MuJoCo $E _ {\text{mpjpe}}$ ($\downarrow$) |
|---|---|---|---|---|---|---|---|
| **Dataset** | 0.000 | 7.603 | 0.241 | — | — | — | — |
| **AR-based Diffusion** | 184.826 | 13.462 | **0.237** | 40.54% | 172.66 mm | 44.14% | 165.45 mm |
| **PriorMDM** | 43.730 | 8.285 | 0.220 | 87.39% | 70.74 mm | 85.59% | 62.36 mm |
| **w.o. Physical Guidance** | — | — | — | 88.29% | 85.03 mm | 84.69% | 82.20 mm |
| **RoboMo（本文）** | **34.065** | **7.882** | 0.221 | **92.79%** | **57.22 mm** | **91.89%** | **58.63 mm** |

### 3. 长时序过渡质量与实机部署（Table V & Fig. 4, 6, 7, 9, 10）

- **长时序过渡评测（1 s 上下文 + 2 s 过渡 + 1 s 上下文）**：在文本到动作上，RoboMo 的过渡 FID 为 **0.287**（PriorMDM `0.368`，线性插值 `w. Lerp` `0.525`），DIV **2.734** 最接近真值 `2.908`；在音乐到舞蹈上，过渡 $\text{FID}_k$ 为 **16.553**（PriorMDM `17.239`，`w. Lerp` `31.398`），DIV **5.441** 最接近真值 `6.796`。
- **世界模型精度与实机验证**：自回归世界模型在文本任务上 MSE 全程低于 **0.019**（Fig. 4），在更高动态的舞蹈任务上 MSE 全程低于 **0.023**（Fig. 7）。在 **Unitree G1** 实机上成功完成跑步、摆臂、跳跃、转身、后退行走、连续踢腿、下蹲以及未见过的 Hip-hop / House / Breaking 舞蹈与长时序组合动作（Fig. 6, 9, 10）。

## 🧮 具体实例：一次「站立→下蹲/踢腿」参考生成如何走通可微动力学反馈？

结合论文 Sec. III-B–D 与表 II 的真实参数与对照数据，拆解 RoboMo 从文本到可执行轨迹的数值链路：

1. **潜空间压缩与掩码条件去噪**：一段平均 `7.1 s` 的文本描述经冻结 CLIP ViT-B/32 与 MLP 映射为条件向量；运动 VAE 通过两级 1D 卷积下采样将动作序列压至 **1/4** 时间分辨率。若为单段生成，令掩码 $M \equiv 1$；若为长序列中两段持续超过 `5 s` 的动作衔接，则固定前后各 `1 s` 上下文（$M=0$），仅对中间 `2 s` 过渡区间设 $M=1$。
2. **世界模型闭环展开（11 帧历史 + 14 帧参考）**：解码后的参考轨迹进入训练好的世界模型 $f_\omega$（此前已在 GMR + GRIT 采集的轨迹上经过 $k = 32$ 步自回归训练）。在每一仿真步，世界模型读取连续 **11 帧**机器人状态 $s _ {t-10:t}$、当前动作 $a_t$ 与 **14 帧**未来参考窗口 $g _ {t:t+13}$，预测本体坐标系增量 $\Delta s_t$ 并积分出闭环执行状态，整个展开过程在文本任务上保持 MSE **< 0.019**。
3. **时间步自适应物理反馈与 TBPTT 截断**：在反向扩散第 $t$ 步，物理执行误差 $L _ {\text{phy}}$ 乘以权重 $\lambda _ {\text{phy}}^{(t)} = \bar{\alpha}_t$——当 $t$ 接近总步数 $T$（纯噪声阶段）时 $\bar{\alpha}_t \approx 0$，防止无意义动作主导梯度；当 $t \to 0$（接近清晰动作）时 $\bar{\alpha}_t \to 1$，将全身跟踪误差通过 **2.56 s** TBPTT 窗口回传给去噪网络。对比表 II 中去掉物理引导的 `w.o. Physical Guidance` 消融：在完全相同的 GRIT 跟踪策略下，加入该反馈使 Isaac Gym 成功率从 **95.14%** 提至 **99.16%**（+4.02 个百分点），全局根位置误差从 **312.62 mm** 降至 **213.44 mm**（下降 **31.7%**），避免了「视觉上像踢腿或跪姿、但重心偏移导致实机倾倒」的失效模式。

## ⚠️ 局限与阅读骨架

- **研究问题**：如何使高层文本/音乐条件生成器产出的全身动作既满足长时序连贯性，又符合底层人形跟踪策略的闭环动力学可行域？
- **核心方法**：1/4 压缩运动 VAE 潜空间掩码扩散（统一单段生成与上下文过渡补全） + 基于 GRIT 执行数据的自回归可微世界模型（11 帧状态 + 14 帧参考窗口，$k=32$ 步展开） + $\lambda _ {\text{phy}}^{(t)}=\bar{\alpha}_t$ 与 `2.56 s` TBPTT 物理反馈优化。
- **实验结果**：文本生成 R-Precision `0.829`、Isaac Gym / MuJoCo 跟踪成功率 `99.16% / 98.91%`；音乐舞蹈 FID `34.065`、跟踪成功率 `92.79% / 91.89%`；长时序过渡 FID 优于 PriorMDM 与线性插值，并在 Unitree G1 实机完成跑跳踢腿与多种舞种控制。
- **主要局限**：
  1. **强依赖固定底层跟踪器与平滑地形假设**：世界模型针对特定底层策略（GRIT）和平面地面上的动作数据学习，数据预处理阶段已过滤短于 `2 s` 及非平面/不可实现接触的动作（Sec. IV-A1），跨策略或复杂非结构地形的迁移仍受限。
  2. **缺乏交互与环境感知闭环**：当前条件输入仅限文本指令与音乐音频，未接入视觉/触觉环境感知以处理避障或物体操纵交互；且音乐任务上的节拍对齐得分（BAS `0.221`）略低于自回归基线（`0.237`，Table III）。
  3. **代码尚未开源**：截至核验日期仅公开项目主页，训练与世界模型细节需待官方后续释出方能完全复现。
