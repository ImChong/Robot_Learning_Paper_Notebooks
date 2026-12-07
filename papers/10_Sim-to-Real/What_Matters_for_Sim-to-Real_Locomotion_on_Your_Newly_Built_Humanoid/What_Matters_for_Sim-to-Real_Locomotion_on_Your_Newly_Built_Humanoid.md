---
layout: paper
title: "What Matters for Sim-to-Real Locomotion on Your Newly Built Humanoid"
zhname: "新造人形机器人仿真到现实行走迁移的关键要素"
category: "Sim-to-Real"
arxiv: "2612.03747"
original_check: done
original_check_date: 2026-12-07
original_check_scope: "arXiv abs/HTML v1（正文 I–VII 节、式 1–5、表 I–III、图 1–7 图注）与官方 PDF v1（全 8 页）交叉核验；同步克隆并核验官方开源仓库 menloresearch/cyclotron（README、scripts/rsl_rl/train.py、export.py、mujoco_sim2sim.py、asimov_1.py、asimov_1_ankle_kinematics.py、asimov_1_ankle_actuator.py、amp_env_cfg.py、velocity_env_cfg.py、rsl_rl_ppo_cfg.py、amp_ppo.py、discriminator.py、onnx_export.py 及 tests/test_parallel_ankle.py）；已用 Python 复算并联踝阻抗矩阵与耦合比，未运行真机或 GPU 训练"
---

# What Matters for Sim-to-Real Locomotion on Your Newly Built Humanoid
**在开源自研人形机器人 Asimov 1 上从零搭建固件、通信与强化学习训练链路，显式对齐并联踝非线性传动阻抗、机械零点与躯干 IMU 参考系、SPI-CAN 确定性时延及基于实测边界的窄域随机化，使单一策略无需单机调参即可零样本迁移至三台独立装配真机并抗踢稳定行走。**

> 📅 总结日期：2026-12-07
>
> 🏷️ 板块：10 Sim-to-Real · 开源人形平台 · 并联踝阻抗建模 · 通信确定性 · AMP + 硬件知情域随机化
>
> 🔁 独立模块轮转：09_State_Estimation → **10_Sim-to-Real** → 11_Simulation_Benchmark

## 📋 基本信息

