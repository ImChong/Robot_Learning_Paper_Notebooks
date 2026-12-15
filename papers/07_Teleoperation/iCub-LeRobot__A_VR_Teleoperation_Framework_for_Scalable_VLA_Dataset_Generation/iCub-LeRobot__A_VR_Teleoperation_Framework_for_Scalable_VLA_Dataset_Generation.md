---
layout: paper
title: "iCub-LeRobot: A VR Teleoperation Framework for Scalable VLA Dataset Generation"
zhname: "iCub-LeRobot：面向可扩展 VLA 数据集生成的 VR 遥操作框架"
category: "遥操作"
arxiv: "2612.00389"
original_check: done
original_check_date: 2026-12-15
original_check_scope: "arXiv abs/HTML v1（Sec. I–VI、Table I–II、Fig. 1–3）与 PDF v1（全 6 页）交叉核验；核查项目页 camada-utfsm.github.io/icub-lerobot/、页面仓库 CAMADA-UTFSM/icub-lerobot 与实际代码仓库 CAMADA-UTFSM/REPO_ICUB（icub-lerobot/README.md、play_mujoco.py、icubteleop.py、icub_mujoco.py、recorder_mujoco.py）"
---

# iCub-LeRobot: A VR Teleoperation Framework for Scalable VLA Dataset Generation
**通过 ZeroMQ 双向桥接消费级 Meta Quest 2 VR 头显与 iCub 人形机器人（MuJoCo 数字孪生 / YARP 真机），将本体感知、主动凝视与手部触觉同步写入 LeRobot Parquet 数据集，打通人类教学脚手架到 SmolVLA 策略学习的闭环。**

> 📅 总结日期：2026-12-15
>
> 🏷️ 板块：07 Teleoperation · VR 遥操作 · 认知发育机器人 · 主动感知 · LeRobot / VLA
>
> 🔁 独立模块轮转：06_Manipulation → **07_Teleoperation** → 08_Navigation

## 📋 基本信息

