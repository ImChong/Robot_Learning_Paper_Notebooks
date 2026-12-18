---
layout: paper
title: "AgentMimic: Cross-Embodiment Transfer for Humanoid Whole-Body Control with Agentic Weight Editing"
zhname: "AgentMimic：基于智能体权重编辑的跨本体人形机器人全身控制迁移"
category: "Sim-to-Real"
arxiv: "2612.12289"
original_check: done
original_check_date: 2026-12-18
original_check_scope: "arXiv abs 页面与官方 HTML v1 / PDF v1 全文（Sec. I–VIII、Tables 1–8、Figs. 1–6、Appendix VIII-A~E）通读核验；同步核查官方项目页 agentmimic.github.io 与官方源码仓库 jasoon-chen/AgentMimic（README.md、scripts/build_h2_policy.py、agentmimic/edits/h2_release.py、context.py 及 prompts/）；未在本地下载 ONNX 模型或运行真机/MuJoCo 仿真"
---

# AgentMimic: Cross-Embodiment Transfer for Humanoid Whole-Body Control with Agentic Weight Editing
**无需梯度训练、目标机器人数据或原训练管线，通过由网络、研究、编辑与 Sim-to-Real 四个大模型智能体组成的闭环直接读写预训练全身控制器的网络权重，仅修改 7.1% 原始参数即可将 Unitree G1 上的 SONIC 与 SuperMimic 零训练迁移至体型差异巨大的 Unitree H2（归一化回报 0.162 → 0.795）并完成真机部署。**

> 📅 总结日期：2026-12-18
>
> 🏷️ 板块：10 Sim-to-Real · 跨本体迁移 · 智能体权重编辑 · 全身运动跟踪 · 零梯度训练
>
> 🔁 独立模块轮转：09_State_Estimation → **10_Sim-to-Real** → 11_Simulation_Benchmark

## 📋 基本信息

