---
layout: paper
title: "Design and Control of an Open-Source Biped under Intrinsic Structural Compliance"
zhname: "具有内在结构柔顺性的开源双足机器人设计与控制"
category: "Hardware Design"
arxiv: "2612.35944"
original_check: done
original_check_date: 2027-01-02
original_check_scope: "通读 arXiv PDF v1 全 6 页并对照官方 HTML v1，核查作者项目页、12c1460 的 ROS 2 控制与策略执行、113bc2e 的 PPO 训练入口及循环。未核实论文 APG 实现和表 II 的完整复现实验配置"
---

# Design and Control of an Open-Source Biped under Intrinsic Structural Compliance
**作者用线性髋弹簧描述低成本双足机器人的结构变形，在真机捕获点控制中补偿足端偏移，并在仿真中检验刚度随机化对行走策略的影响。**

> 📅 总结日期：2027-01-02

## 📋 基本信息

| 项目 | 内容 |
|---|---|
| **中文标题** | 具有内在结构柔顺性的开源双足机器人设计与控制 |
| **作者** | Elena Sorina Lupu、Patrick Spieler、Leo Zhang、Adrian B. Ghansah、Xichen Shi、Soon-Jo Chung |
| **发布时间** | 2026-12-21（arXiv v1 首次提交，UTC） |
| **发表状态** | arXiv 机器人学（cs.RO）预印本 |
| **所属模块** | 12 Hardware Design（硬件设计） |
| **论文** | [arXiv 论文页](https://arxiv.org/abs/2612.35944) · [PDF v1](https://arxiv.org/pdf/2612.35944v1) · [HTML v1](https://arxiv.org/html/2612.35944v1) |
| **项目主页** | [第一作者的 Bipedal Walking Robot 项目页](https://lupusorina.github.io/projects/10_project_biped/) |
| **GitHub 源码** | [模型控制与驱动](https://github.com/Stapelzeiger/biped/tree/12c14608a064b7e74130e4620eb959919d8c493a) · [PPO 训练与仿真](https://github.com/lupusorina/robot_learning/tree/113bc2edfca4021105d5bec371cfdb3272997b0a) |

### 原文核验状态

| 来源 | 2027-01-02 核验结果 |
|---|---|
| PDF | 通读 v1 全 6 页，核对式（1）–（8）、图 1–6、表 I–II 与讨论。 |
| 官方 HTML | 对照 v1 正文、公式和表格。 |
| 项目主页 | 核对样机沿革和演示入口。该页记录早期原型，本文硬件规格以 v1 第 III 节为准。 |
| GitHub | 克隆两库并静态追踪捕获点、逆运动学与逆动力学、关节补偿、Brax 与 PyTorch PPO 训练及 ROS 2 确定性策略执行。核对到公开仿真模型，论文 APG 实现、表 II 的完整复现配置和制造用 CAD/BOM 未能核实。 |

## ❓ 研究问题

轻量化腿部在承重时会弯曲，电机编码器角经刚体运动学计算出的足端位置因此偏离实际位置。作者检验一套线性髋弹簧参数能否同时用来修正捕获点控制、构建学习仿真，以及刚度变化、推扰和控制延迟会怎样改变两条路线的表现。样机重 7.4 kg、高 0.80 m，每条腿有 4 个主动关节和被动弹簧踝，采用 3D 打印髋支架、水切割铝件和碳纤维板，采购时材料清单约 6000 美元。 [第 III 节与表 I](https://arxiv.org/html/2612.35944v1#S3)

## 🔧 核心方法

1. **用受力试验标定形变。** 在静态加载时用动捕测足端，把电机力矩映射为髋外展/内收（HAA）和屈伸（HFE）的角偏差。式（7）用负对角柔顺系数 $\bar K_p$ 乘以带死区的力矩。估计连杆姿态时加上偏差，生成电机目标时减去同一偏差。对应的名义弹簧刚度约为 56 和 133 N·m/rad。 [第 IV-D 节](https://arxiv.org/html/2612.35944v1#S4.SS4)
2. **捕获点控制。** 由质心位置和速度计算发散运动分量（DCM），将其传播到本步末端以实时更新落脚点。摆脚二次规划给出足端轨迹，阻尼最小二乘逆运动学和接触零空间投影逆动力学生成关节轨迹与前馈力矩，驱动器用编码器角做 PD 跟踪。目标角补偿经位置 PD 形成正力矩反馈，过大的补偿增益可能使较硬的腿失稳。 [第 IV 节与图 3](https://arxiv.org/html/2612.35944v1#S4)
3. **强化学习。** 训练时在髋转向和 HAA 之间串联两个带阻尼的被动转动关节，柔顺模型的弹簧刚度与阻尼浮动 ±20%，并有刚体模型用于对照。策略用三帧观测与动作历史以及速度命令输出站立角附近的关节目标，执行端采用固定一个控制步的延迟和位置 PD。PPO 用仿真采样更新不对称 actor–critic，APG 用特权状态转移拟合世界模型，再冻结模型并反传 32 步的回报。 [第 V 节](https://arxiv.org/html/2612.35944v1#S5)

<div class="mermaid">
flowchart TB
    cmd["步行速度命令"]
    subgraph model["捕获点控制"]
        estimate["状态估计与 DCM"]
        plan["落脚点与摆脚二次规划"]
        inverse["逆运动学与逆动力学"]
        drive["补偿目标角与电机 PD"]
        measure["机器人回传编码器、力矩、IMU 与触地"]
        correct["由力矩估计髋部形变"]
        estimate --> plan --> inverse --> drive --> measure
        measure --> estimate
        measure --> correct
        correct -->|修正测量角| estimate
        correct -->|反向修正目标角| drive
    end
    subgraph learning["仿真强化学习"]
        history["三帧观测与动作历史"]
        actor["策略给出关节目标角"]
        physics["延迟一控制步后由 MuJoCo 位置 PD 执行"]
        robot["刚体或髋弹簧训练模型与域随机化"]
        update["PPO 采样更新或 APG 世界模型反传"]
        history --> actor --> physics --> history
        robot --> physics
        physics --> update
        update -.->|更新参数| actor
    end
    cmd --> plan
    cmd --> actor
</div>

### 公开源码运行时序

下面对应启用形变补偿节点时的 ROS 2 消息路径。捕获点节点按 10 ms 周期规划，逆解节点由体段轨迹消息触发，补偿节点和驱动器各自处理订阅的消息。定位入口可看 [真机启动配置](https://github.com/Stapelzeiger/biped/blob/12c14608a064b7e74130e4620eb959919d8c493a/biped_bringup/tmuxp/run_ctrl_on_hardware.yaml)、[补偿节点](https://github.com/Stapelzeiger/biped/blob/12c14608a064b7e74130e4620eb959919d8c493a/ik_biped/src/deformation_compensation.cpp) 与 [Moteus 话题映射](https://github.com/Stapelzeiger/biped/blob/12c14608a064b7e74130e4620eb959919d8c493a/moteus_drv/launch/moteus.launch.yml)。

<div class="mermaid">
sequenceDiagram
    participant Plan as 捕获点节点
    participant IK as IK 与逆动力学
    participant Flex as 形变补偿节点
    participant Motor as Moteus 驱动节点
    Motor->>Flex: /joint_states_raw 编码器角与力矩
    Flex->>IK: /joint_states 修正关节角
    Note over Plan: 订阅速度命令、里程计和触地
    Plan->>Plan: 更新落脚点并求解摆脚 QP
    Plan->>IK: /body_trajectories 基座与双脚参考
    IK->>Flex: /joint_trajectory 关节参考与前馈力矩
    Flex->>Motor: /joint_trajectory_compensated 修正位置目标
    Motor->>Motor: 下发位置、速度与前馈力矩
</div>

RL 仓库另有两条 PPO 训练入口。Brax 版以 `state` 给 actor、以 `privileged_state` 给 critic，保存 checkpoint 后可用 `load_policy` 回放。PyTorch 版的训练循环依次采样动作、调用 `env.step`、记录转移并更新 PPO。ROS 2 策略节点读取 `best_agent.pt`，用状态历史计算确定性动作，经过关节限位后发布位置指令。公开 Brax 入口配置了 8192 个环境，论文实验使用 CPU MuJoCo 与 PyTorch MPS，报告的 PPO 配置为 4096 个环境。 [Brax 入口](https://github.com/lupusorina/robot_learning/blob/113bc2edfca4021105d5bec371cfdb3272997b0a/robot_learning/src/jax/train.py) · [PyTorch 训练循环](https://github.com/lupusorina/robot_learning/blob/113bc2edfca4021105d5bec371cfdb3272997b0a/robot_learning/src/jax_simplified/skrl_ppo_pytorch.py) · [策略执行节点](https://github.com/Stapelzeiger/biped/blob/12c14608a064b7e74130e4620eb959919d8c493a/rl_controller/rl_controller/rl_controller_pytorch_node.py)

## 🧪 实验与结果

| 条件 | v1 结果与统计口径 |
|---|---|
| 真机平地，捕获点控制 | 加补偿的一段试验持续 70 s，共 272 步。用动捕基座位姿回算，同一试验中支撑足位置残差的 RMS 从 36 mm 降到 15 mm。未补偿的 3 次运行产生 8 段连续步行，单段 5–111 步。 [第 VI-C 节与图 5–6](https://arxiv.org/html/2612.35944v1#S6.SS3) |
| 留出仿真，捕获点控制 | 启用名义补偿后，0.35 倍髋刚度的成功率从 42% 升至 84%，0.5 倍从 78% 降至 44%，刚体从 100% 降至 0%。 [表 II](https://arxiv.org/html/2612.35944v1#S6.T2) |
| 留出仿真，刚度与推扰 | 每策略 20 个种子，每种子 200 个回合。对 0.35 倍名义髋刚度，PPO 刚体训练为 17%，柔顺训练为 85%。两种柔顺训练策略在 0.5 倍、4 倍和刚体测试均至少 96%。施加 2 m/s 基座速度冲量时，APG 柔顺版为 65%，PPO 柔顺版为 48%，三种捕获点设置均为 0%。 [表 II](https://arxiv.org/html/2612.35944v1#S6.T2) |
| 留出仿真，延迟 | 在 RL 本身 10 ms 的延迟之上额外加 20 ms，APG 刚体训练为 91%，柔顺训练为 36%。PPO 在额外 15 ms 时相应为 66% 与 49%。[表 II](https://arxiv.org/html/2612.35944v1#S6.T2) |
| 训练效率 | APG 平均回报达到 30 约用 30 万个仿真样本，PPO 约用 700 万个样本。在论文的硬件和并行设置下，PPO 达到该回报的实际耗时更短。 [第 VI-A 节与图 4](https://arxiv.org/html/2612.35944v1#S6.SS1) |

### 🧮 具体实例

用式（7）手算一个右腿 HAA 控制步。假设电机报告 $+10$ N·m，编码器角为 $0.20$ rad，逆运动学给出目标角 $0.25$ rad。论文死区为 $1$ N·m，该读数直接进入补偿。乘上 HAA 的 $-0.018$ rad/(N·m)，得到估计偏差 $-0.18$ rad，约 $-10.3^\circ$。刚体运动学用 $0.20-0.18=0.02$ rad 去算足端，驱动器的目标则写成 $0.25-(-0.18)=0.43$ rad。前者估计负载下的连杆位置，后者多指令一点以抵消连杆落后。若力矩只有 $0.8$ N·m，两处改变量都为零。这组角度是算例，真机足端误差来自上面的动捕对照。同一增益用于更硬的腿时，仍会根据力矩给出这个偏差，真实变形却可能小得多。 [式（7）–（8）](https://arxiv.org/html/2612.35944v1#S4.SS4)

## ⚠️ 局限与结论

- 真机形变核验集中在一次平地试验。仿真回放的未补偿足端残差为 17 mm，约为真机 36 mm 的一半，也未再现左右步时不对称。膝传动带、踝关节和两腿差异仍需分别辨识。
- 表 II 的柔顺模型和训练模型有不同的被动髋弹簧安装位置，且另加膝传动带扭转弹簧。固定延迟下的鲁棒性来自这一组留出仿真。PPO 和 APG 的真机对照尚未完成。
- 阅读时可按 [图 3 与式（7）](https://arxiv.org/html/2612.35944v1#S4.F3)、[图 5 的真机对照](https://arxiv.org/html/2612.35944v1#S6.F5)、[表 II 的留出测试](https://arxiv.org/html/2612.35944v1#S6.T2) 的顺序，对照补偿如何进入闭环、收益出现在哪些刚度条件，以及延迟增加后损失有多大。