| 项目 | 内容 |
|---|---|
| **中文标题** | iCub-LeRobot：面向可扩展 VLA 数据集生成的 VR 遥操作框架 |
| **英文标题** | iCub-LeRobot: A VR Teleoperation Framework for Scalable VLA Dataset Generation |
| **作者** | Miguel Rojas、Mauricio Araya |
| **机构** | Department of Electronic Engineering, Universidad Técnica Federico Santa María（智利费德里科·圣玛丽亚理工大学电子工程系） |
| **发布时间** | 2026-11-30（arXiv v1 提交） |
| **论文** | [arXiv](https://arxiv.org/abs/2612.00389) · [PDF v1（6 页）](https://arxiv.org/pdf/2612.00389) · [HTML v1](https://arxiv.org/html/2612.00389v1) |
| **项目主页** | [camada-utfsm.github.io/icub-lerobot](https://camada-utfsm.github.io/icub-lerobot/)（含架构图、MuJoCo 遥操作与 SmolVLA 演示视频；项目页部分占位按钮链接至 `TU_USUARIO/TU_DATASET` 与 `icub-lerobot` 模板仓） |
| **代码** | [CAMADA-UTFSM/REPO_ICUB](https://github.com/CAMADA-UTFSM/REPO_ICUB)（`icub-lerobot/` 目录含 `play_mujoco.py`、`play_gazebo.py`、`eval_mujoco.py`、`eval_policy_mujoco.py`、`lerobot-robot-icub` 与 `lerobot-teleoperator-icubteleop` 插件；另 [CAMADA-UTFSM/icub-lerobot](https://github.com/CAMADA-UTFSM/icub-lerobot) 仅托管项目主页模板） |
| **原文核验** | **done（2026-12-15）**：通读 arXiv HTML v1（Sec. I–VI、Table I–II、Fig. 1–3）并与 PDF v1（全 6 页）交叉核验；核查项目页与 GitHub 代码仓库 `CAMADA-UTFSM/REPO_ICUB` 中 `icub-lerobot/` 关键入口与类实现；未在本地运行 MuJoCo/VR 仿真或复现 SmolVLA 训练 |

## ❓ 研究问题

将现代 Vision-Language-Action（VLA）基础模型引入以 **iCub** 为代表的认知发育人形机器人（cognitive developmental robotics），在数据管线与遥操作交互上长期存在三类断层（Sec. I、Sec. II）：

1. **既有 iCub 数据集的模态割裂**：早期 iCub 社区数据（如 iCubWorld、相互凝视、人类注意力或动觉示教数据集）大多孤立采集单一模态，缺乏高自由度本体感知、主动视觉（active gaze）与手部触觉反馈的同步对齐；而 Open-X Embodiment 等主流 VLA 数据又以单臂纯视觉为主，无法支撑人形主动感知与富接触双手操作。
2. **传统遥操作与仿真引擎门槛高**：iCub 传统依赖 Gazebo-YARP 生态配合昂贵的专用动捕服（如 XSens MVN），部署成本高且难以普及；同时传统仿真器在富接触抓取任务中的数值稳定性往往难以满足现代模仿学习的需求。
3. **缺少面向现代学习生态的统一数据接口**：缺少低延迟、低成本的消费级 VR 遥操作管道，能够直接将多模态传感流与主动凝视信号格式化为现代机器学习生态（如 Hugging Face LeRobot）可直接训练的标准化数据集。

## 🔧 核心方法

### 1. 统一观测—动作特征空间与双后端抽象（Sec. III-B、III-D）

框架围绕共享的 `Observation` 与 `Action` 特征空间设计，通过配置文件在 **MuJoCo 数字孪生**（`iCubMujoco` 类）与 **YARP 物理机器人 / Gazebo**（`iCub` 类）之间无缝切换：

- **Action 特征（控制目标）**：包含左右末端执行器的三维位置与四元数目标位姿，以及机器人主动凝视（gaze）的 3D 目标位置（验证实验采用 11 维单臂动作：右末端 7D 位姿 + 1D 抓握开合指令 + 3D 凝视目标）。
- **Observation 特征（多模态传感流）**：
  - **MuJoCo 模式**：记录 22 维关节位置、22 维关节速度、22 维关节力矩、14 维左右末端位姿、7 维物体真值位姿、6 维末端估计外力、6 维双手指端（拇指、食指、中指各 1 路）二值触觉接触，共 **99 维标量状态**，外加 3 路 `320 × 3 × 240` 视觉流（第一视角、手部相机、前置视角）。
  - **真机 iCub 模式**：通过 YARP 中间件与机载 IK 及传感器驱动通信，当前记录关节位置/速度、末端位姿、VR 目标位姿、相机图像与手部触觉；全身动力学外力矩与全身电子皮肤将在后续工作中补全。

### 2. 基于 ZeroMQ 的 VR 遥操作与主动感知闭环（Sec. III-A、III-C）

借助 BeaVR-AP 的 ZeroMQ 传输层并在 `iCubTeleop` 类中扩展高频遥测接口，连接 **Meta Quest 2** 与机器人执行层：

- **指令下行（`get_actions`）**：持续查询 VR 手柄与头显姿态，将操作员手部相对标定原点的位姿映射为末端 mocap 目标，并将头部视线方向映射为机器人的 3D 凝视目标，从而在示教过程中显式引导机器人注意力（active perception）。
- **视觉回传（`send_feedback`）**：从共享 `Observation` 中提取机器人视角图像并经 ZeroMQ 回传至 VR 头显，使人类“照护者”（caregiver）以沉浸式第一视角完成教学脚手架（instructional scaffolding）。
- **高频物理步进与低频控制解耦（Sec. III-D、IV-A）**：`iCubMujoco.send_action` 内部以 **200 Hz** 运行 MuJoCo 物理步进（`mj_step`），以 **50 Hz**（`frame_skip`）触发臂部与凝视逆运动学（IK）求解及手部协同插值，保证富接触抓取的数值稳定性。

### 3. 原生 LeRobot API 对接与 SmolVLA 策略闭环（Sec. III-E、IV-B）

所有同步采集的多模态标量流与视觉流通过 LeRobot API 自动写入 **Parquet** 表格与同步视频文件（`LeRobotDataset.create` / `add_frame` / `save_episode`），可直接用于 ACT、Diffusion Policy 或 **SmolVLA**（基于 `SmolVLM2-500M`）等策略训练。策略推理输出 50 步 **Action Chunking** 目标位姿，由底层 1 秒时间参数化笛卡尔控制器平滑连续块间跳变，形成从人类 VR 示教到自主闭环执行的完整管道。

### 方法流程图（依据论文 Fig. 1 与 Sec. III）

<div class="mermaid">
flowchart TD
    VR["Meta Quest 2 VR 头显与手柄（BeaVR App）"] -->|ZeroMQ 手柄/头部/按键遥测| Tel["iCubTeleop 类（get_actions / send_feedback）"]
    Tel -->|11D 动作目标：末端位姿 + 抓握 + 3D 凝视| Backend{"后端切换（配置驱动）"}
    Backend -->|MuJoCo 数字孪生| MJ["iCubMujoco（50 Hz 凝视/臂部 IK + 200 Hz 物理步进）"]
    Backend -->|物理平台 / Gazebo| YARP["iCub + YARP 中间件（机载 IK 与传感器驱动）"]
    MJ -->|99D 标量状态 + 3 路 320x240 视觉流| Obs["共享 Observation 特征空间"]
    YARP -->|关节/位姿/相机/触觉流| Obs
    Obs -->|回传机器人第一视角图像| Tel
    Tel -->|ZeroMQ 视觉流反馈| VR
    Obs -->|同步写入 Parquet + MP4| DS["LeRobot 数据集（Hugging Face 兼容）"]
    DS -->|Action Chunking K=50| VLA["SmolVLA（SmolVLM2-500M，30 Hz 推理）"]
    VLA -->|11D 目标指令| Backend
</div>

### 源码运行时序图（依据 `CAMADA-UTFSM/REPO_ICUB` 中 `icub-lerobot/`）

核对源码仓库 `icub-lerobot/play_mujoco.py`（`_manual_vr_record`）、`lerobot-teleoperator-icubteleop/.../icubteleop.py`（`iCubTeleop`）与 `lerobot-robot-icub/.../icub_mujoco.py`（`iCubMuJoCo`），MuJoCo VR 录制主循环的实际调用链如下：

<div class="mermaid">
sequenceDiagram
    participant User as 操作员 / Quest 2
    participant Play as play_mujoco.py (_manual_vr_record)
    participant Tel as iCubTeleop
    participant Rob as iCubMuJoCo
    participant DS as LeRobotDataset

    Play->>DS: LeRobotDataset.create(repo_id, fps, features)
    Play->>Rob: robot.connect() / reset_cube_random()
    Play->>Tel: teleop.connect() (启动 ZeroMQ VR 接收线程)
    User->>Play: VR 按键 A 或控制台 1 开始录制
    loop 每帧控制周期 (fps)
        Play->>Rob: obs = robot.get_observation()
        Rob-->>Play: 99D 标量 + 3 路相机图像
        Play->>Tel: teleop.send_feedback(obs)
        Play->>Tel: act = teleop.get_action()
        Tel->>Tel: _process_vr_hands() / _process_vr_head() / viewer.sync()
        Tel-->>Play: 扁平动作字典 (rh/lh 位姿, gripper, gaze)
        Play->>Rob: robot.send_action(robot_action_to_send)
        loop 按 dt 累积步数执行 200 Hz 物理
            Rob->>Rob: 每 frame_skip 步执行 _solve_ik() + _interpolate_hands()
            Rob->>Rob: mujoco.mj_step(model, data)
        end
        Rob->>User: _stream_images() 经 ZeroMQ 回传头显
        Play->>DS: dataset.add_frame(frame)
    end
    alt 长按 VR B 键丢弃
        Play->>DS: dataset.clear_episode_buffer()
    else VR B 键或控制台 2 结束
        Play->>DS: dataset.save_episode()
    end
    Play->>DS: dataset.finalize()
</div>

## 📊 实验与主要贡献

全部实验数据与结论均核自论文 Sec. IV（Table I–II、Fig. 2–3）：

- **MuJoCo 基准任务与数据采集验证（Sec. IV-A，Table I）**：将 RoboSuite 的 **Block Lifting** 任务迁移至 iCub MuJoCo 环境（方块尺寸 `5 × 5 × 5 cm`，生成区 `10 × 10 cm`，桌面高 `0.60 m`，机器人根部高 `0.63 m`，成功抬升阈值 `≥ 0.65 m` 即离开桌面至少 `5 cm`），以 **50 Hz** 控制频率与 **200 Hz** 物理频率共采集 **50 条** VR 人类示教轨迹（每回合上限 600 步）。
- **SmolVLA 策略训练与闭环评测（Sec. IV-B、IV-C）**：
  - 使用 `SmolVLM2-500M` 骨干的 SmolVLA，在单张消费级 **RTX 3070 8GB** GPU（128 GB RAM、Intel Core i9-14900KF）上以 batch size `22`、学习率 `1 × 10^-4`（AdamW + 余弦衰减 + 1000 步 warmup）、Action Chunk 长度 `50` 训练 **20,000 步**（耗时约 **5 小时**）。
  - 在 **100 次**自主评测回合（每回合最长 `20 s`，要求抬升至 `≥ 0.65 m` 并稳定保持 `≥ 1.0 s`）中，仅靠 50 条示教即取得 **59.0%** 的任务成功率，策略稳定运行于 **30 Hz**，成功回合的平均完成时间为 **2.68 s**（论文明确说明该指标用于端到端管线可行性验证，而非与 ACT / Diffusion Policy 做横向 SOTA 对比）。
- **感官运动协调与失败归因（Sec. IV-C，Fig. 2–3）**：
  - 策略自发学会了隐式夹爪阈值（`≤ 0.1` 闭合，`0.4 ≤ gripper ≤ 0.6` 张开），且指端二值触觉信号与实际接触时序高度同步（论文注明触觉流在此阶段用于验证框架多模态采集能力，尚未单独消融其对操作性能的定量贡献）。
  - **41% 失败回合**归因于三类原因：（1）仿真初始化缺陷导致方块偶发与手臂直接碰撞而被物理引擎弹出工作空间；（2）视觉定位误差导致抓取偏移；（3）抬升阶段抓取不稳引发方块滑落。

## 🧮 具体实例：99 维观测拆解与单臂动作空间映射（Table I–II）

以论文 Table II 的 **Block Lifting** 端到端数据流为例，追踪单帧多模态张量如何从 MuJoCo 流入 SmolVLA 并转回底层控制：

1. **99 维标量观测构成**：
   - **本体感知（80 维）**：`22` 个关节位置 + `22` 个关节速度 + `22` 个关节力矩 + `14` 维双臂末端执行器位姿（左右手各 `3D 位置 + 4D 四元数` = `2 × 7 = 14`）。
   - **外感与触觉（19 维）**：`7` 维物体真值位姿（`3 + 4`）+ `6` 维双臂末端估计外力 + `6` 维二值触觉接触（双手各 `3` 根手指：拇指、食指、中指，`3 × 2 = 6`）。
   - 汇总：`22 + 22 + 22 + 14 + 7 + 6 + 6 = 99` 维标量，与 `3 × (320 × 3 × 240)` 三视角 RGB 流打包写入 LeRobot Parquet。
2. **11 维单臂动作输出与时间平滑**：
   - SmolVLA 在 `30 Hz` 下一次预测 `K = 50` 步动作块，每步包含 `7` 维右臂末端目标位姿、`1` 维抓握协同指令与 `3` 维凝视 IK 目标（`7 + 1 + 3 = 11`）。
   - 由于 `50` 步块边界处偶发轻微离散跳变，底层笛卡尔控制器通过 **1.0 s** 时间参数化轨迹插值滤除高频抖动，同时以 **200 Hz**（每 `0.005 s` 一步）推进接触物理，最终实现平均 **2.68 s** 完成 `≥ 5 cm` 的抓取抬升。

## ⚠️ 局限与未来方向

1. **当前验证限于单臂与仿真环境（Sec. IV-B、VI）**：虽然观测空间已完整记录双臂信息，但因开发期间真机维护及独立双臂笛卡尔控制器争夺共享躯干关节导致轨迹偏差，当前验证仅放开**右臂 11 维动作**且仅在 MuJoCo 中完成评测，尚未在物理 iCub 上开展真机策略迁移。
2. **仅输出运动学目标与触觉未消融（Sec. IV-C、VI）**：当前策略输出运动学末端位姿与位置目标，尚未利用 `iDynTree` 等多体动力学库实现基于力矩/柔顺控制（torque-based）的策略学习；触觉反馈也尚未做定量消融实验。
3. **未来三项扩展路线（Sec. VI）**：（1）向统一的**全身双臂笛卡尔控制**演进以充分利用躯干冗余自由度；（2）部署至**物理 iCub 平台**检验 Sim-to-Real 迁移与真实非结构环境鲁棒性；（3）结合 `iDynTree` 推进**力矩级策略学习**以研究物理柔顺交互。