| 项目 | 内容 |
|---|---|
| **中文标题** | AgentMimic：基于智能体权重编辑的跨本体人形机器人全身控制迁移 |
| **英文标题** | AgentMimic: Cross-Embodiment Transfer for Humanoid Whole-Body Control with Agentic Weight Editing |
| **作者** | Jason Chen\*、Toan Nguyen\*、Yue Wang†、Daniel Seita† |
| **机构** | University of Southern California（南加州大学） |
| **发布时间** | 2026-12-08（arXiv v1 提交） |
| **论文** | [arXiv](https://arxiv.org/abs/2612.12289) · [PDF v1](https://arxiv.org/pdf/2612.12289) · [HTML v1](https://arxiv.org/html/2612.12289v1) |
| **项目主页** | [agentmimic.github.io](https://agentmimic.github.io/) |
| **代码** | [jasoon-chen/AgentMimic](https://github.com/jasoon-chen/AgentMimic)（已开源：含 5 份智能体提示词 `prompts/`、SONIC→H2 权重编辑实现 `agentmimic/edits/` 与构建脚本 `scripts/build_h2_policy.py`） |
| **原文核验** | **done（2026-12-18）**：已核对 arXiv 摘要页、通读官方 HTML v1 与 PDF v1 全文（Sec. I–VIII、Tables 1–8、Figs. 1–6、Appendix VIII-A~E），并克隆核验官方项目页与 `jasoon-chen/AgentMimic` 源码链路；未在本地下载外部 ONNX 权重或复现真机/仿真实验 |

## 🎯 一句话总结

针对人形机器人全身运动跟踪控制器（WBC）难以直接跨本体复用、而重新训练或 RL 微调既耗算力又难以解释的问题，**AgentMimic** 让四个大模型智能体在共享实验日志与 MuJoCo 仿真闭环中分析结构性动力学/运动学失配并直接编写权重编辑程序 $\theta' = \mathcal{E}(\theta)$，在不做任何梯度更新的情况下将 G1 预训练策略成功迁移至 H2、R1 与 T1，并在 H2 真机上稳定运行动态技能。

## ❓ 研究问题

现有跨本体全身控制方法主要面临三类瓶颈（Sec. I–II、Table 1）：

1. **单机策略直接迁移失效**：如 SONIC 与 SuperMimic 均针对单一机器人（Unitree G1）的观测/动作空间与动力学特性训练。按关节名直接映射到体型、质量、关节序与驱动极限显著不同的目标机器人（如 Unitree H2：高 1.83 m、重 75.6 kg，对比 G1 的 1.32 m、35.1 kg）时，策略几乎立即跌倒（SONIC 直接迁移归一化回报仅 0.162）。
2. **从头训练与跨本体联合训练代价高昂**：为每台新机器人重训会丢弃预训练策略已学到的全身平衡与协调先验；而跨本体联合训练（如 XHugWBC）主要面向基础行走且修改单机需重训共享模型。
3. **基于梯度的迁移缺乏可解释性**：如 Any2Any 与 TRACE 仍需在目标机器人上运行强化学习微调，无法把真机或仿真失败精确归因到具体网络变化，难以复用跨本体经验。

## 🔧 核心方法

AgentMimic 将跨本体迁移形式化为寻找显式权重编辑算子 $\mathcal{E} = \mathcal{E}_K \circ \cdots \circ \mathcal{E}_1$，使得编辑后的策略 $\theta' = \mathcal{E}(\theta)$（允许修改选定层 $\theta_c \subset \theta$ 并插入新层）在目标机器人上最大化运动跟踪期望回报 $J(\theta) = \mathbb{E}[\sum _ {t=0}^{T-1} r _ {t+1}]$，全程**不使用任何梯度训练**（Sec. III–IV）。

### 1. 四智能体闭环与共享日志 $\mathcal{L}$

所有智能体基于前沿大模型（实验采用 Claude Sonnet 5.5 与 Claude Opus 5.5，停滞后切换更高推理预算的 Claude Fable 5.2），通过统一的共享日志 $\mathcal{L}$ 协作，仅在 190 条 LaFAN1/AMASS 调优动作片段上迭代（Sec. IV–V、Appendix VIII-B）：

- **Network Agent（网络智能体）**：率先检查 $\pi_\theta$ 的网络结构（如 SONIC 的编码器-潜在运动 token-解码器 vs SuperMimic 的直接映射），选定允许修改的最小层集合 $\theta_c$ 与可插层位置；每次发布新版本后还会尝试回退部分编辑以保持改动极简。
- **Study Agent（研究智能体，Lead + 并行 Workers）**：围绕 $\theta_c$ 提出可证伪假设（claim），**运行仿真前必须先把数值预测写入 $\mathcal{L}$**，随后在 MuJoCo 批量仿真中做至少 8 次重复 rollout 对照验证，只有效应大于重复方差时才标记为 `verified`（`refuted` 同样保留在日志中）。
- **Edit Agent（编辑智能体）**：将已验证假设转化为显式 Python 权重编辑程序 $\theta_k = \mathcal{E}_k(\theta _ {k-1})$（新层权重由双机运动学解析计算或对采样关节角做最小二乘拟合，绝不用轨迹数据训练）。若新版本在跌倒次数与跟踪误差的配对测试中未严格优于当前最佳，则被拒绝并把所依赖的假设退回 Study Agent 复测。
- **Sim-to-Real Agent（迁移智能体）**：在摩擦、质量、关节零偏、外力推扰、传感噪声与控制延迟的域随机化下对候选版本做压力测试（并同步在 TRACE 提供的闭环连杆踝关节 H2 模型上复核），可调整腿部 PD 增益（显式标注为 gain change），并将随机化下观察到的跌倒作为新假设写回 $\mathcal{L}$。

### 2. SONIC 从 G1 到 H2 的关键编辑（Table 7、Fig. 4）

最终发布的 H2 控制器**仅修改了 7.1% 的原始权重**，核心保留编辑包括（Sec. V-B、Appendix VIII-D）：

1. **参考系与动态相似增益（Reference frame & gains）**：近似对齐髋轴并部分锚定参考动作到当前姿态，按两机质量与尺寸比缩放腿部 PD 增益。
2. **精确髋/踝运动学映射（Exact hip & ankle maps）**：发现 H2 髋俯仰轴相对 G1 倾斜 $30^\circ$，且踝关节串联顺序相反（G1 为 pitch→roll，H2 为 roll→pitch），在编码器输入、解码器输入/输出（含 10 帧历史关节）插入基于双机模型采样关节角最小二乘拟合的映射层（仅解码器末层映射无效，因首层仍按 H2 轴读取输入；双端映射使跌倒率从 22.9% 降至 7.8%）。
3. **前倾修正（Lean correction）**：插入 4 层编码器旁路，当 H2 单腿慢速支撑且前倾时将参考根姿态向后偏置 $0.15\text{ rad}$（验证集跌倒从 114/1800 降至 101/1800）。
4. **踝阻尼与滚转偏置（Ankle damping & roll offset）**：踝俯仰阻尼乘 1.25；解码器末层偏置对双腿施加相反符号的 $0.06\text{ rad}$ 踝滚转偏置（实验验证该增益依赖解码器从上一帧动作历史中读取到该偏置）。
5. **时间尺度缩放（Time scaling）**：按两机腿长比平方根（`1.1976`）拉长编码器前瞻窗口并缩放参考速度。

### 方法流程图（依据论文 Fig. 2 与 Sec. IV）

<div class="mermaid">
flowchart TD
    SRC["预训练源机器人 WBC pi_theta<br/>(Unitree G1: SONIC / SuperMimic)"] --> NET["1. Network Agent<br/>检视架构并划定最小可编辑层 theta_c 与插层点"]
    NET --> LOG[("共享日志 L<br/>记录假设 / 预测 / 编辑 / 失败")]
    LOG --> STUDY["2. Study Agent (Lead + Workers)<br/>先写数值预测 -> MuJoCo 批量对照 (>=8 次重复)"]
    STUDY -->|"verified 假设"| EDIT["3. Edit Agent<br/>编写无梯度权重编辑程序 theta_k = E_k(theta_k-1)"]
    EDIT -->|"配对评估未通过"| STUDY
    EDIT -->|"优于当前最优 (190 条调优片段)"| S2R["4. Sim-to-Real Agent<br/>域随机化 + 控制延迟 + 闭环连杆模型压测"]
    S2R -->|"新失败转为新假设"| LOG
    S2R -->|"调整腿部 PD 增益并验证通过"| REL["发布目标机器人策略 pi_theta'<br/>(H2 仅改动 7.1% 原权重)"]
</div>

### 源码核验与运行时序图（依据 `jasoon-chen/AgentMimic` 实读代码）

已在官方开源仓库 `jasoon-chen/AgentMimic` 中核对构建与提示词完整链路：
- 智能体提示词：`prompts/` 目录下包含 `shared.md`、`network_agent.md`、`study_agent_lead.md`、`study_agent_worker.md`、`edit_agent.md`、`sim_to_real_agent.md`，与论文 Appendix VIII-B 一一对应。
- 构建入口：`scripts/build_h2_policy.py` 读取 G1/H2 的 MuJoCo XML 与 NVIDIA `GEAR-SONIC` ONNX 编码器/解码器权重，初始化 `TransferContext`（`agentmimic/edits/context.py`），调用 `build_h2_policy(context)`（`agentmimic/edits/h2_release.py`）依次执行全部 7 步权重与增益编辑，最终导出 `outputs/h2_policy.npz` 与 `outputs/h2_gains.json` 并打印参数总量与 SHA-256 摘要。

<div class="mermaid">
sequenceDiagram
    participant CLI as scripts/build_h2_policy.py
    participant Assets as agentmimic.assets & sonic
    participant Ctx as TransferContext (context.py)
    participant Release as build_h2_policy (h2_release.py)
    participant Edits as agentmimic.edits.*

    CLI->>Assets: asset_paths() & compiled_robots() 加载 G1/H2 XML
    CLI->>Assets: load_sonic_weights(encoder.onnx, decoder.onnx)
    CLI->>Ctx: TransferContext(g1, h2, compiled, original_weights)
    CLI->>Release: build_h2_policy(context, H2_RELEASE)
    Release->>Edits: apply_reference_frame(context, frame)
    Release->>Edits: apply_exact_hip_map(..., leg_ref_scale, hip_pitch_reading)
    Release->>Edits: apply_exact_ankle_map(..., ankle_history_frames=10)
    Release->>Edits: apply_lean_correction(..., lean_back=0.15)
    Release->>Edits: apply_ankle_damping(context, 1.25)
    Release->>Edits: apply_ankle_roll_offset(..., 0.06)
    Release->>Edits: apply_time_scaling(..., 1.1976, 1.1976)
    Release->>Ctx: target_robot_with_gains()
    Release-->>CLI: 返回编辑后 weights 与 robot
    CLI->>Assets: save_weights(h2_policy.npz) & save_gains(h2_gains.json)
</div>

## 📊 实验与主要贡献

所有最终评测均在智能体从未见过的 **67,953 条保留测试动作** 上一次性运行（MuJoCo 仿真，含名义与随机化物理，Sec. V）。

### 1. Unitree G1 → H2 仿真主结果（Table 2）

| 方法 | 是否在 H2 上训练 | Body Pos. | Body Ori. | Body Lin. Vel. | Body Ang. Vel. | Root Pos. | Root Ori. | 归一化回报 $\bar{J}\uparrow$ |
|---|---|---|---|---|---|---|---|---|
| SONIC Direct Transfer | 否 | 0.250 | 0.126 | 0.125 | 0.143 | 0.043 | 0.122 | 0.162 |
| Any2Any | 是（RL 微调） | 0.648 | 0.412 | 0.494 | 0.562 | 0.085 | 0.312 | 0.503 |
| Single LLM Agent | 否 | 0.874 | 0.613 | 0.652 | 0.747 | 0.125 | 0.423 | 0.687 |
| SuperMimic | 是（从头训练） | 0.873 | 0.604 | 0.681 | 0.791 | 0.125 | **0.463** | 0.708 |
| TRACE | 是（蒸馏+RL） | 0.917 | 0.675 | 0.739 | 0.801 | 0.228 | 0.431 | 0.758 |
| **AgentMimic (Ours)** | **否（零梯度）** | **0.925** | **0.705** | **0.790** | **0.845** | **0.255** | 0.455 | **0.795** |

- **跨控制器与跨本体泛化（Tables 4–5、Sec. VI）**：
  - 将 **SuperMimic** 从 G1 迁移至 H2，直接迁移回报 0.122，AgentMimic 提升至 **0.781**（超过在 H2 上从头训练的 SuperMimic 0.708）。
  - 将 **SONIC** 迁移至 **Unitree R1**，直接迁移 0.432 → AgentMimic **0.725**（超过 R1 上训练的 SuperMimic 0.695）；迁移至跨厂商 **Booster T1**（验证集），0.056 → 0.382（受限于 T1 仅 25 Nm 的髋滚转力矩上限）。
- **消融与规模规律（Table 3、Fig. 6、Sec. VI）**：
  - **Network Agent 消融（1,800 次验证 rollout）**：未编辑 1,672 次跌倒；人工固定可编辑层最好为 93 次跌倒；Network Agent 自动选层降至 **62 次**。
  - **数据与 Token 效率**：调优片段从 50 增至 100k 时回报几乎持平（说明编辑修正的是跨动作共享的本体失配）；前 14% 的 token（216M）即把回报从 0.16 拉升至 0.77，1,549M token 时达 0.795。
  - **VLA 解码器热替换**：冻结 G1 上训练的 HuGe VLA，仅将 SONIC 解码器替换为 AgentMimic 编辑后的 H2 解码器，在 HumanoidArena 两项任务上取得 25.0% 成功率（G1 原生为 65.0%）。
  - **随机初始化对照**：无预训练权重时网络 1 秒内跌倒（0.032），40 小时后智能体放弃神经网络转而手写黑盒搜索平衡控制器（0.479），证明预训练控制先验不可或缺。
- **真机部署（Sec. V-C、Fig. 3）**：编辑后的 SONIC 策略成功部署于物理 **Unitree H2**，完成行走、深蹲、单腿交替平衡、舞蹈、高位踢腿与单腿跳等动态动作。

## 🧮 具体实例：H2 跨本体比例换算与 Table 2 归一化回报验算

以文中 Unitree G1（源）迁移至 Unitree H2（目标）为例，按 Appendix VIII-C 与 VIII-E 的真实参数走一遍核心数值：

1. **物理尺度与时间缩放（Table 8 & `h2_release.py`）**：G1 站高 $1.32\text{ m}$、体重 $35.1\text{ kg}$；H2 站高 $1.83\text{ m}$、体重 $75.6\text{ kg}$。身体高度比约 $1.83 / 1.32 \approx 1.386$，对应腿长比平方根约为 $1.20$（`H2_RELEASE.time_scale = 1.1976`），因此编码器前瞻帧步长与参考速度均按该比例放大。此外，H2 髋俯仰轴前倾 $30^\circ$ 且踝关节顺序为 roll→pitch（G1 为 pitch→roll），直接映射关节角必然产生姿态误差。
2. **归一化跟踪回报验算（Eq. in Table 6）**：评测使用 6 项高斯核加权跟踪奖励（Body Pos/Ori/LinVel/AngVel 权重各 $1.0$，Root Pos/Ori 权重各 $0.5$），单步最大总奖励为 $1.0\times 4 + 0.5\times 2 = 5.0$，故归一化回报为 $\bar{J} = \frac{1}{5T}\sum _ {t=0}^{T_f-1} r_t$。将 Table 2 中 AgentMimic 的 6 项均值相加并除以 5：
   $$\frac{0.925 + 0.705 + 0.790 + 0.845 + 0.255 + 0.455}{5} = \frac{3.975}{5} = 0.795$$
   与 Table 2 报告的 `0.795` 完全一致。

## ⚠️ 局限与未来方向

1. **物理硬件上限不可逾越（Appendix VIII-A）**：权重编辑无法突破目标机器人的电机力矩极限。例如 H2 在跳跃（31% 跌倒）、格斗（20%）和跑步（20%）上的剩余跌倒主要源自单腿深蹲支撑时踝俯仰力矩触顶（将仿真踝俯仰力矩上限翻倍后，6 个最难动作上的跌倒从 22/48 降至 2/48）；Booster T1 则受限于 25 Nm 的髋滚转力矩上限。
2. **算力/Token 成本与并行瓶颈**：单次完整迁移消耗高达约 1.55B token 且依赖专有大模型（结果非确定性，论文每组仅报告单次运行）；同时每轮编辑必须等待前序发布与仿真测试，并行扩展性受限。
3. **能力上界受限于智能体先验知识**：当智能体耗尽对控制理论与神经网络结构的改进想法后，性能提升趋缓；对已充分优化的同本体策略（G1 上直接编辑 SONIC）提升空间有限（0.693 → 0.707）。