| 项目 | 内容 |
|---|---|
| **中文标题** | 新造人形机器人仿真到现实行走迁移的关键要素 |
| **英文标题** | What Matters for Sim-to-Real Locomotion on Your Newly Built Humanoid |
| **作者** | Ariel Bowen Hu、Ishneet Sukhvinder Singh、Jasshan Kumeresh、Zhi Yoong Lim、Alejandro Elias Garcia、Jia Qi Yip、Selim Arguel |
| **机构** | Menlo Research |
| **发布时间** | 2026-12-02（arXiv v1） |
| **收录说明** | Submitted to IEEE（预印本首页脚注标注） |
| **论文** | [arXiv](https://arxiv.org/abs/2612.03747) · [PDF v1（8 页）](https://arxiv.org/pdf/2612.03747) · [HTML v1](https://arxiv.org/html/2612.03747v1) |
| **硬件仓库** | [menloresearch/asimov-1](https://github.com/menloresearch/asimov-1)（Asimov 1 开源硬件、电气设计与仿真模型） |
| **训练与评测代码** | [menloresearch/cyclotron](https://github.com/menloresearch/cyclotron)（已开源：Isaac Lab AMP 训练、`ParallelAnkleActuator`、ONNX 导出与 MuJoCo sim2sim） |
| **原文核验** | **done（2026-12-07）**：已核对 arXiv 摘要页、通读官方 HTML v1 与 PDF v1 全 8 页（I–VII 节、式 1–5、表 I–III、图 1–7），并克隆核验 `menloresearch/cyclotron` 训练、并联踝模型、导出与 sim2sim 源码及测试；未运行真机或 GPU 训推 |

## 🎯 一句话总结

商业人形机器人（H1/G1、Booster T1）的厂商固件和 SDK 早已替研究者决定好了坐标系、总线时序与并联传动映射；当面向**从零搭建的新硬件**（Asimov 1，1.23 m、约 35 kg、25 自由度）时，决定 sim-to-real 成败的关键不是把域随机化拉得更宽，而是**显式建模无法被随机化吸收的结构性失配**（并联踝随位姿变化的关节阻抗 $K _ j(q)=J^T K _ m J$、机械限位归零与跨腰关节 IMU 挂点、确定性 SPI-CAN 通信与实测 13–14 ms 驱动延迟），并用 **AMP + 硬件实测边界的窄 DR** 避免性能退化。

## ❓ 研究问题

现有 sim-to-real 方法（域随机化、系统辨识、残差动力学修正）大多默认「机器人—仿真器底层接口已经对齐」，但在新造人形平台上这些接口必须从零设计并验证（Sec. I–II）：

1. **结构性耦合无法靠盲目随机化吸收**：例如并联踝连杆在 URDF 中只能用串联虚拟俯仰/滚转关节近似，若直接把虚拟关节 PD 增益当作电机增益，会引发强烈的俯仰—滚转交叉耦合，导致仿真与真机轨迹严重偏离。
2. **隐性硬件接口决定观测与闭环动力学**：关节零点漂移、IMU 装在 `waist_yaw` 之上还是骨盆根连杆、USB-CAN 调度抖动或算力板热降频，都会把未建模的非平稳误差直接灌进策略闭环。
3. **过宽的域随机化（Broad DR）是否划算**：当不愿精确标定硬件而简单放大延迟、摩擦、质量和质心随机化范围时，是否真的能换来鲁棒性，还是反而损失正常工况下的跟踪精度？

## 🔧 核心方法

本文围绕 Menlo Research 开源的 **Asimov 1**（25 个驱动关节：双腿各 6、腰 1、双臂各 5、颈 2；各电机驱动器运行独立嵌入式 PD，躯干运动控制板 MCB 以 200 Hz CAN 下发关节位置目标），将底层对齐拆为三层（Sec. III）：

### 1. 机械接口对齐（Sec. III-A）

- **并联踝几何查表映射**：双电机 $q _ m = [q _ A, q _ B]^T$ 通过曲柄连杆驱动虚拟踝关节 $q _ j = [p, r]^T$。直立零位附近满足线性近似 $q _ m \approx T _ 0 q _ j$（Eq. 1）：
  $$T _ 0 = \begin{bmatrix} \kappa _ p & -\kappa _ r \\ -\kappa _ p & -\kappa _ r \end{bmatrix}, \quad \kappa _ p = \frac{d}{\rho} \approx 2.02, \quad \kappa _ r = \frac{c}{2\rho} \approx 0.80$$
  远离零位时映射 $q _ m = g(q _ j)$ 呈现强非线性：部署前离线在 $0.01\text{ rad}$ 网格上预先算好正映射 $g$ 与牛顿法逆解 $g^{-1}$（以 $T _ 0^{-1}q _ m$ 为初值），固件运行时直接查表，零在线迭代开销。
- **并联踝阻抗映射与解耦**：为保留电机驱动器内环高频响应并避免 200 Hz 主机力矩指令丢包残余风险，PD 留在电机端。由虚功原理 $\tau _ j = J^T \tau _ m$，直立位等效电机增益 $K _ m = J^{-T} K _ j J^{-1}$（Eq. 2）：
  $$K _ m = \frac{1}{4}\begin{bmatrix}\frac{k _ p}{\kappa _ p^2}+\frac{k _ r}{\kappa _ r^2} & \frac{k _ r}{\kappa _ r^2}-\frac{k _ p}{\kappa _ p^2} \\[3pt] \frac{k _ r}{\kappa _ r^2}-\frac{k _ p}{\kappa _ p^2} & \frac{k _ p}{\kappa _ p^2}+\frac{k _ r}{\kappa _ r^2}\end{bmatrix}$$
  独立电机闭环无法实现非对角耦合项，仅当 $k _ p / k _ r = (\kappa _ p / \kappa _ r)^2 \approx 6.38$（Eq. 3）时非对角项消零，此时两电机取相等增益 $k _ A = k _ B = k _ p / (2\kappa _ p^2)$。论文固定固件电机增益为 $k _ A=k _ B=27.5\text{ N}\cdot\text{m/rad}$、$d _ A=d _ B=1.25\text{ N}\cdot\text{m}\cdot\text{s/rad}$，转而在仿真每步计算随位姿变化的关节阻抗 $K _ j(q)=J(q)^T K _ m J(q)$、$D _ j(q)=J(q)^T D _ m J(q)$，并将电机转子惯量 $a$ 按 $2a\kappa _ p^2$、$2a\kappa _ r^2$ 折算到虚拟关节 armature（与 [S3N](../Bridging_the_Sim-to-Real_Gap_in_Parallel-Link_Leg_Mechanisms/Bridging_the_Sim-to-Real_Gap_in_Parallel-Link_Leg_Mechanisms.html) 一致）。
- **可重复几何归零**：各关节靠机械限位止挡或邻接连杆接触建立物理基准，记录与 URDF 零位的固定偏移并写入电机固件，残余误差由训练期 $\pm 0.02\text{ rad}$ 零偏随机化覆盖。
- **IMU 刚性导轨与观测连杆对齐**：6 轴 `LSM6DSV` IMU 焊于 MCB 底部并滑入躯干金属导轨上下支撑减振；因该 IMU 位于 `waist_yaw` 关节之上，仿真必须从**躯干连杆（`waist_yaw_link`）**而非骨盆根连杆读取角速度与重力投影。

### 2. 通信总线与时延确定性（Sec. III-B）

- **放弃 USB-CAN 与有勘误的 SoC CAN**：USB-CAN 引入帧调度变延迟；计算模组内置 Rockchip CAN 控制器存在硬件勘误并在调试中触发通信故障。最终采用带主线 Linux 驱动及 SPI CRC 校验的 **MCP2518FD SPI-CAN** 控制器，配合 `PREEMPT_RT` 隔核、扩大收发缓冲与主动散热风扇防热降频。
- **实测周期与驱动延迟**：50 Hz 策略推理、200 Hz（5 ms）电机 I/O，99% 收发在 `4.6 ms` 内于单周期完成。在悬空条件下用 MCB 本地时间戳测得两种方法一致的延迟：**0.1 rad 阶跃响应中位 13 ms**，**1 Hz $\pm 0.2\text{ rad}$ 正弦与 MuJoCo 对比中位 14.3 ms（IQR 11.8–15.7 ms）**。据此在训练中使用 `[0, 25] ms` 统一致动器延迟随机化（`0–5` 个 5 ms 物理步）。

### 3. AMP 步态先验与硬件知情域随机化（Sec. III-C）

- **观测与动作空间**：在 Isaac Lab（16,384 并行环境、`dt = 0.005 s`、decimation = 4）用 PPO 训练 23 自由度策略（2 个颈关节保持默认位姿）。Actor 仅用可部署 78 维观测（Eq. 4）：
  $$\mathbf{o} _ t = [\boldsymbol{\omega} _ t^b, \mathbf{g} _ t^b, \mathbf{c} _ t, \mathbf{q} _ t - \mathbf{q} _ 0, \dot{\mathbf{q}} _ t, \mathbf{a} _ {t-1}]$$
  Critic 额外接入 15 维特权信息（93 维总输入：线速度、足高、腾空时间、接触状态与接触力）。
- **AMP 与指令门控**：用 Kimodo 生成 49 s（50 fps，2,472 帧）自然直行/站立/转弯人体动作经 GMR 重定向并做左右镜像；采用混合奖励 $r _ t = w _ G r _ t^G + w _ S r _ t^S$（Eq. 5，$w _ G=0.7, w _ S=0.09$），当 $ \mid v _ x\|+\|v _ y\|+\|\omega _ z\| \le 0.1$ 时屏蔽风格奖励并激活默认微屈膝站立正则，把力矩上限封顶在约 `1.2×` 额定力矩（而非峰值力矩）。
- **窄域随机化（Table I）**：严格贴合数据手册与实测误差（如关节编码器 $\pm 0.01\text{ rad}$、IMU 延迟 `{0, 20}` / `{0, 20, 40}` ms、PD 增益 $\pm 20\%$、足地摩擦 `[0.8, 1.2]`、躯干 CoM 仅前向/向上偏置以反映上身载荷）。

### 方法流程图（依据论文 Sec. III 与 Fig. 3）

<div class="mermaid">
flowchart TD
    HW["Asimov 1 硬件与固件标定<br/>机械限位归零 / LSM6DSV@躯干 / MCP2518FD SPI-CAN"] --> DELAY["实测时延边界<br/>I/O 200Hz (&lt;4.6ms) · 延迟 13–14.3ms → [0,25]ms"]
    HW --> ANKLE["并联踝传动建模<br/>离线查表 g / g^-1 + K_j(q) = J(q)^T K_m J(q)"]

    KIN["Kimodo 49s 人体动作 + GMR 重定向 + 左右镜像"] --> AMP["AMP 判别器 (r_t^S) 与指令门控"]
    DELAY --> SIM["Isaac Lab (dt=5ms, decimation=4) + 窄 DR (Table I)"]
    ANKLE --> SIM
    SIM --> AMP
    AMP --> PPO["非对称 PPO (Actor 78D / Critic 93D)<br/>r_t = 0.7 r_t^G + 0.09 r_t^S"]
    PPO --> ONNX["ONNX 导出 + 部署契约校验"]
    ONNX --> DEPLOY["MCB PREEMPT_RT 50Hz 推理 + 200Hz 查表下发三台真机"]
</div>

### 源码核验与运行时序图（依据 `menloresearch/cyclotron` 实读代码）

已在官方仓库 `menloresearch/cyclotron` 核对以下核心文件链路：
- 训练入口：`scripts/rsl_rl/train.py` 解析任务 `Asimov1-Velocity-AMP-ParallelAnkle-v0`（`tasks/locomotion/__init__.py`），构造 `Asimov1AmpParallelAnkleEnvCfg` 与 `AMPPPO`（`algorithms/amp_ppo.py` 中 `amp_task_reward_lerp=0.7`、`amp_reward_coef=0.3`，对应 $(1-0.7)\times 0.3 = 0.09$ 的风格权重）。
- 并联踝执行器：`assets/robots/asimov_1_ankle_actuator.py` 中的 `ParallelAnkleActuator.compute()` 继承 `DelayedPDActuator`，在每个 200 Hz 物理步调用 `motor_angles_and_jacobian()`（`asimov_1_ankle_kinematics.py`），裁剪目标角（`pitch_target_limit=0.35`, `roll_target_limit=0.09`）并实时计算 $K _ j = J^T K _ m J$、$D _ j = J^T D _ m J$。
- 导出与 sim2sim 校验：`scripts/rsl_rl/export.py` 与 `cyclotron/onnx_export.py` 将关节顺序、缩放、偏移、刚度阻尼及 `code_state.yaml` 写入 `policy.onnx` 元数据（校验 PyTorch 与 ONNX 差异 `< 1e-4`）；`scripts/mujoco_sim2sim.py` 从 `env.yaml` 完整重建 `ParallelAnkle` 与 `DelayedPD` 在 MuJoCo 验证。

<div class="mermaid">
sequenceDiagram
    participant CLI as train.py / export.py
    participant Env as Asimov1AmpParallelAnkleEnvCfg
    participant Ankle as ParallelAnkleActuator + Kinematics
    participant Algo as AMPPPO + AMPDiscriminator
    participant Deploy as onnx_export.py / mujoco_sim2sim.py

    CLI->>Env: resolve_task_config("Asimov1-Velocity-AMP-ParallelAnkle-v0")
    CLI->>Algo: construct_algorithm(amp_data=asimov_1_walking.npz, lerp=0.7, coef=0.3)
    loop 200 Hz 物理子步 (dt=0.005s, decimation=4)
        Env->>Ankle: compute(target_pos, joint_pos, joint_vel)
        Ankle->>Ankle: positions_delay_buffer.compute() 施加 [0,5] 步延迟
        Ankle->>Ankle: motor_angles_and_jacobian(pitch, roll, right)
        Ankle-->>Env: tau_j = clip(J^T K_m J e + J^T D_m J de)
    end
    Env-->>Algo: obs.policy (78D), obs.critic (93D), obs.amp (46D), r^G
    Algo->>Algo: predict_amp_reward() -> r_total = 0.7*r^G + 0.09*r^S (门控 |cmd|<=0.1)
    Algo->>Algo: PPO 更新 Actor/Critic 与 WGAN-GP 判别器
    CLI->>Deploy: export.py 写入 deploy_metadata 并校验 ||a_pt - a_onnx|| < 1e-4
    Deploy->>Deploy: mujoco_sim2sim.py 读取 env.yaml 重建 ParallelAnkle 闭环验证
</div>

## 📊 实验与主要贡献

### 1. 并联踝传动建模消融（Sec. IV-A，Fig. 4）

在真机前向（`+0.8 m/s`）与后退（`-0.5 m/s`）阶跃行走下对比「映射等电机增益（`k_A=k_B=27.5`）」与「直接拷贝虚拟关节增益（Direct gains）」相对于 Isaac Lab 参考轨迹的偏差（每组每向 5 段实测）：

| 踝关节增益设置 | 前进 Roll 行程误差 (rad) $\downarrow$ | 后退 Roll 行程误差 (rad) $\downarrow$ | 前进 Roll 周期 RMSE $\downarrow$ | 前进 Pitch 行程误差 (rad) $\downarrow$ | 后退 Pitch 行程误差 (rad) $\downarrow$ |
|---|---:|---:|---:|---:|---:|
| Direct gains（直接拷贝） | `0.0995` | `0.0773` | `0.055` | `0.101` | `0.033` |
| **Mapped gains（本文映射）** | **`0.0200`**（降 **5.0×**） | **`0.0139`**（降 **5.6×**） | **`0.015`** | **`0.039`**（降 **2.6×**） | **`0.022`**（降 **1.5×**） |

Direct gains 下非对称的俯仰—滚转交叉刚度达结果滚转刚度的约 `1.8` 倍（而仅为俯仰刚度的 `0.3` 倍），导致俯仰运动直接把滚转带偏。

### 2. 硬件知情 DR vs 宽范围 DR（Sec. IV-B，Table II–III）

在 3 个随机种子（42, 43, 44）$\times$ 16,384 并行环境下对比窄域（硬件知情）与宽域 DR（放宽延迟至 `[0, 40] ms`、增加 `[-1, 3] kg` 载荷、摩擦 `[0.3, 1.6]`、增益 $\pm 25\%$、零偏 $\pm 0.05\text{ rad}$ 等），并在 200 Hz / 13 ms 延迟 MuJoCo 评测：

| 评测指标（3 种子均值 $\pm$ SD） | 硬件知情 DR（Ours） | 宽域 DR（Broad DR） | 变化结论 |
|---|---:|---:|---|
| Linear-velocity RMSE (m/s) $\downarrow$ | **`0.170 ± 0.004`** | `0.187 ± 0.010` | 全部 3 个 Ours 种子均优于 Broad DR |
| Yaw-rate RMSE (rad/s) $\downarrow$ | **`0.296 ± 0.093`** | `0.403 ± 0.238` | 均值更低、方差显著收窄 |
| Base roll variation (rad) $\downarrow$ | **`0.0165 ± 0.0007`** | `0.0213 ± 0.0018` | 宽域 DR 横滚晃动增加 **+29%** |
| Base pitch variation (rad) $\downarrow$ | `0.0081 ± 0.0014` | `0.0089 ± 0.0022` | 相当 |
| Peak leg torque (N·m) | `52.8 ± 2.2` | `54.8 ± 1.4` | 相当 |

此外，在 `0–60 ms` 延迟、`-1` 至 `+4 kg` 额外载荷与 `0.7–1.3×` PD 增益失配的分布外扫测中，硬件知情 DR 在**每一个测试点上**的线速度与偏航角速度跟踪精度均优于 Broad DR。

### 3. 真机 Sim-to-Real 对比与鲁棒性（Sec. IV-C–D，Fig. 5–7）

- **全向速度响应匹配**：骨盆前装 Intel RealSense D435i 以点到面 ICP 里程计估计机身平面速度（经 `0.7 Hz` 低通滤波去掉步态左右晃动），在 `±0.4 m/s` 前后与左右 8 s 阶跃指令下，真机与 Isaac Lab 仿真速度曲线的 RMSE 为**矢状面 `0.106 m/s`、侧向 `0.054 m/s`**。
- **跨本体零调参迁移与抗扰**：单一策略无需单机调参即在**三台独立装配的 Asimov 1**（及后续社区自装机）上稳定复现；前踢 `5/5`、侧踢 `5/5` 全部稳住恢复；在瓷砖、木地板、软地毯和橡胶垫 4 种地面以 `0.4 m/s` 稳定行走。
- **扩展上肢遥操作**：将上肢关节移出策略动作空间并在训练期随机化手臂运动后，配合 PICO4U VR 头显遥操作上肢搬运纸箱的同时下肢可稳定响应速度指令行走（Fig. 1d, e）。

## 🧮 具体实例：并联踝阻抗映射、失配耦合与观测维度核对

以下数值均严格依据论文 Eq. (1)–(3) 及官方仓库 `asimov_1.py`、`velocity_env_cfg.py` 的真实常数进行复算：

1. **直立位等电机增益解耦条件与虚拟关节增益复算**：
   - 取连杆几何传动比 $\kappa _ p = 2.02$、$\kappa _ r = 0.80$（`asimov_1_ankle_kinematics.py`），无交叉耦合条件（Eq. 3）给出所需俯仰/滚转刚度比为 $(\kappa _ p / \kappa _ r)^2 = (2.02 / 0.80)^2 = \mathbf{6.3756 \approx 6.38}$。
   - 固件固定电机增益 $k _ A = k _ B = 27.5\text{ N}\cdot\text{m/rad}$、$d _ A = d _ B = 1.25\text{ N}\cdot\text{m}\cdot\text{s/rad}$ 时，直立位等效虚拟关节刚度与阻尼为：
     - $k _ p = 2 k _ A \kappa _ p^2 = 2 \times 27.5 \times 2.02^2 = \mathbf{224.422 \approx 224.42\text{ N}\cdot\text{m/rad}}$；
     - $k _ r = 2 k _ B \kappa _ r^2 = 2 \times 27.5 \times 0.80^2 = \mathbf{35.20\text{ N}\cdot\text{m/rad}}$；
     - 阻尼 $d _ p = 2 \times 1.25 \times 2.02^2 = \mathbf{10.201}$、$d _ r = 2 \times 1.25 \times 0.80^2 = \mathbf{1.600}$；
     - 电机转子惯量 $a = 0.0242\text{ kg}\cdot\text{m}^2$ 折算到虚拟关节 armature 为 $0.1975$（pitch）与 $0.0310$（roll），与 `asimov_1.py` L108–120 常量逐位吻合。
2. **Direct gains 导致俯仰—滚转交叉耦合的定量验证**：
   - 若把上述虚拟关节刚度直接抄给两颗电机（即 $k _ A = 224.42$、$k _ B = 35.20$），代入 $K _ j = T _ 0^T \operatorname{diag}(k _ A, k _ B) T _ 0$ 得：
     - $K _ {j,pp} = (224.42 + 35.20)\times 2.02^2 = \mathbf{1059.35}$；
     - $K _ {j,rr} = (224.42 + 35.20)\times 0.80^2 = \mathbf{166.16}$；
     - 交叉耦合项 $K _ {j,pr} = 2.02 \times 0.80 \times (35.20 - 224.42) = \mathbf{-305.78}$。
   - 交叉耦合与滚转刚度之比 $ \mid K _ {j,pr}\| / K _ {j,rr} = 305.78 / 166.16 = \mathbf{1.84 \approx 1.8}$，而与俯仰刚度之比仅为 $305.78 / 1059.35 = \mathbf{0.289 \approx 0.3}$——精确解释了论文 Sec. IV-A 中「俯仰动作剧烈带偏滚转（误差大 5.0–5.6×），而俯仰自身尚可跟踪」的物理机制。
3. **Actor / Critic 观测维度与 AMP 奖励权重核对**：
   - 策略控制 `23` 个关节（`SLOT_0_1` 9 个 + `SLOT_2_3` 8 个 + `SLOT_4_5` 6 个），Actor 观测维度为 $3(\boldsymbol{\omega}^b) + 3(\mathbf{g}^b) + 3(\mathbf{c}) + 23(\mathbf{q}-\mathbf{q} _ 0) + 23(\dot{\mathbf{q}}) + 23(\mathbf{a} _ {t-1}) = \mathbf{78}$ 维；Critic 额外拼接 `base_lin_vel`(3) + `foot_height`(2) + `foot_air_time`(2) + `foot_contact`(2) + `foot_contact_forces`(6) $= 15$ 维，共计 **93 维**（与 Fig. 3 一致）。
   - `rsl_rl_ppo_cfg.py` 中 `amp_task_reward_lerp = 0.7`、`amp_reward_coef = 0.3`，按 `amp_ppo.py` 第 145 行混合公式 $(1 - 0.7)\times(0.3 r _ t^S) + 0.7 r _ t^G$，即对应论文 Eq. (5) 的 $w _ G = \mathbf{0.7}$、$w _ S = \mathbf{0.09}$。

## ⚠️ 局限与阅读骨架

结合论文 Sec. V–VI（Discussion & Limitations），当前工作的边界与经验总结如下：

1. **地形与高动态动作边界**：评测集中于平地、轻度起伏地及四种室内常见铺装地面；受限于当前所选执行器能力，尚未覆盖复杂崎岖越野地形及奔跑、舞蹈等高动态动作。
2. **未与主机端前馈力矩方案做真机对照**：由于担心 200 Hz 主机指令丢包/延迟在驱动器上留下残余力矩损坏连杆机构，本文未在硬件上对比主机端力矩透传方案与本文的电机端等增益映射。
3. **部分系统选择未在真机单独消融**：如观测与驱动延迟随机化等参数主要依赖实测标定与仿真消融（Sec. IV-B），尚未逐一在真机上做独立消融实验；未来拟结合升级电机、驱动端力矩超时保护与硬件专项消融进一步完善。
