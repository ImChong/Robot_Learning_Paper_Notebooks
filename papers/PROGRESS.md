## 进度

### 基础路线图（当前）


| #   | 论文                                                                                           | 状态     | 日期         | 路线          |
| --- | -------------------------------------------------------------------------------------------- | ------ | ---------- | ----------- |
| 1   | PPO: Proximal Policy Optimization                                                            | ✅ 完成   | 2026-03-22 | 基础RL        |
| 2   | AWR: Advantage Weighted Regression                                                           | ✅ 完成   | 2026-03-22 | 基础RL        |
| 3   | DeepMimic: Example-Guided Deep RL of Physics-Based Character Skills                          | ✅ 完成   | 2026-03-26 | 精确模仿        |
| 4   | AMP: Adversarial Motion Priors for Stylized Physics-Based Character Control                  | ✅ 完成   | 2026-04-19 | 风格学习        |
| 5   | PHC: Perpetual Humanoid Control for Real-time Simulated Avatars                              | ⏳ 待读   | -          | 精确模仿        |
| 6   | ADD: Adversarial Disentanglement and Distillation                                            | ⏳ 待读   | -          | 风格学习        |
| 7   | ASE: Adversarial Skill Embeddings for Large-Scale Motion Control                             | ⏳ 待读   | -          | 技能组合        |
| 8   | CALM: Conditional Adversarial Latent Models for Directable Virtual Characters                | ⏳ 待读   | -          | 技能组合        |
| 9   | PULSE: Physically Plausible Universal Latent Skill Extraction                                | ⏳ 待读   | -          | 技能组合        |
| 10  | Diffusion Policy: Visuomotor Policy Learning via Action Diffusion                            | ⏳ 待读   | -          | 扩散+控制       |
| 11  | BeyondMimic: From Motion Tracking to Versatile Humanoid Control via Guided Diffusion         | ⏳ 待读   | -          | 扩散+控制       |
| 12  | Domain Randomization for Transferring Deep Neural Networks from Simulation to the Real World | ⏳ 待读   | -          | Sim-to-Real |
| 13  | LCP: Sim-to-Real Action Smoothing                                                            | ⏳ 待读   | -          | 基础RL        |
| 14  | Transformer: Attention Is All You Need                                                       | ✅ 完成   | 2026-09-30 | 基础架构        |
| 15  | SMP: Reusable Score-Matching Motion Priors for Physics-Based Character Control               | ✅ 完成   | 2026-10-03 | 风格学习+扩散     |


### ⭐ 高影响力精选（基础路线图之后优先读）

> 从 445 篇新论文中筛选出的高影响力工作。选择标准：🌟开源、经典/奠基性、与 RL/模仿学习运动控制高度相关、知名实验室代表作。

#### Whole-Body Control 核心


| #   | 论文                                                                                                             | 来源  | 理由                         |
| --- | -------------------------------------------------------------------------------------------------------------- | --- | -------------------------- |
| H1  | [Expressive Whole-Body Control for Humanoid Robots](https://arxiv.org/abs/2402.16796) 🌟                       | WBC | 开源，表达性全身控制的基础工作            |
| H2  | [HOVER: Versatile Neural Whole-Body Controller for Humanoid Robots](https://arxiv.org/abs/2410.21229) ✅ [笔记](03_High_Impact_Selection/HOVER_Versatile_Neural_Whole-Body_Controller/HOVER_Versatile_Neural_Whole-Body_Controller.md) | WBC | 通用神经 WBC，影响力极大             |
| H3  | [ExBody2: Advanced Expressive Humanoid Whole-Body Control](https://arxiv.org/abs/2412.13196)                   | WBC | ExBody 系列进化，实机验证           |
| H4  | [HugWBC: A Unified and General Humanoid Whole-Body Controller](https://arxiv.org/abs/2502.03206) ✅ [笔记](03_High_Impact_Selection/HugWBC_A_Unified_and_General_Humanoid_Whole-Body_Controller/HugWBC_A_Unified_and_General_Humanoid_Whole-Body_Controller.md) | WBC | 统一框架，工程参考价值高               |
| H5  | [SONIC: Supersizing Motion Tracking for Natural Humanoid Whole-Body Control](https://arxiv.org/abs/2511.07820) ✅ [笔记](03_High_Impact_Selection/SONIC_Supersizing_Motion_Tracking_for_Natural_Humanoid_Control/SONIC_Supersizing_Motion_Tracking_for_Natural_Humanoid_Control.md) | WBC | NVIDIA，大规模 motion tracking |
| H6  | [Learning from Massive Human Videos for Universal Humanoid Pose Control](https://arxiv.org/abs/2412.14172) ✅ [笔记](03_High_Impact_Selection/UH-1_Learning_from_Massive_Human_Videos_for_Universal_Humanoid_Pose_Control/UH-1_Learning_from_Massive_Human_Videos_for_Universal_Humanoid_Pose_Control.md) | WBC | UH-1，海量人类视频学习              |
| H31 | [MaskedMimic: Unified Physics-Based Character Control Through Masked Motion Inpainting](https://arxiv.org/abs/2409.14393) 🌟 ✅ [笔记](03_High_Impact_Selection/MaskedMimic_Unified_Physics-Based_Character_Control_Through_Masked_Motion_Inpainting/MaskedMimic_Unified_Physics-Based_Character_Control_Through_Masked_Motion_Inpainting.md) | WBC | NVIDIA，掩码动作补全统一角色控制，HOVER 的思路来源 |


#### 遥操作与模仿学习


| #   | 论文                                                                                                                 | 来源     | 理由                   |
| --- | ------------------------------------------------------------------------------------------------------------------ | ------ | -------------------- |
| H7  | [HumanPlus: Humanoid Shadowing and Imitation from Humans](https://arxiv.org/abs/2406.10454) 🌟                     | Teleop | Stanford，人形遥操作开山之作   |
| H30 | [Learning Human-to-Humanoid Real-Time Whole-Body Teleoperation](https://arxiv.org/abs/2403.04436) 🌟 ✅ [笔记](03_High_Impact_Selection/H2O_Learning_Human-to-Humanoid_Real-Time_Whole-Body_Teleoperation/H2O_Learning_Human-to-Humanoid_Real-Time_Whole-Body_Teleoperation.md) | Teleop | LeCAR-Lab，H2O，首个 RL 人形实时全身遥操作 |
| H8  | [OmniH2O: Universal and Dexterous Human-to-Humanoid Whole-Body Teleoperation](https://arxiv.org/abs/2406.08858) 🌟 | Teleop | LeCAR-Lab，通用 H2H 遥操作 |
| H9  | [HOMIE: Humanoid Loco-Manipulation with Isomorphic Exoskeleton Cockpit](https://arxiv.org/abs/2502.13013) ✅ [笔记](03_High_Impact_Selection/HOMIE_Humanoid_Loco-Manipulation_with_Isomorphic_Exoskeleton_Cockpit/HOMIE_Humanoid_Loco-Manipulation_with_Isomorphic_Exoskeleton_Cockpit.md) | Teleop | OpenRobotLab，外骨骼遥操作  |
| H28 | [Learning Fine-Grained Bimanual Manipulation with Low-Cost Hardware](https://arxiv.org/abs/2304.13705) ✅ [笔记](03_High_Impact_Selection/ACT_Learning_Fine-Grained_Bimanual_Manipulation_with_Low-Cost_Hardware/ACT_Learning_Fine-Grained_Bimanual_Manipulation_with_Low-Cost_Hardware.md) | Manip | ACT / ALOHA：动作分块 + 时间集成 + CVAE，十七幕动画与配音视频 |
| H10 | [EgoMimic: Scaling Imitation Learning via Egocentric Video](https://arxiv.org/abs/2410.24221) 🌟                   | Manip  | 自我中心视角模仿学习           |
| H11 | [Generalizable Humanoid Manipulation with Improved 3D Diffusion Policies](https://arxiv.org/abs/2410.10803) 🌟 ✅ [笔记](03_High_Impact_Selection/iDP3_Generalizable_Humanoid_Manipulation_with_3D_Diffusion_Policies/iDP3_Generalizable_Humanoid_Manipulation_with_3D_Diffusion_Policies.md) | Manip  | 泽洋杰，3D 扩散策略          |


#### Locomotion 经典


| #   | 论文                                                                                                       | 来源   | 理由                      |
| --- | -------------------------------------------------------------------------------------------------------- | ---- | ----------------------- |
| H12 | [Real-World Humanoid Locomotion with Reinforcement Learning](https://arxiv.org/abs/2303.03381) ✅ [笔记](03_High_Impact_Selection/Real-World_Humanoid_Locomotion_with_RL/Real-World_Humanoid_Locomotion_with_RL.md) | Loco | Berkeley，首个真实世界人形 RL 行走 |
| H13 | [Humanoid Locomotion as Next Token Prediction](https://arxiv.org/abs/2402.19469) ✅ [笔记](03_High_Impact_Selection/Humanoid_Locomotion_as_Next_Token_Prediction/Humanoid_Locomotion_as_Next_Token_Prediction.md) | Loco | 把运动控制建模为 token 预测，新范式   |
| H14 | [Humanoid Parkour Learning](https://arxiv.org/abs/2406.10759) ✅ [笔记](03_High_Impact_Selection/Humanoid_Parkour_Learning/Humanoid_Parkour_Learning.md) | Loco | 人形跑酷，高动态控制              |
| H15 | [Learning Sim-to-Real Humanoid Locomotion in 15 Minutes](https://arxiv.org/abs/2512.01996) ✅ [笔记](03_High_Impact_Selection/Learning_Sim-to-Real_Humanoid_Locomotion_in_15_Minutes/Learning_Sim-to-Real_Humanoid_Locomotion_in_15_Minutes.md) | Loco | 极快 sim-to-real，工程价值高    |
| H16 | [ECO: Energy-Constrained Optimization with RL for Humanoid Walking](https://arxiv.org/abs/2602.06445) 🌟 ✅ [笔记](03_High_Impact_Selection/ECO_Energy_Constrained_Optimization_with_RL_for_Humanoid_Walking/ECO_Energy_Constrained_Optimization_with_RL_for_Humanoid_Walking.md) | Loco | 能量优化行走，开源               |


#### Sim-to-Real & Foundation Model


| #   | 论文                                                                                                              | 来源    | 理由                          |
| --- | --------------------------------------------------------------------------------------------------------------- | ----- | --------------------------- |
| H17 | [Learning Agile and Dynamic Motor Skills for Legged Robots](https://arxiv.org/abs/1901.08652) ✅ [笔记](03_High_Impact_Selection/Learning_Agile_and_Dynamic_Motor_Skills_for_Legged_Robots/Learning_Agile_and_Dynamic_Motor_Skills_for_Legged_Robots.md) | S2R   | ANYmal 经典，sim-to-real RL 奠基 |
| H18 | [ASAP: Aligning Simulation and Real-World Physics for Agile Humanoid Skills](https://arxiv.org/abs/2502.01143) ✅ [笔记](03_High_Impact_Selection/ASAP_Aligning_Simulation_and_Real-World_Physics_for_Agile_Humanoid_Skills/ASAP_Aligning_Simulation_and_Real-World_Physics_for_Agile_Humanoid_Skills.md) | S2R   | sim-real 物理对齐（delta 动作对齐 + 仿真回灌微调） |
| H19 | [GR00T N1: An Open Foundation Model for Generalist Humanoid Robots](https://arxiv.org/abs/2503.14734) ✅ [笔记](03_High_Impact_Selection/GR00T_N1_Humanoid_Foundation_Model/GR00T_N1_Humanoid_Foundation_Model.md) | Manip | 双系统 VLA + 数据金字塔，开放权重 |
| H20 | [Behavior Foundation Model for Humanoid Robots](https://arxiv.org/abs/2509.13780) ✅ [笔记](03_High_Impact_Selection/Behavior_Foundation_Model_for_Humanoid_Robots/Behavior_Foundation_Model_for_Humanoid_Robots.md) | WBC   | 行为基础模型                      |
| H24 | [Perceptive Behavior Foundation Model: Adapting Human Motion Priors to Robot-Centric Terrain](https://arxiv.org/abs/2606.08059) 🌟 ✅ [笔记](03_High_Impact_Selection/Perceptive_BFM_Adapting_Human_Motion_Priors_to_Robot-Centric_Terrain/Perceptive_BFM_Adapting_Human_Motion_Priors_to_Robot-Centric_Terrain.md) | WBC   | 地形感知的行为基础模型，训练代码与 TCRS 开源 |
| H29 | [OpenVLA: An Open-Source Vision-Language-Action Model](https://arxiv.org/abs/2406.09246) 🌟 ✅ [笔记](03_High_Impact_Selection/OpenVLA_An_Open-Source_Vision-Language-Action_Model/OpenVLA_An_Open-Source_Vision-Language-Action_Model.md) | Manip | 开源 7B 离散 token VLA，97 万条真机预训练 + 单卡 LoRA 微调，十七幕动画与配音视频 |
| H25 | [π0: A Vision-Language-Action Flow Model for General Robot Control](https://arxiv.org/abs/2410.24164) 🌟 ✅ [笔记](03_High_Impact_Selection/Pi0_A_Vision-Language-Action_Flow_Model_for_General_Robot_Control/Pi0_A_Vision-Language-Action_Flow_Model_for_General_Robot_Control.md) | Manip | 流匹配 VLA，openpi 开源权重 |
| H26 | [π0.5: a Vision-Language-Action Model with Open-World Generalization](https://arxiv.org/abs/2504.16054) 🌟 ✅ [笔记](03_High_Impact_Selection/Pi05_A_Vision-Language-Action_Model_with_Open-World_Generalization/Pi05_A_Vision-Language-Action_Model_with_Open-World_Generalization.md) | Manip | 异构协同训练，陌生家庭里做长程家务 |
| H27 | [Learning Agile Soccer Skills for a Bipedal Robot with Deep Reinforcement Learning](https://arxiv.org/abs/2304.13653) ✅ [笔记](03_High_Impact_Selection/Learning_Agile_Soccer_Skills_for_a_Bipedal_Robot_with_Deep_RL/Learning_Agile_Soccer_Skills_for_a_Bipedal_Robot_with_Deep_RL.md) | S2R | DeepMind OP3 足球，小人形零样本 sim-to-real |
| H32 | [Dream to Control: Learning Behaviors by Latent Imagination](https://arxiv.org/abs/1912.01603) 🌟 ✅ [笔记](03_High_Impact_Selection/Dreamer_Learning_Behaviors_by_Latent_Imagination/Dreamer_Learning_Behaviors_by_Latent_Imagination.md) | WM | Dreamer（含前作 PlaNet），潜空间世界模型 + 想象中学策略 |
| H33 | [Learning Universal Policies via Text-Guided Video Generation](https://arxiv.org/abs/2302.00111) ✅ [笔记](03_High_Impact_Selection/UniPi_Learning_Universal_Policies_via_Text-Guided_Video_Generation/UniPi_Learning_Universal_Policies_via_Text-Guided_Video_Generation.md) | WM | UniPi，文本条件视频生成当规划器 + 逆动力学出动作 |
| H34 | [Cosmos Policy: Fine-Tuning Video Models for Visuomotor Control and Planning](https://arxiv.org/abs/2601.16163) 🌟 ✅ [笔记](03_High_Impact_Selection/Cosmos_Policy_Fine-Tuning_Video_Models_for_Visuomotor_Control_and_Planning/Cosmos_Policy_Fine-Tuning_Video_Models_for_Visuomotor_Control_and_Planning.md) | WM | 视频模型一次后训练同时当策略、世界模型与价值函数 |


#### 仿真平台 & 工具


| #   | 论文                                                                                                                         | 来源  | 理由                 |
| --- | -------------------------------------------------------------------------------------------------------------------------- | --- | ------------------ |
| H21 | [Humanoid-Gym: RL for Humanoid Robot with Zero-Shot Sim2Real Transfer](https://arxiv.org/abs/2404.05695) ✅ [笔记](03_High_Impact_Selection/Humanoid-Gym_Zero-Shot_Sim2Real_Transfer/Humanoid-Gym_Zero-Shot_Sim2Real_Transfer.md) | Sim | 人形机器人 RL 训练平台      |
| H22 | [HumanoidBench: Simulated Humanoid Benchmark for Whole-Body Locomotion and Manipulation](https://arxiv.org/abs/2403.10506) | Sim | 标准 benchmark       |
| H23 | [BEHAVIOR Robot Suite: Real-World Whole-Body Manipulation for Everyday Tasks](https://arxiv.org/abs/2503.05652) 🌟 ✅ [笔记](03_High_Impact_Selection/BEHAVIOR_Robot_Suite_Streamlining_Real-World_Whole-Body_Manipulation/BEHAVIOR_Robot_Suite_Streamlining_Real-World_Whole-Body_Manipulation.md) | Sim | 真实世界全身操作 benchmark |
| 14   | [Toward Reliable Sim-to-Real Predictability for MoE-based Robust Quadrupedal Locomotion](https://arxiv.org/abs/2602.00678) | 2026.02 |  | ⏳ 待读 |
| 15   | [AME-2: Agile and Generalized Legged Locomotion via Attention-Based Neural Map Encoding](https://arxiv.org/abs/2601.08485) ✅ [笔记](05_Locomotion/AME-2__Agile_and_Generalized_Legged_Locomotion_via_Attention-Based_Neural_Map_Encoding/AME-2__Agile_and_Generalized_Legged_Locomotion_via_Attention-Based_Neural_Map_Encoding.md) | 2026.01 | 2026-08-01 | ✅ 已总结 |
| 16   | [Gait-Adaptive Perceptive Humanoid Locomotion with Real-Time Under-Base Terrain Reconstruction](https://arxiv.org/abs/2512.07464) | 2025.12 |  | ⏳ 待读 |
| 17   | [Reference-Free Sampling-Based Model Predictive Control](https://arxiv.org/abs/2511.19204) | 2025.11 |  | ⏳ 待读 |
| 18   | [Learning a Vision-Based Footstep Planner for Hierarchical Walking Control](https://arxiv.org/abs/2510.12215) | 2025.10 |  | ⏳ 待读 |
| 19   | [PHUMA: Physically-Grounded Humanoid Locomotion Dataset](https://arxiv.org/abs/2510.26236) | 2025.10 |  | ⏳ 待读 |
| 20   | [Gait-Conditioned RL with Multi-Phase Curriculum for Humanoid Locomotion](https://arxiv.org/abs/2505.20619) | 2025.05 |  | ⏳ 待读 |
| 21   | [Distillation-PPO: A Novel Two-Stage RL Framework for Humanoid Robot Perceptive Locomotion](https://arxiv.org/abs/2503.08299) | 2025.03 |  | ⏳ 待读 |
| 22   | Adapting Humanoid Locomotion over Challenging Terrain via Two-Phase Training | 2024.10 |  | ⏳ 待读 |
| 23   | [Sampling-Based System Identification with Active Exploration for Legged Robot Sim2Real Learning](https://arxiv.org/abs/2505.14266) ✅ [笔记](10_Sim-to-Real/SPI-Active__Sampling-Based_System_Identification_with_Active_Exploration/SPI-Active__Sampling-Based_System_Identification_with_Active_Exploration.md) | 2025.05 |  | ✅ 已总结 |


### Loco-Manipulation and Whole-Body-Control


| #   | 论文                                                                                                                                                               | 日期         | 🌟  | 状态   |
| --- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------- | --- | ---- |
| 1516  | [PPATO: Whole-Body Trajectory Optimization with a Tracking-Policy Prior for Humanoid-Object Interaction](https://arxiv.org/abs/2612.41247) | 2026.12 |   | ⏳ 待读 |
| 1517  | [YanLing: Contact-Centric Humanoid Skill Learning from Language and Human Demonstrations](https://arxiv.org/abs/2612.41243) | 2026.12 | 🌟 | ⏳ 待读 |
| 1518  | [Hi-H2H: Human Motion Mid-Training for Data-Efficient Humanoid Learning](https://arxiv.org/abs/2612.40758) | 2026.12 |   | ⏳ 待读 |
| 1519  | [SteerWBC: Precise and Steerable Whole-Body Control for Humanoids](https://arxiv.org/abs/2612.40660) | 2026.12 |   | ⏳ 待读 |
| 1520  | [SSPARC: Stable Streaming Parallel Text-to-Motion Humanoid Robot Controller](https://arxiv.org/abs/2612.39819) | 2026.12 | 🌟 | ⏳ 待读 |
| 1521  | [MimicNow: Full-Coverage, Large-Scale Motion Tracking in Minutes via World-Model Curricula](https://arxiv.org/abs/2612.39768) | 2026.12 | 🌟 | ⏳ 待读 |
| 1522  | [LatentBFM: A Latent-Predictive Behavioral Foundation Model for Zero-Shot Humanoid Whole-Body Control](https://arxiv.org/abs/2612.39159) | 2026.12 |   | ⏳ 待读 |
| 1523  | [Keep-In-Touch (KIT): Preserving Task-Critical Contact in Humanoid Loco-Manipulation Using Generated Human Video](https://arxiv.org/abs/2612.37691) | 2026.12 |   | ⏳ 待读 |
| 1524  | [MemSeek: Learning Whole-Body Search and Spatial-Memory Recall for Humanoid VLAs](https://arxiv.org/abs/2612.36166) | 2026.12 |   | ⏳ 待读 |
| 1525  | [HomeBody: A Humanoid That Explores, Remembers, and Acts on Its Own](https://arxiv.org/abs/2612.36163) | 2026.12 | 🌟 | ⏳ 待读 |
| 1526  | [Do as SIMON Says: Agentic Self-Improving Motion Synthesis for Humanoid Robots](https://arxiv.org/abs/2612.35514) | 2026.12 |   | ⏳ 待读 |
| 1527  | [CoLM: Controllable Generation for Text-Driven Humanoid Loco-Manipulation](https://arxiv.org/abs/2612.35354) | 2026.12 |   | ⏳ 待读 |
| 1528  | [From Dive to Rise: Motion-Driven Humanoid Goalkeeping with Diving Saves and Whole-Body Recovery](https://arxiv.org/abs/2612.35238) | 2026.12 |   | ⏳ 待读 |
| 1529  | [REARVIEW: A Memory-Augmented World-Action Model with Key-Moment Lookahead for Humanoid Whole-Body Manipulation](https://arxiv.org/abs/2612.35153) | 2026.12 |   | ⏳ 待读 |
| 1530  | [A Cross-Embodiment Agent for Humanoid Loco-Manipulation](https://arxiv.org/abs/2612.35138) | 2026.12 |   | ⏳ 待读 |
| 1531  | [UDA: Universal Dynamics Alignment for Humanoid Loco-Manipulation](https://arxiv.org/abs/2612.34636) | 2026.12 |   | ⏳ 待读 |
| 1532  | [MirrorMan: Closing the Loop from Monocular Video to Real-Time Humanoid Imitation](https://arxiv.org/abs/2612.34555) | 2026.12 |   | ⏳ 待读 |
| 1533  | [SemMimic: Language as the Reference for Humanoid Control](https://arxiv.org/abs/2612.34482) | 2026.12 |   | ⏳ 待读 |
| 1534  | [Counterfactual Residual Learning for Arm-Induced Dynamic Coupling in Wheeled Bipedal Robots](https://arxiv.org/abs/2612.34182) | 2026.12 |   | ⏳ 待读 |
| 1535  | [RITE: Reference Interrupts for Time-Critical Evasion in Humanoids](https://arxiv.org/abs/2612.33269) | 2026.12 |   | ⏳ 待读 |
| 1536  | [Density-Aware Policy Adaptation for Reference-Guided Whole-Body Loco-Manipulation](https://arxiv.org/abs/2612.32859) | 2026.12 |   | ⏳ 待读 |
| 1537  | [WBC-Agent: Scaling Self-Improving Agents for Humanoid Whole-Body Control](https://arxiv.org/abs/2612.32725) | 2026.12 |   | ⏳ 待读 |
| 1538  | [PACEM: A Policy-Aware Coverage Expansion Method for Iterative Self-Augmentation of Humanoid Motion Libraries](https://arxiv.org/abs/2612.32191) | 2026.12 |   | ⏳ 待读 |
| 1539  | [CodeMotion: Agentic, Teleop-Free Humanoid Loco-Manipulation Data Generation with Human Motion Priors](https://arxiv.org/abs/2612.32134) | 2026.12 |   | ⏳ 待读 |
| 1540  | [When Does a Spare Arm Steady the Torso? Reach-Dependent Counterbalancing on a Full-Size Humanoid with Learned Locomotion Policies](https://arxiv.org/abs/2612.31783) | 2026.12 |   | ⏳ 待读 |
| 1541  | [Mimic-Free Humanoid Loco-Manipulation via Agentic Reset Synthesis](https://arxiv.org/abs/2612.31359) | 2026.12 |   | ⏳ 待读 |
| 1542  | [Equipment-Aware Whole-Body Learning for Humanoid Maneuvering of Nonholonomic Wheeled Equipment](https://arxiv.org/abs/2612.30814) | 2026.12 |   | ⏳ 待读 |
| 1543  | [PhyRes: Retargeting Humanoid Motion for the Controller, Not the Pose](https://arxiv.org/abs/2612.30626) | 2026.12 |   | ⏳ 待读 |
| 1544  | [Predictive Auxiliary Objective for Payload-Adaptive Multi-Motion Humanoid Balancing](https://arxiv.org/abs/2612.30428) | 2026.12 |   | ⏳ 待读 |
| 1545  | [STANCE: Contact-Routed World Models for Differentiable Humanoid Control](https://arxiv.org/abs/2612.30257) | 2026.12 |   | ⏳ 待读 |
| 1546  | [InterHarness: Agentic Synthesis of Diverse Dexterous Humanoid Loco-Manipulation](https://arxiv.org/abs/2612.29980) | 2026.12 |   | ⏳ 待读 |
| 1547  | [Targeted Reinforcement Learning via Agentic Programmatic Exploration](https://arxiv.org/abs/2612.29497) | 2026.12 |   | ⏳ 待读 |
| 1434  | [SuperSONIC: Scaling and Unifying Perceptive Skills for Humanoid Loco-manipulation](https://nvlabs.github.io/SuperSONIC/SuperSONIC_v0.pdf) ✅ [笔记](04_Loco-Manipulation_and_WBC/SuperSONIC__Scaling_and_Unifying_Perceptive_Skills/SuperSONIC__Scaling_and_Unifying_Perceptive_Skills.md) | 2026.12 |   | ✅ 已总结 |
| 1435  | [ReSoccer: Learning Generalized Humanoid Soccer Skills via Human-in-the-Loop Recursive Improvement](https://arxiv.org/abs/2612.28589) ✅ [笔记](04_Loco-Manipulation_and_WBC/ReSoccer__Learning_Generalized_Humanoid_Soccer_Skills/ReSoccer__Learning_Generalized_Humanoid_Soccer_Skills.md) | 2026.12 |   | ✅ 已总结 |
| 1436  | [FreeStrike: Learning Humanoid Badminton with Compatible Task Objectives](https://arxiv.org/abs/2612.26546) | 2026.12 | 🌟 | ⏳ 待读 |
| 1437  | [MooM: A Unified Multimodal Motion Engine for Heterogeneous Humanoids](https://arxiv.org/abs/2612.26521) | 2026.12 |   | ⏳ 待读 |
| 1438  | [HOI2ROI: Toward Reliable Indoor Humanoid Loco-Manipulation from Generated Human-Object Interaction](https://arxiv.org/abs/2612.26246) | 2026.12 |   | ⏳ 待读 |
| 1439  | [Extending Behavior Foundation Models for Interaction-Aware Humanoid Control](https://arxiv.org/abs/2612.26057) | 2026.12 |   | ⏳ 待读 |
| 1440  | [EgoTrack: Learning Humanoid Loco-Manipulation from Human Egocentric Demonstrations](https://arxiv.org/abs/2612.25410) | 2026.12 |   | ⏳ 待读 |
| 1441  | [XRetarget: Cross-Robot Humanoid Motion Retargeting via Transfer of Link Orientations and Foot-Contact Timing](https://arxiv.org/abs/2612.23821) | 2026.12 |   | ⏳ 待读 |
| 1442  | [Σ₀: From Human Interaction and Motion to Humanoid Loco-Manipulation](https://arxiv.org/abs/2612.23701) | 2026.12 |   | ⏳ 待读 |
| 1443  | [Super Visual Mimic: Learning Perceptive Humanoid Control in Hours](https://arxiv.org/abs/2612.23596) | 2026.12 | 🌟 | ⏳ 待读 |
| 1444  | [Human, Meta-Human, Humanoid: One Small Step Toward Scaling Whole-Body Dexterous Humanoid Data from Third-Person Videos](https://arxiv.org/abs/2612.23185) | 2026.12 |   | ⏳ 待读 |
| 1445  | [SuperSafe: Safe Humanoid Whole-Body Control via Constrained Reinforcement Learning](https://arxiv.org/abs/2612.22962) | 2026.12 |   | ⏳ 待读 |
| 1446  | [Playing to Their Strengths: Matching Task Objectives to Humanoid Motion-Tracker Capabilities](https://arxiv.org/abs/2612.22832) | 2026.12 |   | ⏳ 待读 |
| 1447  | [Direct Text-Driven Humanoid Control as Motion Diffusion](https://arxiv.org/abs/2612.22772) | 2026.12 | 🌟 | ⏳ 待读 |
| 1448  | [DynaFlow+: Unifying Humanoid Motion Tracking and Generation via Dynamics-Embedded Flow Matching](https://arxiv.org/abs/2612.22298) | 2026.12 |   | ⏳ 待读 |
| 1449  | [AGenCode: Agents Synthesize Generalizable Low-Level Code Policies for Dexterous Manipulation and Humanoid Control](https://arxiv.org/abs/2612.20951) | 2026.12 | 🌟 | ⏳ 待读 |
| 1450  | [SeeBFM: Behavior Foundation Model That Sees](https://arxiv.org/abs/2612.20633) | 2026.12 |   | ⏳ 待读 |
| 1451  | [Floating-Base Distillation: Accelerating RL Skill Training over Humanoid Whole-Body Controllers](https://arxiv.org/abs/2612.19425) | 2026.12 |   | ⏳ 待读 |
| 1452  | [DexAnchor: Relation-Space Retargeting for Body-Referenced Geometry on Dexterous Humanoids](https://arxiv.org/abs/2612.18819) | 2026.12 |   | ⏳ 待读 |
| 1453  | [Dynamic Whole-Body Optimization for Humanoid Heavy Lifting: Real-Time Control and Dynamic Retargeting](https://arxiv.org/abs/2612.18778) | 2026.12 |   | ⏳ 待读 |
| 1454  | [Thinker-RSI: A Self-Improving Agentic Harness for Humanoid Robot](https://arxiv.org/abs/2612.18668) | 2026.12 |   | ⏳ 待读 |
| 1455  | [SHADOW: Steering Generalist Humanoid Control through Terrain and Contact Gradients](https://arxiv.org/abs/2612.18505) | 2026.12 |   | ⏳ 待读 |
| 1456  | [Σ-0: Learning Humanoid Dexterous Whole-Body Manipulation from Any Demonstration](https://arxiv.org/abs/2612.18396) | 2026.12 |   | ⏳ 待读 |
| 1457  | [Kin-Π: Physics-Normalized Policies for Zero-Shot Humanoid Control](https://arxiv.org/abs/2612.18220) | 2026.12 |   | ⏳ 待读 |
| 1458  | [Model-Based Reinforcement Learning Through Hybrid Transitions](https://arxiv.org/abs/2612.17195) | 2026.12 |   | ⏳ 待读 |
| 1459  | [STARFlow Policy: Learning Robot Actions with Normalizing Flows](https://arxiv.org/abs/2612.16334) | 2026.12 |   | ⏳ 待读 |
| 1460  | [Principal Policy Refinement](https://arxiv.org/abs/2612.14365) | 2026.12 |   | ⏳ 待读 |
| 1461  | [Balanced Population Evolution for Coordinated Teamplay in Multi-Agent Robot Soccer](https://arxiv.org/abs/2612.14348) | 2026.12 |   | ⏳ 待读 |
| 1462  | [Listen, Speak, and Move: Controllable Whole-Body Conversational Interaction from Avatars to Humanoids](https://arxiv.org/abs/2612.12202) | 2026.12 |   | ⏳ 待读 |
| 1463  | [Kinodynamic Motion Diffusion via Temporal-Difference Learning](https://arxiv.org/abs/2612.12040) | 2026.12 |   | ⏳ 待读 |
| 1464  | [The Blind Skateboarder: Unlocking Dexterous Robotic Skateboarding via Interactive Perception, CoRL 2026 Workshop on Contact-Rich Loco-Manipulation](https://arxiv.org/abs/2612.11084) | 2026.12 |   | ⏳ 待读 |
| 1465  | [MuscleMan: Safe Humanoid Whole-Body Dexterous Loco-Manipulation of Heavy Objects, CoRL 2026 Workshop on Contact-Rich Loco-Manipulation](https://arxiv.org/abs/2612.10181) | 2026.12 |   | ⏳ 待读 |
| 1466  | [Physics-Aware Retargeting and Minute-Scale Motion Tracking on a Real Robot](https://arxiv.org/abs/2612.09601) | 2026.12 |   | ⏳ 待读 |
| 1467  | [Ensemble World Models for Multi-Agent Reinforcement Learning in Cooperative Robotics](https://arxiv.org/abs/2612.09071) | 2026.12 |   | ⏳ 待读 |
| 1468  | [PhysBridge: Learning Humanoid Skill Transitions to Target Motion States](https://arxiv.org/abs/2612.09024) | 2026.12 |   | ⏳ 待读 |
| 1469  | [Learning What Rewards Cannot Teach: A Ball-Conditioned Motion Prior for Humanoid Racket Sports](https://arxiv.org/abs/2612.08939) | 2026.12 |   | ⏳ 待读 |
| 1470  | [Vision-Based Punch Evasion and Rapid Stance Recovery for Humanoid Boxing Defense](https://arxiv.org/abs/2612.08611) | 2026.12 |   | ⏳ 待读 |
| 1471  | [CURRY: A Vision-Conditioned Residual Learning Framework for Agile Whole-Body Loco-Manipulation](https://arxiv.org/abs/2612.06923) | 2026.12 |   | ⏳ 待读 |
| 1472  | [Thinking Faster: Direct Control vs Code as Policy vs PPO in Fast Dynamics](https://arxiv.org/abs/2612.06920) | 2026.12 | 🌟 | ⏳ 待读 |
| 1403  | [CanonMimic: A Canonical Interface for Zero-Shot Motion Tracking on Unseen Humanoids](https://arxiv.org/abs/2612.17317) | 2026.12 |   | ⏳ 待读 |
| 1404  | [TrackBack: Improving Humanoid Motion Executability via Closed-Loop Execution Feedback](https://arxiv.org/abs/2612.16392) | 2026.12 |   | ⏳ 待读 |
| 1405  | [Reflexshield: force-estimated action blending for compliant humanoid control](https://arxiv.org/abs/2612.16264) | 2026.12 |   | ⏳ 待读 |
| 1406  | [Emelia: An Exploration-Mastery-Distillation Loop for Generalizable Humanoid Locomanipulation](https://arxiv.org/abs/2612.16207) | 2026.12 |   | ⏳ 待读 |
| 1407  | [OnCue: Reusing a Humanoid Whole-Body Policy for Precision Manipulation](https://arxiv.org/abs/2612.16075) | 2026.12 |   | ⏳ 待读 |
| 1408  | [BodyHarness: An Efficient Path Toward General-Purpose Humanoid Autonomy](https://arxiv.org/abs/2612.16041) | 2026.12 |   | ⏳ 待读 |
| 1409  | [Proprioceptive Generalist Humanoid Skateboarding Trick Lines Distilled from Reference-Free Specialist RL Trick Policies](https://arxiv.org/abs/2612.13867) | 2026.12 |   | ⏳ 待读 |
| 1410  | [WholeDex: Hand Pose as an Interface for Whole-Body Dexterous Interaction Generation from Human Videos](https://arxiv.org/abs/2612.13359) | 2026.12 |   | ⏳ 待读 |
| 1411  | [Motion Atlas: Zero-Shot Humanoid Control via Execution-Aware Graph Search](https://arxiv.org/abs/2612.12968) | 2026.12 |   | ⏳ 待读 |
| 1412  | [Forget-Me-Not: Long-horizon Visual Memory for Humanoid Control with Large-Scale Reinforcement Learning](https://arxiv.org/abs/2612.12774) | 2026.12 |   | ⏳ 待读 |
| 1413  | [Motion2Force: Motion-Conditioned Interaction-Force Augmentation for Humanoid Whole-Body Control](https://arxiv.org/abs/2612.12764) | 2026.12 |   | ⏳ 待读 |
| 1414  | [Contact as a Unified World-Model Interface for Humanoid Whole-Body Interaction](https://arxiv.org/abs/2612.12429) | 2026.12 |   | ⏳ 待读 |
| 1415  | [OneExo: From One Demonstration to Generalizable Humanoid Loco-Manipulation with Exocentric Imagination](https://arxiv.org/abs/2612.10940) | 2026.12 |   | ⏳ 待读 |
| 1416  | [WE-Dream: Generalizable Humanoid World-Action Models with Latent-Action Pretraining and Routed Attention](https://arxiv.org/abs/2612.10741) | 2026.12 | 🌟 | ⏳ 待读 |
| 1417  | [EMBODY: From Egocentric Human Demonstrations to Whole-Body Humanoid Loco-Manipulation](https://arxiv.org/abs/2612.10702) | 2026.12 |   | ⏳ 待读 |
| 1418  | [SParseToBody: Automated Loco-Manipulation Generation via Agentic Sparse Whole-Body Control](https://arxiv.org/abs/2612.09664) | 2026.12 |   | ⏳ 待读 |
| 1419  | [BeyondContact: Function-Aware Retargeting of Human-Object Interactions to Humanoids and New Objects](https://arxiv.org/abs/2612.08389) | 2026.12 |   | ⏳ 待读 |
| 1420  | [AgentHOI: A Promptable Agentic Framework for Robust Humanoid-Object Interaction](https://arxiv.org/abs/2612.07435) | 2026.12 |   | ⏳ 待读 |
| 1421  | [AutoStageRL: From Human Video to Long-Horizon Loco-Manipulation Across Embodiments](https://arxiv.org/abs/2612.06980) | 2026.12 |   | ⏳ 待读 |
| 1422  | [Ψ₀.₁: A Steerable Humanoid VLA Model for Long-Horizon Loco-Manipulation](https://arxiv.org/abs/2612.06431) | 2026.12 |   | ⏳ 待读 |
| 1320  | [RoboMo: Bridging Humanoid Motion Generation and Whole-Body Dynamics via a Motion-Tracker-Guided Differentiable World Model](https://arxiv.org/abs/2612.06159) ✅ [笔记](04_Loco-Manipulation_and_WBC/RoboMo__Bridging_Humanoid_Motion_Generation_and_Whole-Body_Dynamics/RoboMo__Bridging_Humanoid_Motion_Generation_and_Whole-Body_Dynamics.md) | 2026.12 |   | ✅ 已总结 |
| 1321  | [ADLIB: Agentic Motion Adaptation on Demand for Humanoid Loco-Manipulation with Improvised Behaviors](https://arxiv.org/abs/2612.05833) | 2026.12 |   | ⏳ 待读 |
| 1322  | [Thor2: Force-Aware Humanoid Whole-Body Control from Aligned Motion-Force Priors](https://arxiv.org/abs/2612.05666) | 2026.12 |   | ⏳ 待读 |
| 1323  | [Taming First-Order Gradients in Differentiable World Models for Agile Humanoid Control](https://arxiv.org/abs/2612.05318) | 2026.12 |   | ⏳ 待读 |
| 1324  | [Zero-Tracker: Enabling Zero-Shot Cross-Embodiment Whole-Body Tracking via Dual-Space Jacobian Transformers](https://arxiv.org/abs/2612.05294) | 2026.12 |   | ⏳ 待读 |
| 1325  | [MotionRelay: Real-Time Generation and Continuous Execution of Long-Horizon Humanoid Motions](https://arxiv.org/abs/2612.05191) | 2026.12 |   | ⏳ 待读 |
| 1326  | [EgoCo: From Egocentric Perception to Object-Centric Collaborative Carrying](https://arxiv.org/abs/2612.04361) | 2026.12 |   | ⏳ 待读 |
| 1327  | [SomaWAM: Learning How the Body Meets the World](https://arxiv.org/abs/2612.04358) | 2026.12 |   | ⏳ 待读 |
| 1328  | [EMR: Efficient and High-Fidelity Motion Retargeting for Humanoids and Dexterous Hands](https://arxiv.org/abs/2612.03948) | 2026.12 |   | ⏳ 待读 |
| 1329  | [Beyond Hitting: Learning Diverse Humanoid Badminton Skills with Targeted Return Control](https://arxiv.org/abs/2612.03794) | 2026.12 |   | ⏳ 待读 |
| 1330  | [Learning Cross-Semantic Force Residuals for Whole-Body Humanoid Manipulation](https://arxiv.org/abs/2612.03218) | 2026.12 |   | ⏳ 待读 |
| 1331  | [Safety-Conditioned Motion Tracking for Humanoid Robots](https://arxiv.org/abs/2612.03087) | 2026.12 |   | ⏳ 待读 |
| 1332  | [TeamField: Reinforcement Learning for Humanoid Teams with Cooperative Motion Fields](https://arxiv.org/abs/2612.01924) | 2026.12 |   | ⏳ 待读 |
| 1333  | [PoolBot: A Humanoid Robot for Playing Complete Racks of Pool](https://arxiv.org/abs/2612.01696) | 2026.12 | 🌟 | ⏳ 待读 |
| 1334  | [Re-enact, Don't Reconstruct: Compiling Human Videos into Physically Grounded Humanoid Data](https://arxiv.org/abs/2612.01632) | 2026.12 |   | ⏳ 待读 |
| 1335  | [DQ-Flow: Depth-Supervised Query Flow Matching for Humanoid Whole-Body Loco-Manipulation](https://arxiv.org/abs/2612.01427) | 2026.12 |   | ⏳ 待读 |
| 1336  | [DexIC: Dexterous Humanoid Agile Object Interaction Control and Skill Composition via World Models](https://arxiv.org/abs/2612.01123) | 2026.12 |   | ⏳ 待读 |
| 1337  | [Reciprocal World-Action Pretraining for Action-Only Control Across Embodiments](https://arxiv.org/abs/2612.00657) | 2026.12 |   | ⏳ 待读 |
| 1338  | [Perceptive whole-body loco-manipulation in the wild](https://arxiv.org/abs/2612.00607) | 2026.12 |   | ⏳ 待读 |
| 1339  | [WB-RSI: Recursive Self-Improvement for Humanoid Whole-Body Manipulation through World-Model Planning and Active Perception](https://arxiv.org/abs/2611.41697) | 2026.11 |   | ⏳ 待读 |
| 1340  | [RAPID: Architecture-Agnostic Post-Training for Real-World Humanoid Manipulation](https://arxiv.org/abs/2611.41658) | 2026.11 |   | ⏳ 待读 |
| 1341  | [HoloMotion-2 Technical Report](https://arxiv.org/abs/2611.41643) | 2026.11 |   | ⏳ 待读 |
| 1342  | [RoboNoid: Scaling Humanoid Intelligence through Agentic Composition and Adaptation](https://arxiv.org/abs/2611.41507) | 2026.11 |   | ⏳ 待读 |
| 1343  | [Toward Robust, Contact-aware, and Autonomous Humanoid Loco-manipulation](https://arxiv.org/abs/2611.40646) | 2026.11 |   | ⏳ 待读 |
| 1344  | [X-Box: Hierarchical Cross-Embodiment Boxing for Humanoid Robots](https://arxiv.org/abs/2611.40488) | 2026.11 |   | ⏳ 待读 |
| 1345  | [Holosoma-Tracker: Open, Reproducible, and Deployable Humanoid Whole-body Tracking](https://arxiv.org/abs/2611.40248) | 2026.11 |   | ⏳ 待读 |
| 1346  | [Towards Adaptive Whole-Body Control for Humanoid Loco-Manipulation of Coupled Loads](https://arxiv.org/abs/2612.00188) | 2026.11 |   | ⏳ 待读 |
| 1347  | [HoloMotion-1.5: Training a 0.4B MoE Transformer for Humanoid Motion Tracking on 10,000+ Hours of Data within 100 GPU-Hours](https://arxiv.org/abs/2611.39976) | 2026.11 |   | ⏳ 待读 |
| 1348  | [∇PO: Ultra-Efficient Policy Optimization Through Environment Gradients](https://arxiv.org/abs/2611.39503) | 2026.11 |   | ⏳ 待读 |
| 1349  | [Intent-Aware Whole-Body Coordination for Human-Humanoid Collaborative Transport](https://arxiv.org/abs/2611.39356) | 2026.11 |   | ⏳ 待读 |
| 1350  | [ATLAS: Agentic Harness for Whole-Body Intelligence from Human Video](https://arxiv.org/abs/2611.39194) | 2026.11 |   | ⏳ 待读 |
| 1351  | [FMP: Flow-Matching Motion Prior for Humanoid Control](https://arxiv.org/abs/2611.38630) | 2026.11 |   | ⏳ 待读 |
| 1352  | [ALV: Advancing Whole-Body Intelligence in Reverse, from Action to Language to Vision](https://arxiv.org/abs/2611.37854) | 2026.11 |   | ⏳ 待读 |
| 1353  | [Predicting Body-Part Engagement for Humanoid Loco-Manipulation](https://arxiv.org/abs/2611.37025) | 2026.11 |   | ⏳ 待读 |
| 1354  | [PIVOT: Learning Cooperative Humanoid Loco-Manipulation in Confined Spaces](https://arxiv.org/abs/2611.36906) | 2026.11 |   | ⏳ 待读 |
| 1355  | [POINT: Robust Humanoid Tennis on Real-World Courts with Single-View Perception](https://arxiv.org/abs/2611.36413) | 2026.11 |   | ⏳ 待读 |
| 1356  | [HuScale: Scalable Task-Level Data Generation for Humanoid Loco-Manipulation with KeypointVLA](https://arxiv.org/abs/2611.36260) | 2026.11 |   | ⏳ 待读 |
| 1357  | [COACT: Learning Human-Humanoid Collaborative Carrying via Contact-Guided Motion Tracking](https://arxiv.org/abs/2611.35808) | 2026.11 |   | ⏳ 待读 |
| 1358  | [VIRGO: A Visuomotor Generalist for Whole-Body Humanoid Interaction](https://arxiv.org/abs/2611.35328) | 2026.11 |   | ⏳ 待读 |
| 1284  | [InfiniDanceRobot: A Streaming and Closed-Loop Music-driven Dance Generation for Humanoid Robot](https://openreview.net/forum?id=93leGzRaPV) | 2026.11 |   | ⏳ 待读 |
| 1285  | [EVOLVE: Egocentric Vision-based Humanoid Loco-Manipulation via Demonstration Editing](https://openreview.net/forum?id=qF26obIUEX) | 2026.11 |   | ⏳ 待读 |
| 1286  | [Learning Functional Compliance in Whole-body Manipulation](https://openreview.net/forum?id=wALhOwQWnx) | 2026.11 |   | ⏳ 待读 |
| 1287  | [Learning a Whole-Body Pivot-Walking Gait for Heavy-Box Transport with a Humanoid](https://arxiv.org/abs/2611.33828) | 2026.11 |   | ⏳ 待读 |
| 1288  | [DynaMimic: A Physics-Informed World Model for Humanoid Motion Tracking](https://arxiv.org/abs/2611.32944) | 2026.11 |   | ⏳ 待读 |
| 1289  | [DiffGR00T: Execution-Aware Differentiable Training for Humanoid Whole-Body Vision-Language-Action Models](https://arxiv.org/abs/2611.32665) | 2026.11 |   | ⏳ 待读 |
| 1290  | [BARE: Body-Aware Reflexive Evasion for Humanoid Robots](https://arxiv.org/abs/2611.32642) | 2026.11 |   | ⏳ 待读 |
| 1291  | [EgoLoAF: Learning Humanoid Loco-Manipulation from Egocentric Demonstrations with Hand-Object Affordances](https://arxiv.org/abs/2611.32260) | 2026.11 |   | ⏳ 待读 |
| 1292  | [Ada-BFM: Adapting Behavior Foundation Models for Humanoid Scene Interaction](https://arxiv.org/abs/2611.31863) | 2026.11 |   | ⏳ 待读 |
| 1293  | [GeoMerge-OPD: Balanced Skill Integration in Vision-Language-Action Models](https://arxiv.org/abs/2611.30632) | 2026.11 |   | ⏳ 待读 |
| 1294  | [CHAMP: Coordinated Humanoid Loco-Manipulation with Whole-Body Motion Priors](https://arxiv.org/abs/2611.30449) | 2026.11 |   | ⏳ 待读 |
| 1295  | [PushMimic: Learning Adaptive Humanoid Box Pushing via Dynamic Motion Augmentation and Reference Distillation](https://arxiv.org/abs/2611.30077) | 2026.11 |   | ⏳ 待读 |
| 1296  | [Into My Arms: Structured reinforcement learning for autonomous transport of objects and humans](https://arxiv.org/abs/2611.29771) | 2026.11 |   | ⏳ 待读 |
| 1297  | [ζ₀: A Framework for World Action Models with Joint Scene and Body Foresight in Humanoid Control](https://arxiv.org/abs/2611.29277) | 2026.11 | 🌟 | ⏳ 待读 |
| 1298  | [Trust What Repeats: Capped World-Model Policy Gradients for Humanoid Motion Tracking](https://arxiv.org/abs/2611.27648) | 2026.11 |   | ⏳ 待读 |
| 1299  | [S-BFM: A Behavioral Foundation Model for Humanoid Control from Sparse Spatiotemporal Goals](https://arxiv.org/abs/2611.27552) | 2026.11 |   | ⏳ 待读 |
| 1300  | [AnyBodyCodec: A Shared Native Interface for Body-Model Conversion, Extension, and Humanoid Control](https://arxiv.org/abs/2611.27397) | 2026.11 |   | ⏳ 待读 |
| 1301  | [Latent Jacobian Steer: Eliciting Contact-Rich Out-of-Distribution Behaviors from Pretrained Humanoid Controllers](https://arxiv.org/abs/2611.27338) | 2026.11 |   | ⏳ 待读 |
| 1302  | [BeyondEgo: Learning to Act Beyond Egocentric Perception via Humanoid Ego-Exo Foresight](https://arxiv.org/abs/2611.27047) | 2026.11 |   | ⏳ 待读 |
| 1245  | [PGX: Physically Grounded Execution for Long-Horizon Humanoid Loco-Manipulation](https://arxiv.org/abs/2611.26596) ✅ [笔记](04_Loco-Manipulation_and_WBC/PGX/PGX.md) | 2026.11 |  | ✅ 已总结 |
| 1246  | [Awaken-HI: Scaling Humanoid Intelligence with Whole-Body Human Experience](https://arxiv.org/abs/2611.26420) | 2026.11 |  | ⏳ 待读 |
| 1247  | [ECHO: In-Context Behavior foundation model for Humanoid Whole-Body Control](https://arxiv.org/abs/2611.25778) | 2026.11 |  | ⏳ 待读 |
| 1248  | [WEVO: World Model-Enabled VLA Optimization for Whole-Body Loco-Manipulation](https://arxiv.org/abs/2611.25251) | 2026.11 |  | ⏳ 待读 |
| 1249  | [SemPhys: Semantic-Physical Co-Learning for Humanoid Motion Generation via Differentiable World Models](https://arxiv.org/abs/2611.24074) | 2026.11 |  | ⏳ 待读 |
| 1250  | [Body Schema Policy: Body as the Vision-Action Interface for Efficient Robot Loco-Manipulation](https://arxiv.org/abs/2611.22713) | 2026.11 |  | ⏳ 待读 |
| 1251  | [Heave-Ho: Decentralized Long-Horizon Multi-Humanoid Collaboration](https://arxiv.org/abs/2611.22275) | 2026.11 |  | ⏳ 待读 |
| 1252  | [ALERT: Extending Humanoid Motion Trackers with a General and Lightweight Human Avoidance Pipeline](https://arxiv.org/abs/2611.22258) | 2026.11 |  | ⏳ 待读 |
| 1253  | [QTOP: Scaling Humanoid Motion Tracking with Quantile Critics](https://arxiv.org/abs/2611.20791) | 2026.11 |  | ⏳ 待读 |
| 1254  | [XMimic and XSoma: Learning Humanoid Motion Tracking and Locomotion in Under a Minute](https://arxiv.org/abs/2611.20452) | 2026.11 |  | ⏳ 待读 |
| 1255  | [Ego2Sim2Humanoid: Agentic Real-to-Sim for Learning Loco-Manipulation VLAs without Robot Demonstrations](https://arxiv.org/abs/2611.19196) | 2026.11 |  | ⏳ 待读 |
| 1204  | [FORGE: Force-Aware Multi-Granularity Control for Efficient Humanoid Loco-Manipulation](https://arxiv.org/abs/2611.17142) ✅ [笔记](04_Loco-Manipulation_and_WBC/FORGE__Force-Aware_Multi-Granularity_Control_for_Efficient_Humanoid_Loco-Manipulation/FORGE__Force-Aware_Multi-Granularity_Control_for_Efficient_Humanoid_Loco-Manipulation.md) | 2026.11 |  | ✅ 已总结 |
| 1205  | [BlinkMimic: Training a Humanoid Motion Tracker in Minutes on a Single GPU](https://arxiv.org/abs/2611.16422) | 2026.11 | 🌟 | ⏳ 待读 |
| 1206  | [PERA: Plug-in Experts for Robotic Actions in Continual Whole-Body Control](https://arxiv.org/abs/2611.16188) | 2026.11 |  | ⏳ 待读 |
| 1207  | [ILA: A Transferable Interface-Level Adapter for Compliant Humanoid Motion Tracking](https://arxiv.org/abs/2611.14985) | 2026.11 |  | ⏳ 待读 |
| 1208  | [From a Single RGB Image to Robot Execution: Metric Scene Alignment and Contact-Guided Retargeting](https://arxiv.org/abs/2611.14981) | 2026.11 |  | ⏳ 待读 |
| 1209  | [RedirectMimic: Local Motion Content Redaction for Humanoid Whole-Body Control](https://arxiv.org/abs/2611.14049) | 2026.11 |  | ⏳ 待读 |
| 1210  | [AHEADance: Anticipatory Humanoid Dance from Streaming Audio](https://arxiv.org/abs/2611.13370) | 2026.11 |  | ⏳ 待读 |
| 1211  | [Kimodo-Policy: Learning Kinematic Action Models for Humanoid Loco-Manipulation](https://arxiv.org/abs/2611.11554) | 2026.11 |  | ⏳ 待读 |
| 1212  | [From Festival Video to the Stage: A Sim-to-Real Ladder for Long-Horizon Expressive Whole-Body Dance on a Commercial Humanoid](https://arxiv.org/abs/2611.11127) | 2026.11 |  | ⏳ 待读 |
| 1213  | [DreamVLA: From Generated Human Motions to Humanoid Vision-Language-Action Policies](https://arxiv.org/abs/2611.10872) | 2026.11 |  | ⏳ 待读 |
| 1214  | [DKWBC: Decoupling Motion Tracking and Balancing for Humanoid Whole-Body Control](https://arxiv.org/abs/2611.09605) | 2026.11 |  | ⏳ 待读 |
| 1215  | [SUGARv2: Learning Diverse Visual Humanoid Loco-Manipulation Skills from Synthesized Interaction References](https://arxiv.org/abs/2611.09266) | 2026.11 |  | ⏳ 待读 |
| 1216  | [ForPC: Force-Aware Whole-Body Control for Precise Humanoid Cart Pushing](https://arxiv.org/abs/2611.08664) | 2026.11 |  | ⏳ 待读 |
| 1217  | [Learning Agile Humanoid Dodgeball with Onboard Monocular Vision](https://arxiv.org/abs/2611.01197) | 2026.11 |  | ⏳ 待读 |
| 1218  | [Unified Motion Retargeting for Humanoids with Learned Point Cloud Correspondence](https://arxiv.org/abs/2609.02134) | 2026.09 |  | ⏳ 待读 |
| 1219  | [Blind Dexterity: Whole-Body Humanoid Manipulation via Pure Proprioception](https://arxiv.org/abs/2608.29487) | 2026.08 |  | ⏳ 待读 |
| 1220  | [BFMTrack: Latent Sequence Optimization for Physics-Based Motion Tracking with Behavioral Foundation Models](https://arxiv.org/abs/2606.25056) | 2026.06 |  | ⏳ 待读 |
| 1221  | [OMG: Omni-Modal Motion Generation for Generalist Humanoid Control](https://arxiv.org/abs/2606.10340) | 2026.06 |  | ⏳ 待读 |
| 1222  | [MotionWAM: Towards Foundation World Action Models for Real-Time Humanoid Loco-Manipulation](https://arxiv.org/abs/2606.09215) | 2026.06 |  | ⏳ 待读 |
| 1223  | [Make Tracking Easy: Neural Motion Retargeting for Humanoid Whole-body Control](https://arxiv.org/abs/2603.22201) | 2026.03 |  | ⏳ 待读 |
| 1202  | [Social Humanoid: Socially Responsive Human-Humanoid Interaction](https://arxiv.org/abs/2611.08407) | 2026.11 |  | ⏳ 待读 |
| 1203  | [HITCH: Teaching a Vision-Language Model to Operate a Humanoid through a Whole-Body Harness](https://arxiv.org/abs/2611.08039) | 2026.11 |  | ⏳ 待读 |
| 1204  | [Perceptive Humanoid Motion from Simulation](https://arxiv.org/abs/2611.06908) | 2026.11 | 🌟 | ⏳ 待读 |
| 1205  | [Playing Soccer Like Humans Do: Learning Versatile and Agile Humanoid Soccer via Latent Motion Priors](https://arxiv.org/abs/2611.06564) | 2026.11 |  | ⏳ 待读 |
| 1206  | [H^2MARL: Hierarchical Heterogeneous Multi-agent Reinforcement Learning for Humanoid Robot Control](https://arxiv.org/abs/2611.06523) | 2026.11 |  | ⏳ 待读 |
| 1207  | [GRASP: Gradient-Guided Sampling for Contact-Rich Physics-Based Motion Retargeting](https://arxiv.org/abs/2611.05754) | 2026.11 |  | ⏳ 待读 |
| 1208  | [Ctrl-F: Force as an Interface for Humanoid Loco-Manipulation](https://arxiv.org/abs/2611.05507) | 2026.11 |  | ⏳ 待读 |
| 1209  | [HLO-AMP: Hierarchical Loco-Manipulation from Object-Aware Motion Priors](https://arxiv.org/abs/2611.05113) | 2026.11 |  | ⏳ 待读 |
| 1210  | [Coordinating Humanoid Loco-Manipulation through Action-Conditioned Latent Foresight](https://arxiv.org/abs/2611.04839) | 2026.11 |  | ⏳ 待读 |
| 1211  | [ReflexArc: Bottom-Up Integration of Instantaneous Tactile Reflexes into Whole-Body Humanoid Control](https://arxiv.org/abs/2611.04424) | 2026.11 |  | ⏳ 待读 |
| 1212  | [Pixel: A Co-Designed Full-Stack Robot System for Learning General-Purpose Mobile Manipulation](https://arxiv.org/abs/2611.03648) | 2026.11 |  | ⏳ 待读 |
| 1213  | [Pixel-UMI: Learning Environment-Aware Whole-Body Manipulation from Sensorized Human Demonstrations](https://arxiv.org/abs/2611.03647) | 2026.11 |  | ⏳ 待读 |
| 1214  | [ReContact: Reconstruct and Retarget Human Contacts from Video for Contact-Rich Humanoid Manipulation](https://arxiv.org/abs/2611.02968) | 2026.11 |  | ⏳ 待读 |
| 1215  | [ReGATE: Recurrent Gated Visual Fusion for Reactive Humanoid-Object Interaction](https://arxiv.org/abs/2611.02871) | 2026.11 |  | ⏳ 待读 |
| 1216  | [MAPO: Mixture of Experts with Alternating Policy Optimization for Universal Humanoid Motion Tracking](https://arxiv.org/abs/2611.02613) | 2026.11 |  | ⏳ 待读 |
| 1217  | [Sequential Recovery Updates for Learned Controllers under Successful-Trajectory Preservation](https://arxiv.org/abs/2611.02555) | 2026.11 |  | ⏳ 待读 |
| 1218  | [Energy-Based Policy Orchestration](https://arxiv.org/abs/2611.02546) | 2026.11 |  | ⏳ 待读 |
| 1219  | [CompliantBot: Learning Whole-Body Compliance across Task Interfaces for Humanoid Control](https://arxiv.org/abs/2611.01748) | 2026.11 |  | ⏳ 待读 |
| 1220  | [HuG: Learning Humanoid Whole-Body Affordance-Aware Grasping with Active Perception](https://arxiv.org/abs/2611.01659) | 2026.11 |  | ⏳ 待读 |
| 1221  | [Why Koopman Structure Does Not Help Differentiable World Models for Humanoid Whole-Body Tracking](https://arxiv.org/abs/2611.00951) | 2026.11 |  | ⏳ 待读 |
| 1222  | [Anchor 1: Precise and Stable Humanoid Control for Whole-Body Manipulation](https://arxiv.org/abs/2611.00193) | 2026.11 |  | ⏳ 待读 |
| 1223  | [Movens-Zero: Scaling Humanoid Motion Foundation Models with Large-Scale Human Videos](https://arxiv.org/abs/2610.41877) | 2026.10 |  | ⏳ 待读 |
| 1224  | [∇Mimic: Ultra-Efficient Humanoid Control with Differentiable Simulation](https://arxiv.org/abs/2610.41654) | 2026.10 |  | ⏳ 待读 |
| 1225  | [DiffWBC: Unlocking Steerable General Humanoid Motion Tracking via One-Step Diffusion Whole-Body Control](https://arxiv.org/abs/2610.41354) | 2026.10 |  | ⏳ 待读 |
| 1226  | [Geometry-Aware Humanoid Retargeting via Manifold ODEs](https://arxiv.org/abs/2610.41349) | 2026.10 |  | ⏳ 待读 |
| 1227  | [HIPC: Humanoid Iterative Planning and Control via Goal-Conditioned Motion Closure](https://arxiv.org/abs/2610.41334) | 2026.10 |  | ⏳ 待读 |
| 1168  | [Humanoid Dodgeball: Learning Fast Dynamic Obstacle Avoidance Motions for Humanoids](https://arxiv.org/abs/2610.40003) ✅ [笔记](04_Loco-Manipulation_and_WBC/Humanoid_Dodgeball__Learning_Fast_Dynamic_Obstacle_Avoidance_Motions_for_Humanoids/Humanoid_Dodgeball__Learning_Fast_Dynamic_Obstacle_Avoidance_Motions_for_Humanoids.md) | 2026.10 |  | ✅ 已总结 |
| 1169  | [SONIC-K1: Porting a Universal Humanoid Motion Tracker to a Small Humanoid on a Single GPU](https://arxiv.org/abs/2610.39327) | 2026.10 |  | ⏳ 待读 |
| 1170  | [METATRON: A Promptable Whole-Body Execution Layer for Humanoids](https://arxiv.org/abs/2610.38027) | 2026.10 |  | ⏳ 待读 |
| 1171  | [Mimetic Embodiment Transfer of Human-Humanoid Interaction from In-the-Wild Videos](https://arxiv.org/abs/2610.36615) | 2026.10 |  | ⏳ 待读 |
| 1172  | [GRAFT: Geometry-Aware Residual Adaptation for Foundation Trackers](https://arxiv.org/abs/2610.36507) | 2026.10 |  | ⏳ 待读 |
| 1173  | [Whole-Body Humanoid Control via Stochastic Motion Tokenization](https://arxiv.org/abs/2610.36452) | 2026.10 |  | ⏳ 待读 |
| 1174  | [Learning Multi-Phase Robot Loco-Manipulation via Phase-Conditioned Policy Optimization](https://arxiv.org/abs/2610.36270) | 2026.10 |  | ⏳ 待读 |
| 1175  | [Learning Force-Reactive Humanoid Loco-Manipulation](https://arxiv.org/abs/2610.35862) | 2026.10 |  | ⏳ 待读 |
| 1176  | [Zero-HLM: Generalizable Humanoid Loco-Manipulation without Real Robot Data](https://arxiv.org/abs/2610.35075) | 2026.10 |  | ⏳ 待读 |
| 1177  | [HuGe: Scaling Humanoid Generalist Vision-Language-Action Models with Egocentric Experience](https://arxiv.org/abs/2610.34186) | 2026.10 |  | ⏳ 待读 |
| 1178  | [HumanoidNDM: Closing the Training-Deployment Gap of Motion Tracking via Humanoid Neural Dynamics Model](https://arxiv.org/abs/2610.34126) | 2026.10 |  | ⏳ 待读 |
| 1179  | [MimicAll: Structured Embodiment Conditioning for Cross-Humanoid Whole-Body Motion Tracking](https://arxiv.org/abs/2610.33508) | 2026.10 |  | ⏳ 待读 |
| 1180  | [MOTIO: Agentic Skill Engineering for Reality-Grounded Humanoid Loco-Manipulation](https://arxiv.org/abs/2610.33446) | 2026.10 |  | ⏳ 待读 |
| 1181  | [ViT-H: Generative Video-To-Humanoid Control with Motion Tracking Feedback](https://arxiv.org/abs/2610.32966) | 2026.10 |  | ⏳ 待读 |
| 1182  | [HoloBoxing: A Simple Recipe for Humanoid Boxing with 7 Minutes of Single-GPU Training](https://arxiv.org/abs/2610.32909) | 2026.10 |  | ⏳ 待读 |
| 1183  | [CoCarry: Contact-Support-Structured Retargeting for Dual-Humanoid Cooperative Carrying](https://arxiv.org/abs/2610.32460) | 2026.10 |  | ⏳ 待读 |
| 1134  | [Memory before Goal: Role of Pre-History Memory for Humanoid Loco-Manipulation](https://arxiv.org/abs/2610.31166) ✅ [笔记](04_Loco-Manipulation_and_WBC/Memory_before_Goal__Role_of_Pre-History_Memory_for_Humanoid_Loco-Manipulation/Memory_before_Goal__Role_of_Pre-History_Memory_for_Humanoid_Loco-Manipulation.md) | 2026.10 |  | ✅ 已总结 |
| 1135  | [Robot Motion Transition with Human Motion Prior](https://arxiv.org/abs/2610.30817) | 2026.10 |  | ⏳ 待读 |
| 1136  | [Motion Retargeting with Spatiotemporal Preferences for Humanoid Loco-Manipulation](https://arxiv.org/abs/2610.30540) | 2026.10 |  | ⏳ 待读 |
| 1137  | [SP-HLM: Sparse-Pose-Driven Motion Generation and Whole-Body Control for Humanoid Loco-Manipulation](https://arxiv.org/abs/2610.30044) | 2026.10 |  | ⏳ 待读 |
| 1138  | [SMR: Learning Streaming Motion Retargeting for Humanoids from Human Semantic](https://arxiv.org/abs/2610.29169) | 2026.10 |  | ⏳ 待读 |
| 1139  | [One Policy, Many Styles: Where to Aggregate Preferences for Steerable Humanoid Control?](https://arxiv.org/abs/2610.28925) | 2026.10 |  | ⏳ 待读 |
| 1140  | [VLM-Guided Contact Retargeting and Generative Partner Modeling for Humanoid-Human Interaction](https://arxiv.org/abs/2610.28523) | 2026.10 |  | ⏳ 待读 |
| 1141  | [SuperMimic: Scaling Humanoid Whole-Body Control with One Differentiable World Model](https://arxiv.org/abs/2610.28480) ✅ [笔记](04_Loco-Manipulation_and_WBC/SuperMimic__Scaling_Humanoid_Whole-Body_Control_with_One_Differentiable_World_Model/SuperMimic__Scaling_Humanoid_Whole-Body_Control_with_One_Differentiable_World_Model.md) | 2026.10 |  | ✅ 已总结 |
| 1142  | [Fast Motion Retargeting Pipeline for Scalable Humanoid Robot Learning](https://arxiv.org/abs/2610.28470) | 2026.10 |  | ⏳ 待读 |
| 1143  | [HAF-VLA: Hierarchical Action Flow Framework for Humanoid Vision-Language-Action Control](https://arxiv.org/abs/2610.26584) | 2026.10 |  | ⏳ 待读 |
| 1144  | [OmniInteract: Towards Unified Whole-Body Interaction Control for Dual Humanoids](https://arxiv.org/abs/2610.26043) | 2026.10 |  | ⏳ 待读 |
| 1145  | [SWAP: Test-Time Steerable Humanoid Whole-Body Collision Avoidance](https://arxiv.org/abs/2610.25711) | 2026.10 |  | ⏳ 待读 |
| 1146  | [Humanoid SRL: Augmenting Humanoids with Supernumerary Limbs for Coordinated Loco-Manipulation](https://arxiv.org/abs/2610.25628) | 2026.10 |  | ⏳ 待读 |
| 1147  | [DiPLO: Self-distilled Diffusion Planning for Loco-manipulation](https://arxiv.org/abs/2610.24847) | 2026.10 |  | ⏳ 待读 |
| 1148  | [Action-Aligned Latent Planning for Versatile Humanoid Loco-Manipulation](https://arxiv.org/abs/2610.24675) | 2026.10 |  | ⏳ 待读 |
| 1149  | [CoEvolve: Self-Evolving Code Policies from Skills to Strategies for Humanoid Robots](https://arxiv.org/abs/2610.23288) | 2026.10 |  | ⏳ 待读 |
| 1150  | [BeJEPA: A Goal-Conditioned Humanoid Behavior World Model via Unsupervised RL](https://arxiv.org/abs/2610.23127) | 2026.10 |  | ⏳ 待读 |
| 1105  | [Whole-Body Dexterity](https://arxiv.org/abs/2610.22184) | 2026.10 |  | ⏳ 待读 |
| 1106  | [Compliant GMT: Making General Motion Tracking Compliant via Residual Reference Adaptation](https://arxiv.org/abs/2610.22119) | 2026.10 |  | ⏳ 待读 |
| 1107  | [KODA: Kinematics--Observation Data Alignment for Humanoid Learning from Human Egocentric Demonstration](https://arxiv.org/abs/2610.21152) | 2026.10 |  | ⏳ 待读 |
| 1108  | [Modeling and Understanding Neural Weights of Humanoid Policies with Diffusion](https://arxiv.org/abs/2610.20606) | 2026.10 |  | ⏳ 待读 |
| 1109  | [PingpongDuo: Agile Humanoid Table Tennis Doubles with Safe Team Coordination](https://arxiv.org/abs/2610.20579) | 2026.10 |  | ⏳ 待读 |
| 1110  | [KinoGen: Customizable Humanoid Loco-Manipulation References via Kinematically Grounded Video Generation](https://arxiv.org/abs/2610.20552) | 2026.10 |  | ⏳ 待读 |
| 1111  | [Beyond Kinematic Tracking: Preserving Expressive Characteristics in Humanoid Whole-Body Control](https://arxiv.org/abs/2610.19393) | 2026.10 |  | ⏳ 待读 |
| 1112  | [λ₀: Scaling Open-World Egocentric Human Data for Humanoid Loco-Manipulation](https://arxiv.org/abs/2610.18950) | 2026.10 |  | ⏳ 待读 |
| 1113  | [EgoExplorer: A Vision-Motion-Touch Observatory for Human Loco-Manipulation In Situ](https://arxiv.org/abs/2610.18872) | 2026.10 |  | ⏳ 待读 |
| 1114  | [TRACE: Efficient Transfer Learning for Neural Whole-Body Control Across Humanoid Embodiments](https://arxiv.org/abs/2610.17999) | 2026.10 |  | ⏳ 待读 |
| 1115  | [P-BFM: Perceptive Behavioral Foundation Models for Humanoid Control via Unsupervised Reinforcement Learning](https://arxiv.org/abs/2610.15833) | 2026.10 |  | ⏳ 待读 |
| 1116  | [Embodiment-Aware Inference-Time Search for Human Reaction Selection in Humanoid Retargeting](https://arxiv.org/abs/2610.15274) | 2026.10 |  | ⏳ 待读 |
| 1117  | [Test-Time Compute for Humanoid Behavior Foundation Models](https://arxiv.org/abs/2610.14896) | 2026.10 |  | ⏳ 待读 |
| 1118  | [From Video to Vision: Learning Generalizable Humanoid Carrying from Human Motion](https://arxiv.org/abs/2610.14561) | 2026.10 |  | ⏳ 待读 |
| 1119  | [ATHLETE: Learning Reactive Humanoid Tennis via Trajectory-Guided Motion Matching](https://arxiv.org/abs/2610.13572) | 2026.10 | 🌟 | ⏳ 待读 |
| 1120  | [Belief-Overlap Partial Inversion: Object-Centric Flow Replanning for Humanoid Loco-Manipulation](https://arxiv.org/abs/2610.13087) | 2026.10 |  | ⏳ 待读 |
| 1121  | [VICAR: Video Imitation with Contact-Aware Retargeting for Humanoid Interactive Skills](https://arxiv.org/abs/2610.13079) | 2026.10 |  | ⏳ 待读 |
| 1122  | [Reflex: Visually Grounded Reactive Humanoid Control](https://arxiv.org/abs/2610.12772) | 2026.10 |  | ⏳ 待读 |
| 1123  | [PriMoRetarget: Humanoid Motion Transfer Through Prioritized Motion Retargeting](https://arxiv.org/abs/2610.12642) | 2026.10 |  | ⏳ 待读 |
| 1124  | [PanTact: Teaching Whole-Body Dexterity with a Wearable Contact Interface](https://arxiv.org/abs/2610.12558) | 2026.10 |  | ⏳ 待读 |
| 876  | [CSF: Contextual Safety Filtering for Motion Generators](https://arxiv.org/abs/2610.12467) ✅ [笔记](04_Loco-Manipulation_and_WBC/CSF__Contextual_Safety_Filtering_for_Motion_Generators/CSF__Contextual_Safety_Filtering_for_Motion_Generators.md) | 2026.10 |  | ✅ 已总结 |
| 877  | [VioLA: Learning Generalist Humanoid Control Policies from Human Data](https://arxiv.org/abs/2610.12435) | 2026.10 |  | ⏳ 待读 |
| 878  | [FAITH: Feasibility-Aware Safety-Filtered RL for High-Dimensional Systems](https://arxiv.org/abs/2610.12432) | 2026.10 |  | ⏳ 待读 |
| 879  | [Humanoid World Action Model With Joint State-Action Generation](https://arxiv.org/abs/2610.12026) | 2026.10 |  | ⏳ 待读 |
| 880  | [Being-M0.7: A Latent World-Action Model for Humanoid Robots](https://arxiv.org/abs/2610.11283) | 2026.10 |  | ⏳ 待读 |
| 881  | [Precise SE(3) End-Effector Tracking in Whole-Body Humanoid Control](https://arxiv.org/abs/2610.09479) | 2026.10 |  | ⏳ 待读 |
| 882  | [Workhorse: Learning Robust Whole-Body Humanoid Loco-Manipulation from Human Data](https://arxiv.org/abs/2610.09117) | 2026.10 |  | ⏳ 待读 |
| 883  | [MimicX: Policy-in-the-Loop Supervision Refinement for Video-Driven Humanoid Motion Tracking](https://arxiv.org/abs/2610.09055) | 2026.10 |  | ⏳ 待读 |
| 884  | [HULK: Learning Whole-Body Forceful Loco-Manipulation for Humanoids](https://arxiv.org/abs/2610.08970) | 2026.10 |  | ⏳ 待读 |
| 885  | [From Legs to Wheels: Embodiment-Aware Human Motion Retargeting for Mobile-Base Humanoids](https://arxiv.org/abs/2610.08381) | 2026.10 |  | ⏳ 待读 |
| 886  | [Humanoid Horizon: Extending Task Horizon in Whole-Body Loco-Manipulation via Parallel Training, Dynamic Starting, and Reward Gating](https://arxiv.org/abs/2610.08320) | 2026.10 |  | ⏳ 待读 |
| 887  | [iGPC: Generative Motion Priors for Object-Aware Humanoid Interaction](https://arxiv.org/abs/2610.08120) | 2026.10 |  | ⏳ 待读 |
| 888  | [BRACE: Adapting Whole-Body References for Force and Terrain Aware Humanoid Motion Tracking](https://arxiv.org/abs/2610.07052) | 2026.10 |  | ⏳ 待读 |
| 889  | [InterMimicGen: Scaling Humanoid Loco-Manipulation through Self-Evolving Motion Imitation](https://arxiv.org/abs/2610.06850) | 2026.10 |  | ⏳ 待读 |
| 890  | [I-BFM: Reward-Conditioned Robust Humanoid Interaction via Unsupervised Reinforcement Learning](https://arxiv.org/abs/2610.06129) | 2026.10 |  | ⏳ 待读 |
| 891  | [Dataset-Free Compliant Humanoid Loco-Manipulation with Dynamic Online Posture](https://arxiv.org/abs/2610.05678) | 2026.10 |  | ⏳ 待读 |
| 892  | [CoDance: Learning Reactive and Compliant Human-Humanoid Interaction from Video](https://arxiv.org/abs/2610.05324) | 2026.10 |  | ⏳ 待读 |
| 893  | [Exploiting Hierarchical Controller Structure in Contextual Parameter Learning for Humanoid Loco-Manipulation](https://arxiv.org/abs/2610.04609) | 2026.10 |  | ⏳ 待读 |
| 894  | [Humanoid Rickshaw Pulling: Whole-Body Locomotion under Coupled Wheeled Loads](https://arxiv.org/abs/2610.04238) | 2026.10 |  | ⏳ 待读 |
| 895  | [Continual Humanoid Motion Learning](https://arxiv.org/abs/2610.04231) | 2026.10 | 🌟 | ⏳ 待读 |
| 896  | [KungfuAthleteBot: learning high-dynamic humanoid motion from video with unified robust recovery](https://arxiv.org/abs/2610.03388) | 2026.10 |  | ⏳ 待读 |
| 897  | [Filter-Aware Fine-Tuning for Safe Humanoid Whole-Body Tracking](https://arxiv.org/abs/2610.02341) | 2026.10 |  | ⏳ 待读 |
| 898  | [InterEvolve: Test-Time Evolution of Reward Programs for Humanoid Loco-Manipulation](https://arxiv.org/abs/2610.02196) | 2026.10 |  | ⏳ 待读 |
| 899  | [Continue, Abort, or Fall: Viability-Aware Policy Selection (VAPS) for Safe Humanoid Acrobatics](https://arxiv.org/abs/2610.01397) | 2026.10 |  | ⏳ 待读 |
| 900  | [MASkillBlender: Decentralized Whole-Body Coordination for Multi-Humanoid Loco-Manipulation via Skill Blending](https://arxiv.org/abs/2610.01102) | 2026.10 |  | ⏳ 待读 |
| 901  | [Towards a General Humanoid Loco-Manipulation Model via Egocentric Whole-Body Human Data Pretraining](https://arxiv.org/abs/2610.00438) | 2026.10 |  | ⏳ 待读 |
| 902  | [HumanoidTTT: Test-Time Capability Reuse for Efficient Humanoid Control](https://arxiv.org/abs/2610.00198) | 2026.10 | 🌟 | ⏳ 待读 |
| 903  | [ECHO-G: Embodied Co-speech Humanoid mOtion Generation](https://arxiv.org/abs/2609.39575) | 2026.09 |  | ⏳ 待读 |
| 904  | [NEXUS: Perceptive Whole-Body Control for Terrain-Adaptive Teleoperation](https://arxiv.org/abs/2609.39000) ✅ [笔记](07_Teleoperation/NEXUS__Perceptive_Whole-Body_Control_for_Terrain-Adaptive_Teleoperation/NEXUS__Perceptive_Whole-Body_Control_for_Terrain-Adaptive_Teleoperation.md) | 2026.09 |  | ✅ 已总结 |
| 905  | [Locomotion-Grounded Humanoid Soccer: Task-Gated Reinforcement Learning of a Multi-Directional Kicking Library](https://arxiv.org/abs/2609.38852) | 2026.09 |  | ⏳ 待读 |
| 906  | [CEER2: Directional and Tunable End-Effector and Root Compliance for Humanoid Loco-Manipulation](https://arxiv.org/abs/2609.38709) | 2026.09 |  | ⏳ 待读 |
| 907  | [Dense Temporal Motion Retargeting for Legged Robots](https://arxiv.org/abs/2609.38617) | 2026.09 |  | ⏳ 待读 |
| 908  | [GestAdapt: Workspace-Conditioned Co-Speech Gesture Generation for Humanoid Robots](https://arxiv.org/abs/2609.38400) | 2026.09 |  | ⏳ 待读 |
| 909  | [Counterfactual Video Generation Enables Scalable Humanoid Loco-Manipulation](https://arxiv.org/abs/2609.38172) | 2026.09 |  | ⏳ 待读 |
| 910  | [CrossBFM: Distilling a Shared Latent Behavior Space Across Humanoid Embodiments](https://arxiv.org/abs/2609.38087) | 2026.09 |  | ⏳ 待读 |
| 911  | [EgoAlign: Bridging the Human-Humanoid Gap for Long-Range Loco-Manipulation](https://arxiv.org/abs/2609.38046) | 2026.09 |  | ⏳ 待读 |
| 912  | [Learning Expressive and Compositional Motion Representation via Spectral Skills](https://arxiv.org/abs/2609.37677) | 2026.09 |  | ⏳ 待读 |
| 913  | [EgoHumanoid-V2: Human-to-Humanoid Transfer of Coordinated Whole-Body Skills for Loco-Manipulation](https://arxiv.org/abs/2609.37181) | 2026.09 |  | ⏳ 待读 |
| 914  | [Track-and-Complete: Learning Humanoid Skills from a Single Failed Human Video](https://arxiv.org/abs/2609.36924) | 2026.09 |  | ⏳ 待读 |
| 915  | [OTRetarget: Joint Robot and Object Motion Retargeting via Optimal Transport](https://arxiv.org/abs/2609.36602) | 2026.09 |  | ⏳ 待读 |
| 916  | [EquivDP3: A SIM(3)-Invariant Point-Cloud Encoder for Data-Efficient Humanoid Loco-Manipulation](https://arxiv.org/abs/2609.36575) | 2026.09 |  | ⏳ 待读 |
| 917  | [KPI: A Promptable Kernel for Physical Interaction on Humanoids](https://arxiv.org/abs/2609.36151) | 2026.09 |  | ⏳ 待读 |
| 918  | [Humanoid Loco-Manipulation With Discrete VLA Model](https://arxiv.org/abs/2609.35709) | 2026.09 |  | ⏳ 待读 |
| 919  | [Uni-VLaT: Whole-Body Tactile Adaptation of VLA Policies for Humanoid Loco-Manipulation](https://arxiv.org/abs/2609.35450) | 2026.09 |  | ⏳ 待读 |
| 920  | [DexWeave: Learning Dexterous Humanoid Loco-Manipulation from Human Demonstrations](https://arxiv.org/abs/2609.34724) | 2026.09 |  | ⏳ 待读 |
| 921  | [HOI-Retarget: Contact-Centric Retargeting for Human-Object Interaction](https://arxiv.org/abs/2609.34674) | 2026.09 |  | ⏳ 待读 |
| 922  | [WB-WAM: Heterogeneous Body-Hand Pre-training for Humanoid Loco-Manipulation](https://arxiv.org/abs/2609.34199) | 2026.09 |  | ⏳ 待读 |
| 923  | [AMBIT: Anticipatory Multimodal Body Recruitment for Bimanual Tracking on a Humanoid](https://arxiv.org/abs/2609.33484) | 2026.09 |  | ⏳ 待读 |
| 924  | [SocialHumanoid: Towards Expressive Humanoid Behavior via One-Step Co-Speech Motion Generation](https://arxiv.org/abs/2609.33311) | 2026.09 |  | ⏳ 待读 |
| 925  | [CompliantWBC: Whole-Body Compliance for Heavy Humanoids via Force Latent Estimation and Residual Impedance Targets](https://arxiv.org/abs/2609.33310) | 2026.09 |  | ⏳ 待读 |
| 926  | [RoboSTAR: Next-Scale Autoregressive Sign Language Translation for Humanoid Robots](https://arxiv.org/abs/2609.32250) | 2026.09 |  | ⏳ 待读 |
| 927  | [Humanoid Badminton: Learning Dynamic Racket Skills from Limited Human Motion Data](https://arxiv.org/abs/2609.31840) | 2026.09 |  | ⏳ 待读 |
| 928  | [Praxis: Distilling Physical Interaction Priors from Egocentric Videos for Generalizable Whole-Body Manipulation](https://arxiv.org/abs/2609.30735) | 2026.09 |  | ⏳ 待读 |
| 929  | [HuGo: LLMs as Whole-Body Policy Code Designers for Humanoid Loco-Manipulation](https://arxiv.org/abs/2609.30594) | 2026.09 |  | ⏳ 待读 |
| 930  | [BeyondRetarget: Learning Executable Humanoid Motions Directly from Monocular Video](https://arxiv.org/abs/2609.29850) | 2026.09 |  | ⏳ 待读 |
| 931  | [ForgetMimic: Motion Unlearning for Reinforcement Learning Humanoid Control](https://arxiv.org/abs/2609.28378) | 2026.09 | 🌟 | ⏳ 待读 |
| 932  | [DAVIS: A Depth-Only End-to-End Active-Vision Framework for Humanoid Soccer Skills](https://arxiv.org/abs/2609.28175) | 2026.09 |  | ⏳ 待读 |
| 933  | [Banana Kick: Response-Informed Skill Evolution for Humanoid Soccer](https://arxiv.org/abs/2609.27269) | 2026.09 |  | ⏳ 待读 |
| 934  | [Sample, Simulate, Select: Physics-in-the-Loop Text-to-Motion for Humanoids Without Training](https://arxiv.org/abs/2609.26420) | 2026.09 |  | ⏳ 待读 |
| 935  | [PLAT: Sparse Timed Keyframe Motion Tracking for Humanoid Control via Privileged Latent Transition Learning](https://arxiv.org/abs/2609.25754) | 2026.09 |  | ⏳ 待读 |
| 936  | [Brace Yourself: Task-Conditioned Environmental Bracing for Forceful Humanoid Manipulation](https://arxiv.org/abs/2609.25486) | 2026.09 |  | ⏳ 待读 |
| 937  | [HOTICE: Whole-Body Humanoid Object Transportation in Cluttered Environments](https://arxiv.org/abs/2609.25363) | 2026.09 |  | ⏳ 待读 |
| 938  | [PredActor: Predictive Action Diffusion for Steerable Onboard Humanoid Control](https://arxiv.org/abs/2609.24840) | 2026.09 |  | ⏳ 待读 |
| 939  | [Opt2VLA: Force-Aware Vision-Language-Action for Contact-Rich Humanoid Whole-Body Manipulation](https://arxiv.org/abs/2609.23968) | 2026.09 |  | ⏳ 待读 |
| 940  | [STRIDER: Stepping-Enabled Multi-Gait Hierarchical 3D Loco-Manipulation Framework for Humanoid Robots](https://arxiv.org/abs/2609.23483) | 2026.09 |  | ⏳ 待读 |
| 941  | [Whole-Body UMI: Transferring UMI Manipulation Skills to Humanoid Whole-Body Manipulation via Real-Time Motion Generation](https://arxiv.org/abs/2609.22829) | 2026.09 |  | ⏳ 待读 |
| 942  | [HIGenNTO: Scalable Humanoid Interaction Generation via Noise-Space Trajectory Optimization](https://arxiv.org/abs/2609.22611) | 2026.09 |  | ⏳ 待读 |
| 943  | [FRAMES: Failure Recovery And Monitoring of Embodied Skills for Humanoid Loco-Manipulation](https://arxiv.org/abs/2609.22538) | 2026.09 |  | ⏳ 待读 |
| 944  | [CHOREO: Every Humanoid Skill as a Trajectory](https://arxiv.org/abs/2609.22274) | 2026.09 |  | ⏳ 待读 |
| 945  | [LIMBO: Learning and Internalizing Model-Free Barrier Objectives for Agile and Safe Whole-Body Control](https://arxiv.org/abs/2609.22075) | 2026.09 |  | ⏳ 待读 |
| 946  | [Learning Distance-Conditioned Object Transport for Humanoid Loco-Manipulation from a Single Motion Clip](https://arxiv.org/abs/2609.21467) | 2026.09 |  | ⏳ 待读 |
| 947  | [Dynamics-Induced Commitment in Learning-Based Robotic Penalty Kicks](https://arxiv.org/abs/2609.21100) | 2026.09 |  | ⏳ 待读 |
| 948  | [ViLoMan: Learning Visual-Proprioceptive Whole-Body Loco-Manipulation Skills for Humanoid Robots](https://arxiv.org/abs/2609.19340) | 2026.09 |  | ⏳ 待读 |
| 949  | [Learning Holistic Whole-Body Loco-Manipulation with a Bipedal Mobile Manipulator](https://arxiv.org/abs/2609.18930) | 2026.09 |  | ⏳ 待读 |
| 950  | [KINO: A Keyframe Interface for VLM Planning and Whole-Body Control in Humanoid Loco-Manipulation](https://arxiv.org/abs/2609.18869) | 2026.09 |  | ⏳ 待读 |
| 951  | [WholeBodyWAM: Learning Whole-Body World Action Models with Scalable Motion Priors](https://arxiv.org/abs/2609.18197) | 2026.09 |  | ⏳ 待读 |
| 952  | [Learning Multi-Humanoid Pickup and Transport via Decentralized Object-Centric Control](https://arxiv.org/abs/2609.17824) | 2026.09 |  | ⏳ 待读 |
| 953  | [Weave: Learning Whole-Body Dexterous Loco-Manipulation from Human-Object Interactions](https://arxiv.org/abs/2609.16683) | 2026.09 |  | ⏳ 待读 |
| 954  | [WholeBodyWAM: Generalizing Pre-trained World-Action Priors to Humanoid Loco-Manipulation via WBC-Grounded Coordination](https://arxiv.org/abs/2609.16644) | 2026.09 |  | ⏳ 待读 |
| 955  | [Collision-Aware Humanoid Whole-Body Control under Imperfect Tracking Targets](https://arxiv.org/abs/2609.16405) | 2026.09 |  | ⏳ 待读 |
| 956  | [ResSafe: Learning Safety Filtering with Residual Reinforcement Learning for Humanoids](https://arxiv.org/abs/2609.15988) | 2026.09 |  | ⏳ 待读 |
| 957  | [X-WBC: A Cross-Embodiment Foundation Model for Humanoid Whole-Body Control](https://arxiv.org/abs/2609.15213) | 2026.09 |  | ⏳ 待读 |
| 958  | [Self-Evolving AI for Humanoids: Mechanisms, Safety, and Evaluation of Post-Deployment Self-Improvement](https://arxiv.org/abs/2609.13236) | 2026.09 |  | ⏳ 待读 |
| 959  | [Morphology-Aware Human Motion Retargeting for Wheeled-Humanoid Loco-Manipulation](https://arxiv.org/abs/2609.11357) | 2026.09 |  | ⏳ 待读 |
| 960  | [ViBe: Visual Behavior Adaptation for Perceptive Humanoid Whole-Body Control](https://arxiv.org/abs/2609.09918) | 2026.09 |  | ⏳ 待读 |
| 961  | [PGMT: Perceptive General Motion Tracking for Humanoid Robots](https://arxiv.org/abs/2609.08511) | 2026.09 |  | ⏳ 待读 |
| 962  | [SkillX: Unified Multi-Skill Policy Learning for Humanoid Soccer](https://arxiv.org/abs/2609.06718) | 2026.09 |  | ⏳ 待读 |
| 963  | [GLoRI: Closed-Loop Whole-Body Tracking with Global-Local Reference Interaction for Humanoid Loco-Manipulation](https://arxiv.org/abs/2609.05994) | 2026.09 |  | ⏳ 待读 |
| 964  | [ADAPT: Agile Diffusion Action Priors for Robust and Steerable Online Text-Driven Humanoid Control](https://arxiv.org/abs/2609.00677) | 2026.09 |  | ⏳ 待读 |
| 965  | [LAC: Linear and Angular Compliance for Humanoid Whole-body Control](https://arxiv.org/abs/2608.25405) | 2026.08 |  | ⏳ 待读 |
| 966  | [DreamMimic: Learning Visuomotor Whole-Body Loco-Manipulation via World Model](https://arxiv.org/abs/2608.22278) | 2026.08 | 🌟 | ⏳ 待读 |
| 967  | [GOLEM: Modular Humanoid Autonomy Towards Electric Vehicle Battery Disassembly](https://arxiv.org/abs/2608.21550) | 2026.08 |  | ⏳ 待读 |
| 968  | [Towards Professional Tennis Styles for Humanoid Robots with Adaptive Motion Planning and Tracking](https://arxiv.org/abs/2608.20087) | 2026.08 |  | ⏳ 待读 |
| 969  | [FetchMan: Learning Visual Humanoid Loco-Manipulation Policies from Simulated Experiences](https://arxiv.org/abs/2608.17027) | 2026.08 |  | ⏳ 待读 |
| 970  | [HAF: Adapting Generalist VLAs to Humanoid Whole-Body Loco-manipulation via Hierarchical Action Flow and Spectral Latent RL](https://arxiv.org/abs/2608.16837) | 2026.08 |  | ⏳ 待读 |
| 971  | [Throwing a Tight Spiral American Football by a Humanoid Robot](https://arxiv.org/abs/2608.16642) | 2026.08 |  | ⏳ 待读 |
| 972  | [RoboStriker: Latent-Space Strategic Games for Autonomous Humanoid Boxing](https://arxiv.org/abs/2608.16195) | 2026.08 |  | ⏳ 待读 |
| 973  | [Learning Loco-Manipulation From SMPC Demonstrations With Sparse Offline-to-Online RL](https://arxiv.org/abs/2608.12063) | 2026.08 |  | ⏳ 待读 |
| 974  | [LUCID: Latent-Skill Unified Control via Imagined Dynamics for Long-Horizon Humanoid Loco-Manipulation](https://arxiv.org/abs/2608.07746) | 2026.08 |  | ⏳ 待读 |
| 975  | [ω-0: A Latent Predictive World Action Model for Concurrent Humanoid Loco-Manipulation](https://arxiv.org/abs/2608.06375) | 2026.08 |  | ⏳ 待读 |
| 976  | [RoboReact: Agentic Skill Distillation from Generated Egocentric Videos for Generalizable Whole-Body Manipulation](https://arxiv.org/abs/2608.03387) | 2026.08 |  | ⏳ 待读 |
| 977  | [PFM-HR: Pose Flow Matching for Humanoid Robots](https://arxiv.org/abs/2608.03227) | 2026.08 |  | ⏳ 待读 |
| 978  | [Shooting for Contact: Contact-Implicit Multiple Shooting for Dynamic Motion Retargeting](https://arxiv.org/abs/2608.03116) | 2026.08 |  | ⏳ 待读 |
| 979  | [StableMimic: Smooth Human-Like Recovery for Humanoid Motion Tracking - Learning Beyond the Tracking Distribution for Structured Post-Fall Behavior](https://arxiv.org/abs/2608.02385) | 2026.08 |  | ⏳ 待读 |
| 980  | [Perception-and-action system for humanoid robot task execution in construction](https://arxiv.org/abs/2608.01600) | 2026.08 |  | ⏳ 待读 |
| 981  | [GenTrack: Physical Alignment for Robot-Native Motion Generation and Zero-Shot Humanoid Tracking](https://arxiv.org/abs/2608.01410) | 2026.08 |  | ⏳ 待读 |
| 982  | [LooperMuscle: Fast and Stable Learning of Humanoid Whole-Body Tracking via Structured Mixture-of-Experts](https://arxiv.org/abs/2608.00820) | 2026.08 |  | ⏳ 待读 |
| 983  | [A Change of Frame Makes the Capture Point Proprioceptive: Distillation-Free Humanoid Single-Leg Balance](https://arxiv.org/abs/2608.00500) | 2026.08 |  | ⏳ 待读 |
| 984  | [Developing Combined Manipulation and Locomotion Skills with Interaction Representation and Skill Composition](https://arxiv.org/abs/2608.00208) | 2026.08 |  | ⏳ 待读 |
| 985  | [PAC-MAN: Perception-Aware CBF-RL for Whole-Body Safety in Humanoid Dodgeball](https://arxiv.org/abs/2607.28623) | 2026.07 |  | ⏳ 待读 |
| 986  | [Learning Diverse Humanoid Tasks via Synthetic Video Scenarios without Real World Data](https://arxiv.org/abs/2607.21648) | 2026.07 |  | ⏳ 待读 |
| 987  | [Extreme-RGMT: Continual Learning of Highly Dynamic Skills for Robust Generalist Humanoid Control](https://arxiv.org/abs/2607.20110) | 2026.07 |  | ⏳ 待读 |
| 988  | [What Matters in Humanoid General Motion Tracking? An Empirical Study](https://arxiv.org/abs/2607.19903) | 2026.07 |  | ⏳ 待读 |
| 989  | [FARO: Feasibility-Aware Robot Motion Optimization](https://arxiv.org/abs/2607.18362) | 2026.07 |  | ⏳ 待读 |
| 990  | [Closing the Loop in Humanoid VLA: Persistent 3D Object Tokens for Verifiable Loco-Manipulation](https://arxiv.org/abs/2607.18016) | 2026.07 |  | ⏳ 待读 |
| 991  | [From Sign Language Generation to Humanoid Execution: Vision-Language Guided Retargeting with Collision Mitigation](https://arxiv.org/abs/2607.17769) | 2026.07 |  | ⏳ 待读 |
| 992  | [Scaling Behavior Foundation Model for Humanoid Robots](https://arxiv.org/abs/2607.15163) | 2026.07 |  | ⏳ 待读 |
| 993  | [Semantic Audio-driven Understanding for Dynamic Humanoid Whole Body Control](https://arxiv.org/abs/2607.14182) | 2026.07 |  | ⏳ 待读 |
| 994  | [Vision-Based Dribbling for Humanoid Soccer via Privileged Representation Learning](https://arxiv.org/abs/2607.12702) | 2026.07 |  | ⏳ 待读 |
| 995  | [ContactMimic: Humanoid Object Interaction via Contact Control](https://arxiv.org/abs/2607.08742) | 2026.07 |  | ⏳ 待读 |
| 996  | [VLK: Learning Humanoid Loco-Manipulation from Synthetic Interactions in Reconstructed Scenes](https://arxiv.org/abs/2606.30645) | 2026.06 |  | ⏳ 待读 |
| 997  | [ReactiveBFM: Reactive Closed-Loop Motion Planning Towards Universal Humanoid Whole-Body Control](https://arxiv.org/abs/2606.30362) | 2026.06 |  | ⏳ 待读 |
| 998  | [AnyBody: Free-Form Whole-Body Humanoid Control from Arbitrary Keypoint Guidance](https://arxiv.org/abs/2606.29209) | 2026.06 |  | ⏳ 待读 |
| 999  | [SceneBot: Contact-Prompted General Humanoid Whole Body Tracking with Scene-Interaction](https://arxiv.org/abs/2606.27581) | 2026.06 |  | ⏳ 待读 |
| 1000  | [Humanoid-DART: Humanoid Loco-Manipulation using Diffusion-guided Augmentation through Relabeling and Tracking](https://arxiv.org/abs/2606.26855) | 2026.06 |  | ⏳ 待读 |
| 1001  | [PressMimic: Pressure-Guided Motion Capture and Control for Humanoid Robot Imitation](https://arxiv.org/abs/2606.26741) | 2026.06 |  | ⏳ 待读 |
| 1002  | [TaskNPoint: How to Teach Your Humanoid to Hit a Backhand in Minutes](https://arxiv.org/abs/2606.26215) | 2026.06 |  | ⏳ 待读 |
| 1003  | [OmniContact: Chaining Meta-Skills via Contact Flow for Generalizable Humanoid Loco-Manipulation](https://arxiv.org/abs/2606.26201) | 2026.06 |  | ⏳ 待读 |
| 1004  | [Learning Asynchronous Upper-body Task-space Trajectory Tracking Policy for Humanoid Robots](https://arxiv.org/abs/2606.25706) | 2026.06 |  | ⏳ 待读 |
| 1005  | [WOLF-VLA: Whole-Body Humanoid Optimal Locomotion Framework for Vision-Language-Action Learning](https://arxiv.org/abs/2606.25591) | 2026.06 |  | ⏳ 待读 |
| 1006  | [RGB: RL Guided Whole-Body MPPI for Humanoid Control](https://arxiv.org/abs/2606.25123) | 2026.06 |  | ⏳ 待读 |
| 1007  | [CoorDex: Coordinating Body and Hand Priors for Continuous Dexterous Humanoid Loco-Manipulation](https://arxiv.org/abs/2606.23680) | 2026.06 |  | ⏳ 待读 |
| 1008  | [TEXEDO : Test Time Scaling for Controller-aware Language-conditioned Humanoid Motion Generation](https://arxiv.org/abs/2606.22998) | 2026.06 |  | ⏳ 待读 |
| 1009  | [OpenHLM: An Empirical Recipe for Whole-Body Humanoid Loco-Manipulation](https://arxiv.org/abs/2606.22174) | 2026.06 |  | ⏳ 待读 |
| 1010  | [MotionPyramid: Hierarchical Motion Representation and Residual Interfaces](https://arxiv.org/abs/2606.20705) | 2026.06 |  | ⏳ 待读 |
| 1011  | [HALOMI: Learning Humanoid Loco-Manipulation with Active Perception from Human Demonstrations](https://arxiv.org/abs/2606.18772) | 2026.06 |  | ⏳ 待读 |
| 1012  | [VENOM: Versatile Embodied Network for Omni-bodied Motion tracking](https://arxiv.org/abs/2606.16696) | 2026.06 |  | ⏳ 待读 |
| 1013  | [λ-Reachability: Geometric-Horizon Safety Bellman Equations for Humanoid Safety](https://arxiv.org/abs/2606.16022) | 2026.06 |  | ⏳ 待读 |
| 1014  | [WT-UMI: Tactile-based Whole-Body Manipulation via Force-Supervised Contact-Aware Planning](https://arxiv.org/abs/2606.13232) | 2026.06 |  | ⏳ 待读 |
| 1015  | [GenHOI: Contact-Aware Humanoid-Object Interaction by Imitating Generated Videos without Task-Specific Training](https://arxiv.org/abs/2606.12995) | 2026.06 |  | ⏳ 待读 |
| 1016  | [Stubborn: A Streamlined and Unified Reinforcement Learning Framework for Robust Motion Tracking and Fall Recovery for Humanoids](https://arxiv.org/abs/2606.12814) | 2026.06 |  | ⏳ 待读 |
| 1017  | [Critic Architecture Matters: Dual vs. Unified Critics for Humanoid Loco-Manipulation](https://arxiv.org/abs/2606.11891) | 2026.06 |  | ⏳ 待读 |
| 1018  | [RoboNaldo: Accurate, Stable and Powerful Humanoid Soccer Shooting via Motion-Guided Curriculum Reinforcement Learning](https://arxiv.org/abs/2606.11092) | 2026.06 |  | ⏳ 待读 |
| 1019  | [VAIC: Vision-Guided Humanoid Agile Object Interaction Control via Decoupled Commands](https://arxiv.org/abs/2606.09286) | 2026.06 |  | ⏳ 待读 |
| 1020  | [OASIS: From Simulation Data Collection to Real-World Humanoid Loco-Manipulation](https://arxiv.org/abs/2606.08548) | 2026.06 |  | ⏳ 待读 |
| 1021  | [EgoPriMo: Egocentric Motion Generation for Interactive Humanoid Control](https://arxiv.org/abs/2606.08495) | 2026.06 |  | ⏳ 待读 |
| 1022  | [Cooperative Long Rope Skipping via Multi-Agent Reinforcement Learning](https://arxiv.org/abs/2606.08064) | 2026.06 |  | ⏳ 待读 |
| 1023  | [LIMMT: Less is More for Motion Tracking](https://arxiv.org/abs/2606.06953) | 2026.06 |  | ⏳ 待读 |
| 1024  | [MotionDisco: Motion Discovery for Extreme Humanoid Loco-Manipulation](https://arxiv.org/abs/2606.06139) | 2026.06 |  | ⏳ 待读 |
| 1025  | [LadderMan: Learning Humanoid Perceptive Ladder Climbing](https://arxiv.org/abs/2606.05873) | 2026.06 |  | ⏳ 待读 |
| 1026  | [Accelerating and Scaling MPC-Guided Reinforcement Learning for Humanoid Locomotion and Manipulation](https://arxiv.org/abs/2606.05687) | 2026.06 | 🌟 | ⏳ 待读 |
| 1027  | [M3imic: Learning a Versatile Whole-Body Controller for Multimodal Motion Mimicking](https://arxiv.org/abs/2606.04829) | 2026.06 | 🌟 | ⏳ 待读 |
| 1028  | [Bionic Human-Motion Style Transfer for Physically Executable Whole-Body Control of Humanoid Robots](https://arxiv.org/abs/2606.03536) | 2026.06 |  | ⏳ 待读 |
| 1029  | [Human2Humanoid: Physics-Aware Cross-Morphology Motion Retargeting for Humanoid Robots](https://arxiv.org/abs/2606.03476) | 2026.06 |  | ⏳ 待读 |
| 1030  | [PHASOR: Phase-Anchored Universal Action Representations for Humanoid Embodiments](https://arxiv.org/abs/2606.01851) | 2026.06 |  | ⏳ 待读 |
| 1031  | [LEGS: Fine-Tuning Teleop-Free VLAs for Humanoid Loco-manipulation in an Embodied Gaussian Splatting World](https://arxiv.org/abs/2606.01458) | 2026.06 |  | ⏳ 待读 |
| 1032  | [Constrained Whole-Body Tracking for Humanoid Robots](https://arxiv.org/abs/2606.00374) | 2026.06 |  | ⏳ 待读 |
| 1033  | [HOIST: Humanoid Optimization with Imitation and Sample-efficient Tuning for Manipulating Suspended Loads](https://arxiv.org/abs/2606.00252) | 2026.06 |  | ⏳ 待读 |
| 1034  | [Direct Dynamic Retargeting for Humanoid Imitation Learning from Videos](https://arxiv.org/abs/2605.23762) | 2026.05 |  | ⏳ 待读 |
| 1035  | [Any2Any: Efficient Cross-Embodiment Transfer for Humanoid Whole-Body Tracking](https://arxiv.org/abs/2605.23733) | 2026.05 |  | ⏳ 待读 |
| 1036  | [Imagine2Real: Towards Zero-shot Humanoid-Object Interaction via Video Generative Priors](https://arxiv.org/abs/2605.22272) | 2026.05 |  | ⏳ 待读 |
| 1037  | [Humanoid Whole-Body Manipulation via Active Spatial Brain and Generalizable Action Cerebellum](https://arxiv.org/abs/2605.21133) | 2026.05 |  | ⏳ 待读 |
| 1038  | [CEER: Compliant End-Effector and Root Control as a Unified Interface for Hierarchical Humanoid Loco-Manipulation](https://arxiv.org/abs/2605.19981) | 2026.05 |  | ⏳ 待读 |
| 1039  | [HoloMotion-1 Technical Report](https://arxiv.org/abs/2605.15336) | 2026.05 |  | ⏳ 待读 |
| 1040  | [Before the Body Moves: Learning Anticipatory Joint Intent for Language-Conditioned Humanoid Control](https://arxiv.org/abs/2605.14417) | 2026.05 |  | ⏳ 待读 |
| 1041  | [BifrostUMI: Bridging Robot-Free Demonstrations and Humanoid Whole-Body Manipulation](https://arxiv.org/abs/2605.03452) | 2026.05 |  | ⏳ 待读 |
| 1042  | [VOFA: Visual Object Goal Pushing with Force-Adaptive Control for Humanoids](https://arxiv.org/abs/2605.01518) | 2026.05 |  | ⏳ 待读 |
| 1043  | [ExoActor: Exocentric Video Generation as Generalizable Interactive Humanoid Control](https://arxiv.org/abs/2604.27711) | 2026.04 |  | ⏳ 待读 |
| 1044  | [Egocentric Tactile and Proximity Sensors as Observation Priors for Humanoid Collision Avoidance](https://arxiv.org/abs/2604.25554) | 2026.04 |  | ⏳ 待读 |
| 1045  | [RPG: Robust Policy Gating for Smooth Multi-Skill Transitions in Humanoid Fighting](https://arxiv.org/abs/2604.21355) | 2026.04 |  | ⏳ 待读 |
| 1046  | [Learn Weightlessness: Imitate Non-Self-Stabilizing Motions on Humanoid Robot](https://arxiv.org/abs/2604.21351) | 2026.04 |  | ⏳ 待读 |
| 1047  | [UniT: Toward a Unified Physical Language for Human-to-Humanoid Policy Learning and World Modeling](https://arxiv.org/abs/2604.19734) | 2026.04 |  | ⏳ 待读 |
| 1048  | [Switch: Learning Agile Skills Switching for Humanoid Robots](https://arxiv.org/abs/2604.14834) | 2026.04 |  | ⏳ 待读 |
| 1049  | [Tree Learning: A Multi-Skill Continual Learning Framework for Humanoid Robots](https://arxiv.org/abs/2604.12909) | 2026.04 |  | ⏳ 待读 |
| 1050  | [CLAW: Composable Language-Annotated Whole-body Motion Generation](https://arxiv.org/abs/2604.11251) | 2026.04 | 🌟 | ⏳ 待读 |
| 1051  | [HEX: Humanoid-Aligned Experts for Cross-Embodiment Whole-Body Manipulation](https://arxiv.org/abs/2604.07993) | 2026.04 |  | ⏳ 待读 |
| 1052  | [SMASH: Mastering Scalable Whole-Body Skills for Humanoid Ping-Pong with Egocentric Vision](https://arxiv.org/abs/2604.01158) | 2026.04 |  | ⏳ 待读 |
| 1053  | [BAT: Balancing Agility and Stability via Online Policy Switching for Long-Horizon Whole-Body Humanoid Control](https://arxiv.org/abs/2604.01064) | 2026.04 |  | ⏳ 待读 |
| 1054  | [DreamControl-v2: Simpler and Scalable Autonomous Humanoid Skills via Trainable Guided Diffusion Priors](https://arxiv.org/abs/2604.00202) | 2026.04 |  | ⏳ 待读 |
| 1055  | [AGILE: A Comprehensive Workflow for Humanoid Loco-Manipulation Learning](https://arxiv.org/abs/2603.20147) | 2026.03 |  | ⏳ 待读 |
| 1056  | [Morphology-Consistent Humanoid Interaction through Robot-Centric Video Synthesis](https://arxiv.org/abs/2603.19709) | 2026.03 |  | ⏳ 待读 |
| 1057  | [PhyGile: Physics-Prefix Guided Motion Generation for Agile General Humanoid Motion Tracking](https://arxiv.org/abs/2603.19305) | 2026.03 |  | ⏳ 待读 |
| 1058  | [RoboForge: Physically Optimized Text-guided Whole-Body Locomotion for Humanoids](https://arxiv.org/abs/2603.17927) | 2026.03 |  | ⏳ 待读 |
| 1059  | [ECHO: Edge-Cloud Humanoid Orchestration for Language-to-Motion Control](https://arxiv.org/abs/2603.16188) | 2026.03 |  | ⏳ 待读 |
| 1060  | [CyboRacket: A Perception-to-Action Framework for Humanoid Racket Sports](https://arxiv.org/abs/2603.14605) | 2026.03 |  | ⏳ 待读 |
| 1061  | [REFINE-DP: Diffusion Policy Fine-tuning for Humanoid Loco-manipulation via Reinforcement Learning](https://arxiv.org/abs/2603.13707) | 2026.03 |  | ⏳ 待读 |
| 1062  | [FastDSAC: Unlocking the Potential of Maximum Entropy RL in High-Dimensional Humanoid Control](https://arxiv.org/abs/2603.12612) | 2026.03 |  | ⏳ 待读 |
| 1063  | [SPARK: Skeleton-Parameter Aligned Retargeting on Humanoid Robots with Kinodynamic Trajectory Optimization](https://arxiv.org/abs/2603.11480) | 2026.03 |  | ⏳ 待读 |
| 1064  | [Cybo-Waiter: A Physical Agentic Framework for Humanoid Whole-Body Locomotion-Manipulation](https://arxiv.org/abs/2603.10675) | 2026.03 |  | ⏳ 待读 |
| 1065  | [Kinodynamic Motion Retargeting for Humanoid Locomotion via Multi-Contact Whole-Body Trajectory Optimization](https://arxiv.org/abs/2603.09956) | 2026.03 |  | ⏳ 待读 |
| 1066  | [MetaWorld-X: Hierarchical World Modeling via VLM-Orchestrated Experts for Humanoid Loco-Manipulation](https://arxiv.org/abs/2603.08572) | 2026.03 |  | ⏳ 待读 |
| 1067  | [HybridMimic: Hybrid RL-Centroidal Control for Humanoid Motion Mimicking](https://arxiv.org/abs/2603.06775) | 2026.03 |  | ⏳ 待读 |
| 1068  | [PhysiFlow: Physics-Aware Humanoid Whole-Body VLA via Multi-Brain Latent Flow Matching and Robust Tracking](https://arxiv.org/abs/2603.05410) | 2026.03 |  | ⏳ 待读 |
| 1069  | [Cognition to Control - Multi-Agent Learning for Human-Humanoid Collaborative Transport](https://arxiv.org/abs/2603.03768) | 2026.03 |  | ⏳ 待读 |
| 1070  | [Interaction-Aware Whole-Body Control for Compliant Object Transport](https://arxiv.org/abs/2603.03751) | 2026.03 |  | ⏳ 待读 |
| 1071  | [Rhythm: Learning Interactive Whole-Body Control for Dual Humanoids](https://arxiv.org/abs/2603.02856) | 2026.03 |  | ⏳ 待读 |
| 1072  | [Scaling Tasks, Not Samples: Mastering Humanoid Control through Multi-Task Model-Based Reinforcement Learning](https://arxiv.org/abs/2603.01452) | 2026.03 |  | ⏳ 待读 |
| 1073  | [Pro-HOI: Perceptive Root-guided Humanoid-Object Interaction](https://arxiv.org/abs/2603.01126) | 2026.03 |  | ⏳ 待读 |
| 1074  | [OmniTrack: General Motion Tracking via Physics-Consistent Reference](https://arxiv.org/abs/2602.23832) | 2026.02 |  | ⏳ 待读 |
| 1075  | [Generalizing from References using a Multi-Task Reference and Goal-Driven RL Framework](https://arxiv.org/abs/2602.20375) | 2026.02 |  | ⏳ 待读 |
| 1076  | [AdaptManip: Learning Adaptive Whole-Body Object Lifting and Delivery with Online Recurrent State Estimation](https://arxiv.org/abs/2602.14363) | 2026.02 |  | ⏳ 待读 |
| 1077  | [A Kung Fu Athlete Bot That Can Do It All Day: Highly Dynamic, Balance-Challenging Motion Dataset and Autonomous Fall-Resilient Tracking](https://arxiv.org/abs/2602.13656) | 2026.02 |  | ⏳ 待读 |
| 1078  | [Flow Policy Gradients for Robot Control](https://arxiv.org/abs/2602.02481) | 2026.02 |  | ⏳ 待读 |
| 1079  | [Green-VLA: Staged Vision-Language-Action Model for Generalist Robots](https://arxiv.org/abs/2602.00919) | 2026.02 |  | ⏳ 待读 |
| 1080  | [Task-Centric Policy Optimization from Misaligned Motion Priors](https://arxiv.org/abs/2601.19411) | 2026.01 |  | ⏳ 待读 |
| 1081  | [MetaWorld: Skill Transfer and Composition in a Hierarchical World Model for Grounding High-Level Instructions](https://arxiv.org/abs/2601.17507) | 2026.01 |  | ⏳ 待读 |
| 1082  | [Learning a Unified Latent Space for Cross-Embodiment Robot Control](https://arxiv.org/abs/2601.15419) | 2026.01 |  | ⏳ 待读 |
| 1083  | [AdaMorph: Unified Motion Retargeting via Embodiment-Aware Adaptive Transformers](https://arxiv.org/abs/2601.07284) | 2026.01 |  | ⏳ 待读 |
| 1084  | [World-Coordinate Human Motion Retargeting via SAM 3D Body](https://arxiv.org/abs/2512.21573) | 2025.12 |  | ⏳ 待读 |
| 1085  | [Asynchronous Fast-Slow Vision-Language-Action Policies for Whole-Body Robotic Manipulation](https://arxiv.org/abs/2512.20188) | 2025.12 |  | ⏳ 待读 |
| 1086  | [Multi-Domain Motion Embedding: Expressive Real-Time Mimicry for Legged Robots](https://arxiv.org/abs/2512.07673) | 2025.12 |  | ⏳ 待读 |
| 1087  | [From Generated Human Videos to Physically Plausible Robot Trajectories](https://arxiv.org/abs/2512.05094) | 2025.12 |  | ⏳ 待读 |
| 1088  | [CBF-RL: Safety Filtering Reinforcement Learning in Training with Control Barrier Functions](https://arxiv.org/abs/2510.14959) | 2025.10 | 🌟 | ⏳ 待读 |
| 1089  | [Learning to Act Through Contact: A Unified View of Multi-Task Robot Learning](https://arxiv.org/abs/2510.03599) | 2025.10 |  | ⏳ 待读 |
| 1090  | [Like Playing a Video Game: Spatial-Temporal Optimization of Foot Trajectories for Controlled Football Kicking in Bipedal Robots](https://arxiv.org/abs/2510.01843) | 2025.10 |  | ⏳ 待读 |
| 1091  | [MoReFlow: Motion Retargeting Learning through Unsupervised Flow Matching](https://arxiv.org/abs/2509.25600) | 2025.09 |  | ⏳ 待读 |
| 1092  | [CoTaP: Compliant Task Pipeline and Reinforcement Learning of Its Controller with Compliance Modulation](https://arxiv.org/abs/2509.25443) | 2025.09 |  | ⏳ 待读 |
| 1093  | [Latent Conditioned Loco-Manipulation Using Motion Priors](https://arxiv.org/abs/2509.16061) | 2025.09 |  | ⏳ 待读 |
| 1094  | [Towards Human-level Intelligence via Human-like Whole-Body Manipulation](https://arxiv.org/abs/2507.17141) | 2025.07 |  | ⏳ 待读 |
| 1095  | [Realizing Text-Driven Motion Generation on NAO Robot: A Reinforcement Learning-Optimized Control Pipeline](https://arxiv.org/abs/2506.05117) | 2025.06 |  | ⏳ 待读 |
| 1096  | [Learning a Unified Policy for Position and Force Control in Legged Loco-Manipulation](https://arxiv.org/abs/2505.20829) | 2025.05 |  | ⏳ 待读 |
| 1097  | [APEX: Action Priors Enable Efficient Exploration for Robust Motion Tracking on Legged Robots](https://arxiv.org/abs/2505.10022) | 2025.05 |  | ⏳ 待读 |
| 1098  | [TDMPBC: Self-Imitative Reinforcement Learning for Humanoid Robot Control](https://arxiv.org/abs/2502.17322) | 2025.02 |  | ⏳ 待读 |
| 1099  | [Humanoid-VLA: Towards Universal Humanoid Control with Visual Integration](https://arxiv.org/abs/2502.14795) | 2025.02 |  | ⏳ 待读 |
| 1100  | [RHINO: Learning Real-Time Humanoid-Human-Object Interaction from Human Demonstrations](https://arxiv.org/abs/2502.13134) | 2025.02 |  | ⏳ 待读 |
| 1101  | [STRIDE: Automating Reward Design, Deep Reinforcement Learning Training and Feedback Optimization in Humanoid Robotics Locomotion](https://arxiv.org/abs/2502.04692) | 2025.02 |  | ⏳ 待读 |
| 1102  | [Humanoid Locomotion and Manipulation: Current Progress and Challenges in Control, Planning, and Learning](https://arxiv.org/abs/2501.02116) | 2025.01 |  | ⏳ 待读 |
| 1103  | [E2H: A Two-Stage Non-Invasive Neural Signal Driven Humanoid Robotic Whole-Body Control Framework](https://arxiv.org/abs/2410.02141) | 2024.10 |  | ⏳ 待读 |
| 1104  | [Preferenced Oracle Guided Multi-mode Policies for Dynamic Bipedal Loco-Manipulation](https://arxiv.org/abs/2410.01030) | 2024.10 |  | ⏳ 待读 |
| 24   | [LATENT: Learning Athletic Humanoid Tennis Skills from Imperfect Human Motion Data](https://arxiv.org/abs/2603.12686)                                            | 2026-04-24 |     | ✅ 完成 |
| 25   | [Ψ₀: An Open Foundation Model Towards Universal Humanoid Loco-Manipulation](https://arxiv.org/abs/2603.12263)                                                    | 2026-04-25 |     | ✅ 完成 |
| 26   | [SteadyTray: Learning Object Balancing Tasks in Humanoid Tray Transport via Residual RL](https://arxiv.org/abs/2603.10306)                                       | 2026-04-25 |     | ✅ 完成 |
| 27   | [ZeroWBC: Learning Natural Visuomotor Humanoid Control from Egocentric Video](https://arxiv.org/abs/2603.09170)                                                  | 2026-04-26 |     | ✅ 完成 |
| 28   | [Embedding Classical Balance Control Principles in RL for Humanoid Recovery](https://arxiv.org/abs/2603.08619)                                                 | 2026-04-28 |     | ✅ 完成 |
| 29   | ULTRA: Unified Multimodal Control for Autonomous Humanoid Whole-Body Loco-Manipulation                                                                           | 2026-03-07 |     | ✅ 完成 |
| 30   | OmniXtreme: Breaking the Generality Barrier in High-Dynamic Humanoid Control                                                                                     | 2026-03-08 |     | ✅ 完成 |
| 31   | LessMimic: Long-Horizon Humanoid Interaction with Unified Distance Field Representations                                                                         | -          |     | ⏳ 待读 |
| 32   | Learning Humanoid End-Effector Control for Open-Vocabulary Visual Loco-Manipulation                                                                              | -          |     | ⏳ 待读 |
| 33   | VIGOR: Visual Goal-In-Context Inference for Unified Humanoid Fall Safety                                                                                         | -          |     | ⏳ 待读 |
| 34   | [Perceptive Humanoid Parkour: Chaining Dynamic Human Skills via Motion Matching](https://arxiv.org/abs/2602.15827) ✅ [笔记](04_Loco-Manipulation_and_WBC/Perceptive_Humanoid_Parkour__Chaining_Dynamic_Human_Skills_via_Motion_Matching/Perceptive_Humanoid_Parkour__Chaining_Dynamic_Human_Skills_via_Motion_Matching.md) | 2026-09-24 |     | ✅ 完成 |
| 35   | [MeshMimic: Geometry-Aware Humanoid Motion Learning through 3D Scene Reconstruction](https://arxiv.org/abs/2602.15733)                                           | 2026-04-29 |     | ✅ 完成 |
| 36   | [General Humanoid Whole-Body Control via Pretraining and Fast Adaptation](https://arxiv.org/abs/2602.11929)                                                      | 2026-04-29 |     | ✅ 完成 |
| 37   | [HAIC: Humanoid Agile Object Interaction Control via Dynamics-Aware World Model](https://arxiv.org/abs/2602.11758)                                               | 2026-04-29 |     | ✅ 完成 |
| 38   | [EgoHumanoid: Unlocking In-the-Wild Loco-Manipulation with Robot-Free Egocentric Demonstration](https://arxiv.org/abs/2602.10106)                                | 2026-04-29 |     | ✅ 完成 |
| 39   | [MOSAIC: Bridging the Sim-to-Real Gap in Generalist Humanoid Motion Tracking and Teleoperation with Rapid Residual Adaptation](https://arxiv.org/abs/2602.08594) ✅ [笔记](10_Sim-to-Real/MOSAIC__Bridging_the_Sim-to-Real_Gap_in_Generalist_Humanoid_Motion_Tracking/MOSAIC__Bridging_the_Sim-to-Real_Gap_in_Generalist_Humanoid_Motion_Tracking.md) | 2026-05-01 |     | ✅ 完成 |
| 40   | [Learning Human-Like Badminton Skills for Humanoid Robots](https://arxiv.org/abs/2602.08370)                                                                     | 2026-05-02 |     | ✅ 完成 |
| 41   | [TextOp: Real-time Interactive Text-Driven Humanoid Robot Motion Generation and Control](https://arxiv.org/abs/2602.07439)                                       | 2026-05-03 |     | ✅ 完成 |
| 42   | [Humanoid Manipulation Interface: Humanoid Whole-Body Manipulation from Robot-Free Demonstrations](https://arxiv.org/abs/2602.06643)                             | 2026-05-04 |     | ✅ 完成 |
| 43   | [HiWET: Hierarchical World-Frame End-Effector Tracking for Long-Horizon Humanoid Loco-Manipulation](https://arxiv.org/abs/2602.06341)                            | 2026-05-04 |     | ✅ 完成 |
| 44   | [Learning Soccer Skills for Humanoid Robots: A Progressive Perception-Action Framework](https://arxiv.org/abs/2602.05310)                                        | 2026.02    |     | ⏳ 待读 |
| 45   | [PDF-HR: Pose Distance Fields for Humanoid Robots](https://arxiv.org/abs/2602.04851)                                                                             | 2026-05-06 |     | ✅ 完成 |
| 46   | [HUSKY: Humanoid Skateboarding System via Physics-Aware Whole-Body Control](https://arxiv.org/abs/2602.03205)                                                    | 2026-05-07 |     | ✅ 完成 |
| 47   | [Embodiment-Aware Generalist Specialist Distillation for Unified Humanoid Whole-Body Control](https://arxiv.org/abs/2602.02960)                                  | 2026.02    |     | ⏳ 待读 |
| 48   | [HumanX: Toward Agile and Generalizable Humanoid Interaction Skills from Human Videos](https://arxiv.org/abs/2602.02473)                                         | 2026-05-09 |     | ✅ 完成 |
| 49   | [TTT-Parkour: Rapid Test-Time Training for Perceptive Robot Parkour](https://arxiv.org/abs/2602.02331)                                                           | 2026-05-13 |     | ✅ 完成 |
| 50   | [ZEST: Zero-shot Embodied Skill Transfer for Athletic Robot Control](https://arxiv.org/abs/2602.00401)                                                           | 2026-05-14 |     | ✅ 完成 |
| 51   | [Robust and Generalized Humanoid Motion Tracking](https://arxiv.org/abs/2601.23080)                                                                              | 2026-05-17 |     | ✅ 完成 |
| 52   | [RoboStriker: Hierarchical Decision-Making for Autonomous Humanoid Boxing](https://arxiv.org/abs/2601.22517)                                                     | 2026.01    | 2026-05-22 | ✅ 已完成 |
| 53   | [PILOT: A Perceptive Integrated Low-level Controller for Loco-manipulation over Unstructured Scenes](https://arxiv.org/abs/2601.17440)                           | 2026.01    | 2026-06-02 | ✅ 已完成 |
| 54   | [Collision-Free Humanoid Traversal in Cluttered Indoor Scenes](https://arxiv.org/abs/2601.16035) ✅ [笔记](04_Loco-Manipulation_and_WBC/Collision-Free_Humanoid_Traversal_in_Cluttered_Indoor_Scenes/Collision-Free_Humanoid_Traversal_in_Cluttered_Indoor_Scenes.md) | 2026.01    | 2026-06-13 | ✅ 已总结 |
| 55   | [FRoM-W1: Towards General Humanoid Whole-Body Control with Language Instructions](https://arxiv.org/abs/2601.12799)                                              | 2026.01    |     | ⏳ 待读 |
| 56   | [Learning Whole-Body Human-Humanoid Interaction from Human-Human Demonstrations](https://arxiv.org/abs/2601.09518)                                               | 2026.01    |     | ⏳ 待读 |
| 57   | [Hiking in the Wild: A Scalable Perceptive Parkour Framework for Humanoids](https://arxiv.org/abs/2601.07718)                                                    | 2026.01    |     | ⏳ 待读 |
| 58   | [Deep Whole-body Parkour](https://arxiv.org/abs/2601.07701)                                                                                                      | 2026.01    |     | ⏳ 待读 |
| 59   | [Coordinated Humanoid Manipulation with Choice Policies](https://arxiv.org/abs/2512.25072)                                                                       | 2025.12    |     | ⏳ 待读 |
| 60   | [UniAct: Unified Motion Generation and Action Streaming for Humanoid Robots](https://arxiv.org/abs/2512.24321)                                                   | 2025.12    |     | ⏳ 待读 |
| 61   | [EGM: Efficiently Learning General Motion Tracking Policy for High Dynamic Humanoid Whole-Body Control](https://arxiv.org/abs/2512.19043)                        | 2025.12    |     | ⏳ 待读 |
| 62   | [Semantic Co-Speech Gesture Synthesis and Real-Time Control for Humanoid Robots](https://arxiv.org/abs/2512.17183)                                               | 2025.12    | 2026-05-19 | ✅ 已完成 |
| 63   | [CHIP: Adaptive Compliance for Humanoid Control through Hindsight Perturbation](https://arxiv.org/abs/2512.14689)                                                | 2025.12    |     | ⏳ 待读 |
| 64   | [PvP: Data-Efficient Humanoid Robot Learning with Proprioceptive-Privileged Contrastive Representations](https://arxiv.org/abs/2512.13093) ✅ [笔记](04_Loco-Manipulation_and_WBC/PvP__Data-Efficient_Humanoid_Robot_Learning_with_Proprioceptive-Privileged_Contrastive/PvP__Data-Efficient_Humanoid_Robot_Learning_with_Proprioceptive-Privileged_Contrastive.md) | 2025.12    | 2026-06-29 | ✅ 已总结 |
| 65   | [Learning Agile Striker Skills for Humanoid Soccer Robots from Noisy Sensory Input](https://arxiv.org/abs/2512.06571)                                            | 2025.12    |     | ⏳ 待读 |
| 66   | [Discovering Self-Protective Falling Policy for Humanoid Robot via Deep Reinforcement Learning](https://arxiv.org/abs/2512.01336)                                | 2025.12    |     | ⏳ 待读 |
| 67   | [Opening the Sim-to-Real Door for Humanoid Pixel-to-Action Policy Transfer](https://arxiv.org/abs/2512.01061)                                                    | 2025.12    |     | ⏳ 待读 |
| 68   | [Commanding Humanoid by Free-form Language: A Large Language Action Model with Unified Motion Vocabulary](https://arxiv.org/abs/2511.22963)                      | 2025.11    |     | ⏳ 待读 |
| 69   | [Kinematics-Aware Multi-Policy Reinforcement Learning for Force-Capable Humanoid Loco-Manipulation](https://arxiv.org/abs/2511.21169)                            | 2025.11    |     | ⏳ 待读 |
| 70   | [HAFO: A Force-Adaptive Control Framework for Humanoid Robots in Intense Interaction Environments](https://arxiv.org/abs/2511.20275) ✅ [笔记](04_Loco-Manipulation_and_WBC/HAFO__A_Force-Adaptive_Control_Framework_for_Humanoid_Robots_in_Intense_Interact/HAFO__A_Force-Adaptive_Control_Framework_for_Humanoid_Robots_in_Intense_Interact.md) | 2025.11    | 2026-07-31 | ✅ 已总结 |
| 71   | [SENTINEL: A Fully End-to-End Language-Action Model for Humanoid Whole Body Control](https://arxiv.org/abs/2511.19236)                                           | 2025.11    |     | ⏳ 待读 |
| 72   | [SafeFall: Learning Protective Control for Humanoid Robots](https://arxiv.org/abs/2511.18509)                                                                    | 2025.11    |     | ⏳ 待读 |
| 73   | [Agility Meets Stability: Versatile Humanoid Control with Heterogeneous Data](https://arxiv.org/abs/2511.17373)                                                  | 2025.11    |     | ⏳ 待读 |
| 74   | [VIRAL: Visual Sim-to-Real at Scale for Humanoid Loco-Manipulation](https://arxiv.org/abs/2511.15200)                                                            | 2025.11    |     | ⏳ 待读 |
| 75   | [HMC: Learning Heterogeneous Meta-Control for Contact-Rich Loco-Manipulation](https://arxiv.org/abs/2511.14756)                                                  | 2025.11    |     | ⏳ 待读 |
| 76   | [Humanoid Whole-Body Badminton via Multi-Stage Reinforcement Learning](https://arxiv.org/abs/2511.11218)                                                         | 2025.11    |     | ⏳ 待读 |
| 77   | [Robot Crash Course: Learning Soft and Stylized Falling](https://arxiv.org/abs/2511.10635)                                                                       | 2025.11    |     | ⏳ 待读 |
| 78   | [Unveiling the Impact of Data and Model Scaling on High-Level Control for Humanoid Robots](https://arxiv.org/abs/2511.09241)                                     | 2025.11    |     | ⏳ 待读 |
| 79   | [SONIC: Supersizing Motion Tracking for Natural Humanoid Whole-Body Control](https://arxiv.org/abs/2511.07820)                                                   | 2025.11    |     | ⏳ 待读 |
| 80   | [Unified Humanoid Fall-Safety Policy from a Few Demonstrations](https://arxiv.org/abs/2511.07407)                                                                | 2025.11    |     | ⏳ 待读 |
| 81   | [Towards Adaptive Humanoid Control via Multi-Behavior Distillation and Reinforced Fine-Tuning](https://arxiv.org/abs/2511.06371)                                 | 2025.11    |     | ⏳ 待读 |
| 82   | [GentleHumanoid: Learning Upper-body Compliance for Contact-rich Human and Object Interaction](https://arxiv.org/abs/2511.04679)                                 | 2026-04-19 |     | ✅ 完成 |
| 83   | [BFM-Zero: A Promptable Behavioral Foundation Model for Humanoid Control Using Unsupervised Reinforcement Learning](https://arxiv.org/abs/2511.04131) ✅ [笔记](04_Loco-Manipulation_and_WBC/BFM-Zero__A_Promptable_Behavioral_Foundation_Model_for_Humanoid_Control/BFM-Zero__A_Promptable_Behavioral_Foundation_Model_for_Humanoid_Control.md) | 2025.11    | 2026-08-11 | ✅ 已总结 |
| 84   | [Learning Vision-Driven Reactive Soccer Skills for Humanoid Robots](https://arxiv.org/abs/2511.03996) ✅ [笔记](04_Loco-Manipulation_and_WBC/Learning_Vision-Driven_Reactive_Soccer_Skills_for_Humanoid_Robots/Learning_Vision-Driven_Reactive_Soccer_Skills_for_Humanoid_Robots.md) | 2025.11    | 2026-09-02 | ✅ 已总结 |
| 85   | [TWIST2: Scalable, Portable, and Holistic Humanoid Data Collection System](https://arxiv.org/abs/2511.02832)                                                     | 2025.11    |     | ⏳ 待读 |
| 86   | [Thor: Towards Human-Inspired Whole-Body Reactions for Intense Contact-Rich Environments](https://arxiv.org/abs/2510.26280) ✅ [笔记](04_Loco-Manipulation_and_WBC/Thor__Towards_Human-Inspired_Whole-Body_Reactions_for_Intense_Contact-Rich_Environments/Thor__Towards_Human-Inspired_Whole-Body_Reactions_for_Intense_Contact-Rich_Environments.md) | 2025-10-30 |     | ✅ 已总结 |
| 87   | [One-shot Humanoid Whole-body Motion Learning](https://arxiv.org/abs/2510.25241)                                                                                 | 2025.10    |     | ⏳ 待读 |
| 88   | [Humanoid Goalkeeper: Learning from Position Conditioned Task-Motion Constraints](https://arxiv.org/abs/2510.18002)                                              | 2025.10    |     | ⏳ 待读 |
| 89   | [From Language to Locomotion: Retargeting-free Humanoid Control via Motion Latent Guidance](https://arxiv.org/abs/2510.14952)                                    | 2025.10    |     | ⏳ 待读 |
| 90   | [Towards Adaptable Humanoid Control via Adaptive Motion Tracking](https://arxiv.org/abs/2510.14454)                                                              | 2025.10    |     | ⏳ 待读 |
| 91   | [Learning Human-Humanoid Coordination for Collaborative Object Carrying](https://arxiv.org/abs/2510.14293)                                                       | 2025.10    |     | ⏳ 待读 |
| 92   | [Ego-Vision World Model for Humanoid Contact Planning](https://arxiv.org/abs/2510.11682)                                                                         | 2025.10    |     | ⏳ 待读 |
| 93   | [DemoHLM: From One Demonstration to Generalizable Humanoid Loco-Manipulation](https://arxiv.org/abs/2510.11258)                                                  | 2025.10    |     | ⏳ 待读 |
| 94   | [PhysHSI: Towards a Real-World Generalizable and Natural Humanoid-Scene Interaction System](https://arxiv.org/abs/2510.11072)                                    | 2025.10    |     | ⏳ 待读 |
| 95   | [It Takes Two: Learning Interactive Whole-Body Control Between Humanoid Robots](https://arxiv.org/abs/2510.10206)                                                | 2025.10    |     | ⏳ 待读 |
| 96   | [ResMimic: From General Motion Tracking to Humanoid Whole-body Loco-Manipulation via Residual Learning](https://arxiv.org/abs/2510.05070)                        | 2025.10    |     | ⏳ 待读 |
| 97   | [HumanoidExo: Scalable Whole-Body Humanoid Manipulation via Wearable Exoskeleton](https://arxiv.org/abs/2510.03022)                                              | 2025.10    |     | ⏳ 待读 |
| 98   | [Retargeting Matters: General Motion Retargeting for Humanoid Motion Tracking](https://arxiv.org/abs/2510.02252)                                                 | 2025.10    |     | ⏳ 待读 |
| 99   | [OmniRetarget: Interaction-Preserving Data Generation for Humanoid Whole-Body Loco-Manipulation and Scene Interaction](https://arxiv.org/abs/2509.26633)         | 2025.09    |     | ⏳ 待读 |
| 100  | [Towards Versatile Humanoid Table Tennis: Unified Reinforcement Learning with Prediction Augmentation](https://arxiv.org/abs/2509.21690)                         | 2025.09    |     | ⏳ 待读 |
| 101  | [SEEC: Stable End-Effector Control with Model-Enhanced Residual Learning for Humanoid Loco-Manipulation](https://arxiv.org/abs/2509.21231)                       | 2025.09    |     | ⏳ 待读 |
| 102  | [VisualMimic: Visual Humanoid Loco-Manipulation via Motion Tracking and Generation](https://arxiv.org/abs/2509.20322)                                            | 2025.10    |     | ⏳ 待读 |
| 103  | [HDMI: Learning Interactive Humanoid Whole-Body Control from Human Videos](https://arxiv.org/abs/2509.16757) ✅ [笔记](04_Loco-Manipulation_and_WBC/HDMI__Learning_Interactive_Humanoid_Whole-Body_Control_from_Human_Videos/HDMI__Learning_Interactive_Humanoid_Whole-Body_Control_from_Human_Videos.md) | 2025.09    | 2026-10-05 | ✅ 已总结 |
| 104  | [KungfuBot 2: Learning Versatile Motion Skills for Humanoid Whole-Body Control](https://arxiv.org/abs/2509.16638)                                                | 2025.09    |     | ⏳ 待读 |
| 105  | [Implicit Kinodynamic Motion Retargeting for Human-to-humanoid Imitation Learning](https://arxiv.org/abs/2509.15443)                                             | 2025.09    |     | ⏳ 待读 |
| 106  | [DreamControl: Human-Inspired Whole-Body Humanoid Control for Scene Interaction via Guided Diffusion](https://arxiv.org/abs/2509.14353)                          | 2025.09    |     | ⏳ 待读 |
| 107  | [Track Any Motions under Any Disturbances](https://arxiv.org/abs/2509.13833)                                                                                     | 2025.09    |     | ⏳ 待读 |
| 108  | [Behavior Foundation Model for Humanoid Robots](https://arxiv.org/abs/2509.13780)                                                                                | 2025.09    |     | ⏳ 待读 |
| 109  | [Embracing Bulky Objects with Humanoid Robots: Whole-Body Manipulation with Reinforcement Learning](https://arxiv.org/abs/2509.13534)                            | 2025.09    |     | ⏳ 待读 |
| 110  | [StageACT: Stage-Conditioned Imitation for Robust Humanoid Door Opening](https://arxiv.org/abs/2509.13200)                                                       | 2025.09    |     | ⏳ 待读 |
| 111  | [TrajBooster: Boosting Humanoid Whole-Body Manipulation via Trajectory-Centric Learning](https://arxiv.org/abs/2509.11839)                                       | 2025.09    |     | ⏳ 待读 |
| 112  | [HITTER: A HumanoId Table TEnnis Robot via Hierarchical Planning and Learning](https://arxiv.org/abs/2508.21043)                                                 | 2025.08    |     | ⏳ 待读 |
| 113  | [HuBE: Cross-Embodiment Human-like Behavior Execution for Humanoid Robots](https://arxiv.org/abs/2508.19002)                                                     | 2025.08    |     | ⏳ 待读 |
| 114  | [HumanoidVerse: A Versatile Humanoid for Vision-Language Guided Multi-Object Rearrangement](https://arxiv.org/abs/2508.16943)                                    | 2025.08    |     | ⏳ 待读 |
| 115  | [Task and Motion Planning for Humanoid Loco-manipulation](https://arxiv.org/abs/2508.14099)                                                                      | 2025.08    |     | ⏳ 待读 |
| 116  | [GBC: Generalized Behavior-Cloning Framework for Whole-Body Humanoid Imitation](https://arxiv.org/abs/2508.09960)                                                | 2025.08    |     | ⏳ 待读 |
| 117  | [A Whole-Body Motion Imitation Framework from Human Data for Full-Size Humanoid Robot](https://arxiv.org/abs/2508.00362)                                         | 2025.08    |     | ⏳ 待读 |
| 118  | [EMP: Executable Motion Prior for Humanoid Robot Standing Upper-body Motion Imitation](https://arxiv.org/abs/2507.15649)                                         | 2025.07    |     | ⏳ 待读 |
| 119  | [Keep on Going: Learning Robust Humanoid Motion Skills via Selective Adversarial Training](https://arxiv.org/abs/2507.08303)                                     | 2025.07    |     | ⏳ 待读 |
| 120  | [UniTracker: Learning Universal Whole-Body Motion Tracker for Humanoid Robots](https://arxiv.org/abs/2507.07356)                                                 | 2025.07    |     | ⏳ 待读 |
| 121  | [ULC: A Unified and Fine-Grained Controller for Humanoid Loco-Manipulation](https://arxiv.org/abs/2507.06905)                                                    | 2025.07    |     | ⏳ 待读 |
| 122  | [Learning Motion Skills with Adaptive Assistive Curriculum Force in Humanoid Robots](https://arxiv.org/abs/2506.23125)                                           | 2025.06    |     | ⏳ 待读 |
| 123  | [A Survey of Behavior Foundation Model: Next-Generation Whole-Body Control System of Humanoid Robots](https://arxiv.org/abs/2506.20487)                          | 2025.06    |     | ⏳ 待读 |
| 124  | [TACT: Humanoid Whole-body Contact Manipulation through Deep Imitation Learning with Tactile Modality](https://arxiv.org/abs/2506.15146)                         | 2025.06    |     | ⏳ 待读 |
| 125  | [GMT: General Motion Tracking for Humanoid Whole-Body Control](https://arxiv.org/abs/2506.14770)                                                                 | 2025.06    |     | ⏳ 待读 |
| 126  | [LeVERB: Humanoid Whole-Body Control with Latent Vision-Language Instruction](https://arxiv.org/abs/2506.13751)                                                  | 2025.06    |     | ⏳ 待读 |
| 127  | [From Experts to a Generalist: Toward General Whole-Body Control for Humanoid Robots](https://arxiv.org/abs/2506.12779)                                          | 2025.06    |     | ⏳ 待读 |
| 128  | [SkillBlender: Towards Versatile Humanoid Whole-Body Loco-Manipulation via Skill Blending](https://arxiv.org/abs/2506.09366)                                     | 2025.06    |     | ⏳ 待读 |
| 129  | [SLAC: Simulation-Pretrained Latent Action Space for Whole-Body Real-World Reinforcement Learning](https://arxiv.org/abs/2506.04147)                             | 2025.06    |     | ⏳ 待读 |
| 130  | [Hierarchical Intention-Aware Expressive Motion Generation for Humanoid Robots](https://arxiv.org/abs/2506.01563)                                                | 2025.06    |     | ⏳ 待读 |
| 131  | [From Motion to Behavior: Hierarchical Modeling of Humanoid Generative Behavior Control](https://arxiv.org/abs/2506.00043)                                       | 2025.06    |     | ⏳ 待读 |
| 132  | [SignBot: Learning Human-to-Humanoid Sign Language Interaction](https://arxiv.org/abs/2505.24266)                                                                | 2025.05    |     | ⏳ 待读 |
| 133  | [Learning Gentle Humanoid Locomotion and End-Effector Stabilization Control](https://arxiv.org/abs/2505.24198)                                                   | 2025.05    |     | ⏳ 待读 |
| 134  | [Mobi-π: Mobilizing Your Robot Learning Policy](https://arxiv.org/abs/2505.23692)                                                                                | 2025.05    |     | ⏳ 待读 |
| 135  | [SMAP: Self-supervised Motion Adaptation for Physically Plausible Humanoid Whole-body Control](https://arxiv.org/abs/2505.19463)                                 | 2025.05    |     | ⏳ 待读 |
| 136  | [H2-COMPACT: Human-Humanoid Co-Manipulation via Adaptive Contact Trajectory Policies](https://arxiv.org/abs/2505.17627) ✅ [笔记](04_Loco-Manipulation_and_WBC/H2-COMPACT__Human-Humanoid_Co-Manipulation_via_Adaptive_Contact_Trajectory/H2-COMPACT__Human-Humanoid_Co-Manipulation_via_Adaptive_Contact_Trajectory.md) | 2025.05    | 2026-09-07 | ✅ 已总结 |
| 137  | [Unleashing Humanoid Reaching Potential via Real-world-Ready Skill Space](https://arxiv.org/abs/2505.10918)                                                      | 2025.05    |     | ⏳ 待读 |
| 138  | [HuB: Learning Extreme Humanoid Balance](https://arxiv.org/abs/2505.07294)                                                                                       | 2025.05    |     | ⏳ 待读 |
| 139  | [FALCON: Learning Force-Adaptive Humanoid Loco-Manipulation](https://arxiv.org/abs/2505.06776) ✅ [笔记](04_Loco-Manipulation_and_WBC/FALCON__Learning_Force-Adaptive_Humanoid_Loco-Manipulation/FALCON__Learning_Force-Adaptive_Humanoid_Loco-Manipulation.md) | 2025.05    | 2026-10-05 | ✅ 已总结 |
| 140  | FAME: Force-Adaptive RL for Expanding the Manipulation Envelope of a Full-Scale Humanoid                                                                         | -          |     | ⏳ 待读 |
| 141  | [JAEGER: Dual-Level Humanoid Whole-Body Controller](https://arxiv.org/abs/2505.06584)                                                                            | 2025.05    |     | ⏳ 待读 |
| 142  | [AMO: Adaptive Motion Optimization for Hyper-Dexterous Humanoid Whole-Body Control](https://arxiv.org/abs/2505.03738)                                            | 2025.05    |     | ⏳ 待读 |
| 143  | [PyRoki: A Modular Toolkit for Robot Kinematic Optimization](https://arxiv.org/abs/2505.03728)                                                                   | 2025.05    |     | ⏳ 待读 |
| 144  | [TWIST: Teleoperated Whole-Body Imitation System](https://arxiv.org/abs/2505.02833)                                                                              | 2025.05    |     | ⏳ 待读 |
| 145  | [LangWBC: Language-directed Humanoid Whole-Body Control via End-to-end Learning](https://arxiv.org/abs/2504.21738)                                               | 2025.04    |     | ⏳ 待读 |
| 146  | [Physically Consistent Humanoid Loco-Manipulation using Latent Diffusion Models](https://arxiv.org/abs/2504.16843v1)                                             | 2025.04    |     | ⏳ 待读 |
| 147  | [Adversarial Locomotion and Motion Imitation for Humanoid Policy Learning](https://arxiv.org/abs/2504.14305)                                                     | 2025.04    |     | ⏳ 待读 |
| 589  | [Embodied Chain of Action Reasoning with Multi-Modal Foundation Model for Humanoid Loco-manipulation](https://arxiv.org/abs/2504.09532)                          | 2025.04    |     | ⏳ 待读 |
| 148  | [Being-0: A Humanoid Robotic Agent with Vision-Language Models and Modular Skills](https://arxiv.org/abs/2503.12533)                                             | 2025.03    |     | ⏳ 待读 |
| 149  | [Trinity: A Modular Humanoid Robot AI System](https://arxiv.org/abs/2503.08338)                                                                                  | 2025.03    |     | ⏳ 待读 |
| 150  | [BEHAVIOR Robot Suite: Streamlining Real-World Whole-Body Manipulation for Everyday Household Activities](https://arxiv.org/abs/2503.05652)                      | 2025.03    |     | ⏳ 待读 |
| 151  | [Whole-Body Model-Predictive Control of Legged Robots with MuJoCo](https://arxiv.org/abs/2503.04613)                                                             | 2025.03    |     | ⏳ 待读 |
| 152  | [HiFAR: Multi-Stage Curriculum Learning for High-Dynamics Humanoid Fall Recovery](https://arxiv.org/abs/2502.20061)                                              | 2025.02    |     | ⏳ 待读 |
| 153  | [HOMIE: Humanoid Loco-Manipulation with Isomorphic Exoskeleton Cockpit](https://arxiv.org/abs/2502.13013)                                                        | 2025.02    |     | ⏳ 待读 |
| 154  | [Learning Getting-Up Policies for Real-World Humanoid Robots](https://arxiv.org/abs/2502.12152)                                                                  | 2025.02    |     | ⏳ 待读 |
| 155  | [Learning Humanoid Standing-up Control across Diverse Postures](https://arxiv.org/abs/2502.08378)                                                                | 2025.02    |     | ⏳ 待读 |
| 156  | [HugWBC: A Unified and General Humanoid Whole-Body Controller](https://arxiv.org/abs/2502.03206)                                                                 | 2025.02    |     | ⏳ 待读 |
| 157  | [SPARK: A Toolbox for Safe Humanoid Autonomy and Teleoperation](https://arxiv.org/abs/2502.03132)                                                                | 2025.02    |     | ⏳ 待读 |
| 158  | [Embrace Collisions: Humanoid Shadowing for Deployable Contact-Agnostics Motions](https://arxiv.org/abs/2502.01465)                                              | 2025.02    |     | ⏳ 待读 |
| 159  | [Human-Humanoid Robots Cross-Embodiment Behavior-Skill Transfer Using Decomposed Adversarial Learning from Demonstration](https://arxiv.org/abs/2412.15166)      | 2024.12    |     | ⏳ 待读 |
| 160  | [Learning from Massive Human Videos for Universal Humanoid Pose Control](https://arxiv.org/abs/2412.14172)                                                       | 2024.12    |     | ⏳ 待读 |
| 161  | [ExBody2: Advanced Expressive Humanoid Whole-Body Control](https://arxiv.org/abs/2412.13196)                                                                     | 2024.12    |     | ⏳ 待读 |
| 162  | [Mobile-TeleVision: Predictive Motion Priors for Humanoid Whole-Body Control](https://arxiv.org/abs/2412.07773)                                                  | 2024.12    |     | ⏳ 待读 |
| 163  | [A Behavior Architecture for Fast Humanoid Robot Door Traversals](https://arxiv.org/abs/2411.03532)                                                              | 2024.11    |     | ⏳ 待读 |
| 164  | [EMOTION: Expressive Motion Sequence Generation for Humanoid Robots with In-Context Learning](https://arxiv.org/abs/2410.23234)                                  | 2024.10    |     | ⏳ 待读 |
| 165  | [HOVER: Versatile Neural Whole-Body Controller for Humanoid Robots](https://arxiv.org/abs/2410.21229)                                                            | 2024.10    |     | ⏳ 待读 |
| 166  | [Harmon: Whole-Body Motion Generation of Humanoid Robots from Language Descriptions](https://arxiv.org/abs/2410.12773)                                           | 2024.10    |     | ⏳ 待读 |
| 167  | [Whole-Body Dynamic Throwing with Legged Manipulators](https://arxiv.org/abs/2410.05681)                                                                         | 2024.10    |     | ⏳ 待读 |
| 168  | [Opt2Skill: Imitating Dynamically-feasible Whole-Body Trajectories for Versatile Humanoid Loco-Manipulation](https://arxiv.org/abs/2409.20514)                   | 2024.09    |     | ⏳ 待读 |
| 169  | [HYPERmotion: Learning Hybrid Behavior Planning for Autonomous Loco-manipulation](https://arxiv.org/abs/2406.14655v1)                                            | 2024.06    |     | ⏳ 待读 |
| 170  | [HumanPlus: Humanoid Shadowing and Imitation from Humans](https://arxiv.org/abs/2406.10454)                                                                      | 2024.06    |     | ⏳ 待读 |
| 171  | [OmniH2O: Universal and Dexterous Human-to-Humanoid Whole-Body Teleoperation and Learning](https://arxiv.org/abs/2406.08858)                                     | 2024.06    |     | ⏳ 待读 |
| 172  | [WoCoCo: Learning Whole-Body Humanoid Control with Sequential Contacts](https://arxiv.org/abs/2406.06005)                                                        | 2024.06    |     | ⏳ 待读 |
| 173  | [Learning Human-to-Humanoid Real-Time Whole-Body Teleoperation](https://arxiv.org/abs/2403.04436)                                                                | 2024.03    |     | ⏳ 待读 |
| 174  | [Expressive Whole-Body Control for Humanoid Robots](https://arxiv.org/abs/2402.16796)                                                                            | 2024.02    |     | ⏳ 待读 |
| 175  | [Sim-to-Real Learning for Humanoid Box Loco-Manipulation](https://arxiv.org/abs/2310.03191)                                                                      | 2023.10    |     | ⏳ 待读 |
| 176  | WholeBodyVLA: Towards Unified Latent VLA for Whole-body Loco-manipulation Control                                                                                | 2025.12    |     | ⏳ 待读 |
| 177  | SPIDER: Scalable Physics-Informed DExterous Retargeting                                                                                                          | 2025.11    |     | ⏳ 待读 |
| 178  | AdaMimic: Towards Adaptable Humanoid Control via Adaptive Motion Tracking                                                                                        | 2025.10    |     | ⏳ 待读 |
| 179  | General Motion Tracking for Humanoid Whole-Body Control                                                                                                          | 2025.06    |     | ⏳ 待读 |
| 180  | CLONE: Holistic Closed-Loop Whole-Body Teleoperation for Long-Horizon Humanoid Control                                                                           | 2025.06    |     | ⏳ 待读 |
| 181  | [ASAP: Aligning Simulation and Real-World Physics for Learning Agile Humanoid Whole-Body Skills](https://arxiv.org/abs/2502.01143) ✅ [笔记](03_High_Impact_Selection/ASAP_Aligning_Simulation_and_Real-World_Physics_for_Agile_Humanoid_Skills/ASAP_Aligning_Simulation_and_Real-World_Physics_for_Agile_Humanoid_Skills.md) | 2025.02    |     | ✅ 已总结 |
| 182  | VMP: Versatile Motion Priors for Robustly Tracking Motion on Physical Characters                                                                                 | 2024.08    |     | ⏳ 待读 |
| 545  | [Learning Multi-Modal Whole-Body Control for Real-World Humanoid Robots](https://arxiv.org/abs/2408.07295) | 2024.08    |     | ⏳ 待读 |
| 183  | Robot Motion Diffusion Model: Motion Generation for Robotic Characters                                                                                           | 2024.07    |     | ⏳ 待读 |
| 184  | [website],Embodied Chain of Action Reasoning with Multi-Modal Foundation Model for Humanoid Loco-manipulation                                                    | 2025.04    |     | ⏳ 待读 |
| 185  | [Heracles: Bridging Precise Tracking and Generative Synthesis for General Humanoid Control](https://arxiv.org/abs/2603.27756) | 2026.03 |  | ⏳ 待读 |
| 186  | [SafeFlow: Real-Time Text-Driven Humanoid Whole-Body Control via Physics-Guided Rectified Flow and Selective Safety Gating](https://arxiv.org/abs/2603.23983) | 2026.03 |  | ⏳ 待读 |
| 532  | [ReActor: Reinforcement Learning for Physics-Aware Motion Retargeting](https://arxiv.org/abs/2605.06593) ✅ [笔记](02_Motion_Retargeting/ReActor__Reinforcement_Learning_for_Physics-Aware_Motion_Retargeting/ReActor__Reinforcement_Learning_for_Physics-Aware_Motion_Retargeting.md) | 2026.05 | 2026-09-18 | ✅ 已总结 |
| 533  | [SUGAR: A Scalable Human-Video-Driven Generalizable Humanoid Loco-Manipulation Learning Framework](https://arxiv.org/abs/2605.20373) | 2026.05 | 🌟 | ⏳ 待读 |
| 534  | [SplitAdapter: Load-Aware Humanoid Loco-Manipulation via Factorized Adaptation](https://arxiv.org/abs/2606.03297) ✅ [笔记](04_Loco-Manipulation_and_WBC/SplitAdapter__Load-Aware_Humanoid_Loco-Manipulation_via_Factorized_Adaptation/SplitAdapter__Load-Aware_Humanoid_Loco-Manipulation_via_Factorized_Adaptation.md) | 2026.06 | 2026-06-14 | ✅ 已总结 |
| 575  | [GigaBrain-WBC-0.5: A Behavior World Model for Robust Whole-Body Control with Environment Interaction](https://arxiv.org/abs/2608.18234) ✅ [笔记](04_Loco-Manipulation_and_WBC/GigaBrain-WBC-0.5__A_Behavior_World_Model_for_Robust_Whole-Body_Control/GigaBrain-WBC-0.5__A_Behavior_World_Model_for_Robust_Whole-Body_Control.md) | 2026-08-18 |  | ✅ 已总结 |


### Locomotion（220篇）


| #   | 论文                                                                                                                                                              | 日期      | 🌟  | 状态   |
| --- | --------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------- | --- | ---- |
| 1548  | [Learning Multi-Style and Terrain-Aware Humanoid Locomotion via Adaptive Imitated Motion Primitives](https://arxiv.org/abs/2612.39146) | 2026.12 |   | ⏳ 待读 |
| 1473  | [MA-BPTT: Scaling Multi-Agent Reinforcement Learning with Differentiable World Models](https://arxiv.org/abs/2612.29267) ✅ [笔记](05_Locomotion/MA-BPTT__Scaling_Multi-Agent_Reinforcement_Learning/MA-BPTT__Scaling_Multi-Agent_Reinforcement_Learning.md) | 2026.12 |   | ✅ 已总结 |
| 1474  | [Learning Motion Priors for Robust Human-Like Path-Conditioned Humanoid Whole-Body Control](https://arxiv.org/abs/2612.24638) | 2026.12 |   | ⏳ 待读 |
| 1475  | [Learning to Walk from CAD: PPO-Based Locomotion Control for the PaiByTwo Biped](https://arxiv.org/abs/2612.23809) | 2026.12 |   | ⏳ 待读 |
| 1476  | [3D Value Maps from Human Demonstrations for Learning Scene-Aware Humanoid Locomotion](https://arxiv.org/abs/2612.19342) | 2026.12 |   | ⏳ 待读 |
| 1477  | [Reinforcement Learning of Reduced-Order Models for Frontal-Plane Stability of Bipedal Systems](https://arxiv.org/abs/2612.18815) | 2026.12 |   | ⏳ 待读 |
| 1478  | [Learning Natural Humanoid Locomotion across Morphologies: From Whole-Body Walking to Perceptive Stair Traversal](https://arxiv.org/abs/2612.11355) | 2026.12 |   | ⏳ 待读 |
| 1479  | [C3-LoRM: Unified Multi-Skill Locomotion Control for Wheel-Legged Robots via Contrastive Command-Conditioned Low-Rank Modulation](https://arxiv.org/abs/2612.11178) | 2026.12 |   | ⏳ 待读 |
| 1423  | [BriLL: Bridging the Perception Gap in LiDAR Height Maps for Humanoid Locomotion](https://arxiv.org/abs/2612.16671) | 2026.12 |   | ⏳ 待读 |
| 1424  | [From a Rider's Manual to Riding Like a Pro: Skill-Retaining Reinforcement Learning for a Humanoid on a Self-Balancing Wheel](https://arxiv.org/abs/2612.14151) | 2026.12 |   | ⏳ 待读 |
| 1425  | [Beyond Motion Priors: Adversarial Force Priors for Generalizable Humanoid Parkour](https://arxiv.org/abs/2612.07133) | 2026.12 |   | ⏳ 待读 |
| 1359  | [StyleWarp: Phase-Aligned Gait Models for Stylized, Velocity-Controllable Robot Locomotion](https://arxiv.org/abs/2612.06111) ✅ [笔记](05_Locomotion/StyleWarp__Phase-Aligned_Gait_Models_for_Stylized_Velocity-Controllable_Robot_Locomotion/StyleWarp__Phase-Aligned_Gait_Models_for_Stylized_Velocity-Controllable_Robot_Locomotion.md) | 2026.12 |   | ✅ 已总结 |
| 1360  | [AEGIS: Almost Surely Safe Offline Reinforcement Learning](https://arxiv.org/abs/2612.04716) | 2026.12 |   | ⏳ 待读 |
| 1361  | [BOLT: Behavior Mode Learning Without Retraining Controllers for Heterogeneous Robots in Highly Unstructured Environments](https://arxiv.org/abs/2612.03153) | 2026.12 |   | ⏳ 待读 |
| 1362  | [Persistent Belief Filtering for Proprioceptive Humanoid Locomotion over Structured Terrain](https://arxiv.org/abs/2612.02168) | 2026.12 |   | ⏳ 待读 |
| 1363  | [SOLE Searching: Simulated Foot Drops for Perceptive Humanoid Locomotion](https://arxiv.org/abs/2612.01397) | 2026.12 |   | ⏳ 待读 |
| 1364  | [Terrain-Grounded Imagination: A Recipe for Training Perceptive Legged Locomotion through a World Model](https://arxiv.org/abs/2611.41771) | 2026.11 |   | ⏳ 待读 |
| 1365  | [FlowStride: Few-Step Flow Matching Policies for Distilling Multi-Gait Humanoid Locomotion](https://arxiv.org/abs/2611.41600) | 2026.11 |   | ⏳ 待读 |
| 1366  | [TRAIL: Expert-Aligned and Terrain-Robust Imitation Learning for Humanoid Robots](https://arxiv.org/abs/2611.40277) | 2026.11 |   | ⏳ 待读 |
| 1367  | [AnSER: Learning Ankle and Stepping Exploitation for Robust Humanoid Control based on Reduced-Order Representations](https://arxiv.org/abs/2611.38331) | 2026.11 |   | ⏳ 待读 |
| 1368  | [Perceptive SONIC: Terrain-Aware Residual Adaptation of a Frozen Behavior Foundation Model](https://arxiv.org/abs/2611.35752) | 2026.11 |   | ⏳ 待读 |
| 1303  | [Riding the Wave: Sim-to-Real Humanoid Control on Elastic Terrain](https://arxiv.org/abs/2611.34569) ✅ [笔记](05_Locomotion/RIPPLE/RIPPLE.md) | 2026.11 |   | ✅ 已总结 |
| 1304  | [An Adversarial Multi-Agent Pursuit Game for Locomotor Agility Pretraining](https://arxiv.org/abs/2611.33407) | 2026.11 |   | ⏳ 待读 |
| 1261  | [Controlling the Humanoid Robot H1-2 With a Simulated Biologically Plausible Network](https://arxiv.org/abs/2611.26074) | 2026.11 | 🌟 | ⏳ 待读 |
| 1262  | [Reference-Free Humanoid Skateboarding via Termination-Shaped Reinforcement Learning](https://arxiv.org/abs/2611.26054) | 2026.11 |  | ⏳ 待读 |
| 1263  | [ReLoco: Unified Humanoid Locomotion and Fall Recovery via Behavior-Conditioned Motion Priors](https://arxiv.org/abs/2611.23916) | 2026.11 |  | ⏳ 待读 |
| 1264  | [Autonomous Track Racing with a Commercially Available Humanoid: System Design and Real-World Deployment](https://arxiv.org/abs/2611.22445) | 2026.11 |  | ⏳ 待读 |
| 1265  | [Driving the Style: Velocity-Conditioned Whole-Body Control from Motion Demonstrations](https://arxiv.org/abs/2611.20888) | 2026.11 |  | ⏳ 待读 |
| 1266  | [Reusing Locomotion Training Recipes Across Humanoids via Body-Aligned Virtual Joints](https://arxiv.org/abs/2611.18003) | 2026.11 |  | ⏳ 待读 |
| 1267  | [Chunk-wise Model-based Policy Optimization](https://arxiv.org/abs/2610.14564) | 2026.10 |  | ⏳ 待读 |
| 1268  | [PRISM: Polynomial Representations for Interaction-Structured Motor Control](https://arxiv.org/abs/2607.23473) | 2026.07 |  | ⏳ 待读 |
| 1224  | [MotionSkill: From Bipedal Motion Video to Control across Embodiments](https://arxiv.org/abs/2611.16346) ✅ [笔记](05_Locomotion/MotionSkill__From_Bipedal_Motion_Video_to_Control_across_Embodiments/MotionSkill__From_Bipedal_Motion_Video_to_Control_across_Embodiments.md) | 2026.11 |  | ✅ 已总结 |
| 1225  | [ReACT: Reflection-Consistent Modulation and Cross-Load Consistency for Humanoid Velocity Tracking Under Asymmetric Loads](https://arxiv.org/abs/2611.13929) | 2026.11 |  | ⏳ 待读 |
| 1226  | [STRIDE: Learning Humanoid Locomotion in Minutes with Acceleration-Based Rewards](https://arxiv.org/abs/2611.08857) | 2026.11 |  | ⏳ 待读 |
| 1198  | [STEP: Spatiotemporal Training with Explicit Prediction for Perceptive Humanoid Locomotion](https://arxiv.org/abs/2611.08097) ✅ [笔记](05_Locomotion/STEP__Spatiotemporal_Training_with_Explicit_Prediction_for_Perceptive_Humanoid_Locomotion/STEP__Spatiotemporal_Training_with_Explicit_Prediction_for_Perceptive_Humanoid_Locomotion.md) | 2026.11 |  | ✅ 已总结 |
| 1199  | [Terrain-Indexed Motion Priors and Geometric Support for Extreme Humanoid Parkour](https://arxiv.org/abs/2611.08056) | 2026.11 |  | ⏳ 待读 |
| 1200  | [ROOF: Learning Humanoid Fall Recovery under Overhead Constraints](https://arxiv.org/abs/2610.42097) | 2026.10 |  | ⏳ 待读 |
| 1185  | [FORGE: Feasible Online Reduced-Order Reference Generation and Whole-Body Execution for Agile Humanoid Locomotion](https://arxiv.org/abs/2610.37974) | 2026.10 |  | ⏳ 待读 |
| 1186  | [HC2Robot: Hyper-Connection Transformers with Predicted Foresight for Multi-Terrain Humanoid Parkour](https://arxiv.org/abs/2610.36825) | 2026.10 |  | ⏳ 待读 |
| 1201  | [REACH: An RL-based Hierarchical Humanoid Crawling Framework for Adaptable Confined Space Traversal](https://arxiv.org/abs/2610.36546) | 2026.10 | 🌟 | ⏳ 待读 |
| 1187  | [Active Reachability Learning for Humanoid Recoverability Monitoring](https://arxiv.org/abs/2610.33317) | 2026.10 |  | ⏳ 待读 |
| 1151  | [Humanoid Mobility via Attention-based Contacts](https://arxiv.org/abs/2610.31608) ✅ [笔记](05_Locomotion/Humanoid_Mobility_via_Attention-based_Contacts/Humanoid_Mobility_via_Attention-based_Contacts.md) | 2026.10 |  | ✅ 已总结 |
| 1152  | [MPBRS: Multi-Potential-Based Reward Shaping for Unified Reward Configuration in Humanoid Locomotion](https://arxiv.org/abs/2610.30334) | 2026.10 |  | ⏳ 待读 |
| 1153  | [Do Earth-Trained Humanoid Controllers Walk on the Moon? Gravity, Terrain, and Soil Transfer](https://arxiv.org/abs/2610.30080) | 2026.10 |  | ⏳ 待读 |
| 1154  | [Test-Time Motion Steering for Perceptive Humanoid Fall Recovery](https://arxiv.org/abs/2610.30061) | 2026.10 |  | ⏳ 待读 |
| 1155  | [Watch Your Step: Anticipated Perception for Humanoid Locomotion](https://arxiv.org/abs/2610.29612) | 2026.10 |  | ⏳ 待读 |
| 1156  | [Validation of Human Motor Development Scales with Humanoid Robots](https://arxiv.org/abs/2610.25701) | 2026.10 |  | ⏳ 待读 |
| 1125  | [Push the Limit: Learning High-Speed Sprinting and Aggressive Cornering on a Full-Scale Humanoid](https://arxiv.org/abs/2610.14840) ✅ [笔记](05_Locomotion/Push_the_Limit__High-Speed_Sprinting_and_Aggressive_Cornering_on_a_Full-Scale_Humanoid/Push_the_Limit__High-Speed_Sprinting_and_Aggressive_Cornering_on_a_Full-Scale_Humanoid.md) | 2026.10 |  | ✅ 已总结 |
| 762  | [DAMP: Humanoid Locomotion via Denoised Belief Learning and Adversarial Motion Priors](https://arxiv.org/abs/2610.11505) | 2026.10 |  | ⏳ 待读 |
| 763  | [HuMBLE: Human Motion-Driven Behavior Learning for Embodied Locomotion](https://arxiv.org/abs/2610.10489) | 2026.10 |  | ⏳ 待读 |
| 764  | [QF3: Fast Flow RL with Filtered Q-Gradients](https://arxiv.org/abs/2610.08789) | 2026.10 |  | ⏳ 待读 |
| 765  | [Reactive Humanoid Multi-Contact Using Learned Stability Models](https://arxiv.org/abs/2610.00823) | 2026.10 |  | ⏳ 待读 |
| 766  | [Passive-Dynamic-Walking-Inspired Dynamics Guidance for Energy-Efficient Humanoid Locomotion](https://arxiv.org/abs/2609.35935) | 2026.09 |  | ⏳ 待读 |
| 767  | [Model-Informed Safe Reinforcement Learning for Bipedal Locomotion via Step-to-Step Prediction](https://arxiv.org/abs/2609.34486) | 2026.09 |  | ⏳ 待读 |
| 768  | [Generate, Track, Improve: Perceptive Multi-Skill Humanoid Locomotion with RL-Fine-Tuned Motion Generators](https://arxiv.org/abs/2609.31577) | 2026.09 |  | ⏳ 待读 |
| 769  | [Echo in the Steps: Learning Perceptive Humanoid Parkour with Gated Memory](https://arxiv.org/abs/2609.28960) | 2026.09 |  | ⏳ 待读 |
| 770  | [TactileStep: Sole Tactile Learning for Regulating Foot-Terrain Interaction in Humanoid Locomotion](https://arxiv.org/abs/2609.28959) | 2026.09 |  | ⏳ 待读 |
| 771  | [Learning Expressive Humanoid Locomotion from Monocular Runway Videos for Robot Fashion Shows](https://arxiv.org/abs/2609.27003) | 2026.09 |  | ⏳ 待读 |
| 772  | [Humanoid Locomotion with a Fly-Inspired Recurrent Controller](https://arxiv.org/abs/2609.27001) | 2026.09 |  | ⏳ 待读 |
| 773  | [Smoothness as a Constraint for Stable Humanoid Locomotion](https://arxiv.org/abs/2609.24552) | 2026.09 |  | ⏳ 待读 |
| 774  | [UniPoint: Unified Point-Level Sensor Fusion for Humanoid Locomotion Across Challenging Terrains](https://arxiv.org/abs/2609.23666) | 2026.09 |  | ⏳ 待读 |
| 775  | [FootQuery: Future-Touchdown-Guided Retrieval from Depth History for Perceptive Humanoid Locomotion](https://arxiv.org/abs/2609.21447) | 2026.09 |  | ⏳ 待读 |
| 776  | [Learning Scene-Aware Humanoid Locomotion through 3D Clutter from Immersive Human Demonstrations](https://arxiv.org/abs/2609.21107) | 2026.09 |  | ⏳ 待读 |
| 777  | [Learning Slope-Adaptive Whole-Body Locomotion for Humanoid Robots in Roofing Construction](https://arxiv.org/abs/2609.20558) | 2026.09 |  | ⏳ 待读 |
| 778  | [Loco-Loco-RL: Low-Cost Terrain Mapping for Humanoid Locomotion with Reinforcement Learning](https://arxiv.org/abs/2609.19041) | 2026.09 |  | ⏳ 待读 |
| 779  | [PASSAGE: Scaling Scene-Aligned Motion Learning for Perceptive Humanoid Traversal in Cluttered Environments](https://arxiv.org/abs/2609.18732) | 2026.09 |  | ⏳ 待读 |
| 780  | [Flow-Matched Motion Priors: Online Optimal-Transport Rewards for Imitation Learning](https://arxiv.org/abs/2609.15631) | 2026.09 |  | ⏳ 待读 |
| 781  | [EMoG: Emotion-Modulated Gait Generation for Expressive Humanoid Locomotion](https://arxiv.org/abs/2609.14432) | 2026.09 |  | ⏳ 待读 |
| 782  | [DWMP: Leveraging Dual World Models for Humanoid Obstacle Traversal](https://arxiv.org/abs/2609.12347) | 2026.09 |  | ⏳ 待读 |
| 783  | [CAP: Continuously Adaptive Perception-Blind Humanoid Locomotion via Learned Denoising](https://arxiv.org/abs/2609.11553) | 2026.09 |  | ⏳ 待读 |
| 784  | [GM-Loco: Terrain-Adaptive Humanoid Locomotion on Granular Media](https://arxiv.org/abs/2609.10286) | 2026.09 |  | ⏳ 待读 |
| 785  | [SwingBot: Learning Whole-Body Brachiation for Humanoid Robots](https://arxiv.org/abs/2609.10283) | 2026.09 |  | ⏳ 待读 |
| 786  | [RoboDreamer: Anticipatory Humanoid Locomotion with Predictive State-Space Models](https://arxiv.org/abs/2609.07096) | 2026.09 |  | ⏳ 待读 |
| 787  | [World-Model-Augmented Visual Locomotion for Humanoids on Foothold-Constrained Terrain](https://arxiv.org/abs/2609.02542) | 2026.09 |  | ⏳ 待读 |
| 788  | [Humanoid Safe Stop via Learned Stoppability Value](https://arxiv.org/abs/2609.02358) | 2026.09 |  | ⏳ 待读 |
| 789  | [Learning Agile Perceptive Traversal of Sparse 3D Structures for Humanoids](https://arxiv.org/abs/2608.29769) | 2026.08 |  | ⏳ 待读 |
| 790  | [Stay Seated: Learning Omnidirectional Humanoid Locomotion on a Passive Mobile Chair with Casters](https://arxiv.org/abs/2608.28090) | 2026.08 |  | ⏳ 待读 |
| 791  | [SOLO: Stable Omni-terrain Long-Horizon Perceptive Humanoid Locomotion](https://arxiv.org/abs/2608.26583) | 2026.08 |  | ⏳ 待读 |
| 792  | [Closing the Loop on the Poppy Humanoid: Bipedal Locomotion with Linear-Quadratic Control and Learned Cost Functions](https://arxiv.org/abs/2608.26505) | 2026.08 |  | ⏳ 待读 |
| 793  | [Demonstration-Guided Humanoid Stand-Up on an Emulated Deformable Surface](https://arxiv.org/abs/2608.20852) | 2026.08 |  | ⏳ 待读 |
| 794  | [Natural Sit-to-Stand Motion Synthesis For Humanoids via Guided Assistance Curricula and Staged Rewards](https://arxiv.org/abs/2608.20823) | 2026.08 |  | ⏳ 待读 |
| 795  | [MILD: Tractable Terrain Modeling for Learning Improved Bipedal Locomotion on Deformable Surfaces](https://arxiv.org/abs/2608.19955) | 2026.08 |  | ⏳ 待读 |
| 796  | [Whole-Body Planning for Humanoids Navigating Confined Spaces via Self-Collision Avoidance References](https://arxiv.org/abs/2608.10220) | 2026.08 |  | ⏳ 待读 |
| 797  | [Light-Loco-Parkour: Versatile Perceptive Whole-Body Locomotion via Multi-Skill Distillation](https://arxiv.org/abs/2608.02653) | 2026.08 |  | ⏳ 待读 |
| 798  | [P3: Probabilistic Policy Propagation for Stable VAE-Based Robot Learning](https://arxiv.org/abs/2607.25541) | 2026.07 | 🌟 | ⏳ 待读 |
| 799  | [Learning Reusable Hybrid Motion Priors for Humanoid Locomotion from Motion Imitation](https://arxiv.org/abs/2607.24083) | 2026.07 |  | ⏳ 待读 |
| 800  | [Koopman DCM: Unstable Eigenfunctions as Data-driven Representations for Legged Balancing](https://arxiv.org/abs/2607.18760) | 2026.07 |  | ⏳ 待读 |
| 801  | [GaitSpan: Growing Humanoid Locomotion from Walking to Running](https://arxiv.org/abs/2607.12114) | 2026.07 |  | ⏳ 待读 |
| 802  | [Learning Roller-Skating Motions of Humanoid Robots Based on Adversarial Motion Priors](https://arxiv.org/abs/2607.10815) | 2026.07 |  | ⏳ 待读 |
| 803  | [ADP: Adversarial Dynamics Priors for Physically Grounded Humanoid Locomotion](https://arxiv.org/abs/2607.03454) | 2026.07 |  | ⏳ 待读 |
| 804  | [Reinforcement Learning-Based Control for an Inline Skating Humanoid Robot](https://arxiv.org/abs/2606.31807) | 2026.06 |  | ⏳ 待读 |
| 805  | [FastDSAC: Enhancing Policy Plasticity via Constrained Exploration for Scalable Humanoid Locomotion](https://arxiv.org/abs/2606.31691) | 2026.06 | 🌟 | ⏳ 待读 |
| 806  | [Booster Lab: A Data-Centric Pipeline for Learning Deployable Humanoid Locomotion Policies](https://arxiv.org/abs/2606.27813) | 2026.06 |  | ⏳ 待读 |
| 807  | [Comparative Study on Agility, Efficiency, and Impact Absorption of Bipedal Robots with Active Toes](https://arxiv.org/abs/2606.19699) | 2026.06 |  | ⏳ 待读 |
| 808  | [ADAPT: Analytical Disturbance-Aware Policy Training for Humanoid Locomotion](https://arxiv.org/abs/2606.16542) | 2026.06 |  | ⏳ 待读 |
| 809  | [MARCH: Model-Assisted Reinforcement Learning for the Perceptive Control of Humanoids over Sparse Footholds](https://arxiv.org/abs/2606.10288) | 2026.06 |  | ⏳ 待读 |
| 810  | [UniReLo: Learning a Unified Humanoid Policy from Fall Recovery to Locomotion across Diverse Terrains](https://arxiv.org/abs/2606.08922) | 2026.06 |  | ⏳ 待读 |
| 811  | [Mind Your Steps: A General Learning Framework for Accurate Humanoid Foothold Tracking](https://arxiv.org/abs/2606.08253) | 2026.06 |  | ⏳ 待读 |
| 812  | [Predictive Style Matching: Natural and Robust Humanoid Locomotion](https://arxiv.org/abs/2606.07083) | 2026.06 |  | ⏳ 待读 |
| 813  | [T-GMP: Terrain-conditioned Generative Motion Priors for Versatile and Natural Humanoid Locomotion](https://arxiv.org/abs/2606.06944) | 2026.06 |  | ⏳ 待读 |
| 814  | [TAGA: Terrain-aware Active Gaze Learning for Generalizable Agile Humanoid Locomotion](https://arxiv.org/abs/2606.05880) | 2026.06 |  | ⏳ 待读 |
| 815  | [CoRe-MoE: Contrastive Reweighted Mixture of Experts for Multi-Terrain Humanoid Locomotion with Gait Adaptation](https://arxiv.org/abs/2606.04718) | 2026.06 |  | ⏳ 待读 |
| 816  | [Global-Local Attention Decomposition for Terrain Encoding in Humanoid Perceptive Locomotion](https://arxiv.org/abs/2606.00637) | 2026.06 |  | ⏳ 待读 |
| 817  | [SSR: Scaling Surefooted and Symmetric Humanoid Traversal to the Open World](https://arxiv.org/abs/2605.30770) | 2026.05 |  | ⏳ 待读 |
| 818  | [SPRINT: Efficient Spectral Priors for Humanoid Athletic Sprints](https://arxiv.org/abs/2605.28549) | 2026.05 |  | ⏳ 待读 |
| 819  | [ParkourFormer: Integrating Predictive Supervision and Sequence Modeling into Parkour Locomotion](https://arxiv.org/abs/2605.25782) | 2026.05 |  | ⏳ 待读 |
| 820  | [MuGen: Multi-Skill Generative Locomotion Controller for Humanoid Robots](https://arxiv.org/abs/2605.24592) | 2026.05 |  | ⏳ 待读 |
| 821  | [Unified Walking, Running, and Recovery for Humanoids via State-Dependent Adversarial Motion Priors](https://arxiv.org/abs/2605.18611) | 2026.05 |  | ⏳ 待读 |
| 822  | [Terrain Consistent Reference-Guided RL for Humanoid Navigation Autonomy](https://arxiv.org/abs/2605.15517) | 2026.05 |  | ⏳ 待读 |
| 823  | [Explicit Stair Geometry Conditioning for Robust Humanoid Locomotion](https://arxiv.org/abs/2605.09944) | 2026.05 |  | ⏳ 待读 |
| 824  | [Stability of Control Lyapunov Function Guided Reinforcement Learning](https://arxiv.org/abs/2605.01978) | 2026.05 |  | ⏳ 待读 |
| 825  | [asRoBallet: Closing the Sim2Real Gap via Friction-Aware Reinforcement Learning for Underactuated Spherical Dynamics](https://arxiv.org/abs/2604.24916) | 2026.04 |  | ⏳ 待读 |
| 826  | [QuietWalk: Physics-Informed Reinforcement Learning for Ground Reaction Force-Aware Humanoid Locomotion Under Diverse Footwear](https://arxiv.org/abs/2604.23702) | 2026.04 |  | ⏳ 待读 |
| 827  | [RecoverFormer: End-to-End Contact-Aware Recovery for Humanoid Robots](https://arxiv.org/abs/2604.22911) | 2026.04 |  | ⏳ 待读 |
| 828  | [Reinforcement Learning Enabled Adaptive Multi-Task Control for Bipedal Soccer Robots](https://arxiv.org/abs/2604.19104) | 2026.04 |  | ⏳ 待读 |
| 829  | [Multi-Gait Learning for Humanoid Robots Using Reinforcement Learning with Selective Adversarial Motion Prior](https://arxiv.org/abs/2604.19102) | 2026.04 |  | ⏳ 待读 |
| 830  | [Learning Whole-Body Humanoid Locomotion via Motion Generation and Motion Tracking](https://arxiv.org/abs/2604.17335) | 2026.04 |  | ⏳ 待读 |
| 831  | [Model-Based Reinforcement Learning Exploits Passive Body Dynamics for High-Performance Biped Robot Locomotion](https://arxiv.org/abs/2604.14565) | 2026.04 |  | ⏳ 待读 |
| 832  | [CReF: Cross-modal and Recurrent Fusion for Depth-conditioned Humanoid Locomotion](https://arxiv.org/abs/2603.29452) | 2026.03 |  | ⏳ 待读 |
| 833  | [Cost-Matching Model Predictive Control for Efficient Reinforcement Learning in Humanoid Locomotion](https://arxiv.org/abs/2603.28243) | 2026.03 |  | ⏳ 待读 |
| 834  | [Chasing Autonomy: Dynamic Retargeting and Control Guided RL for Performant and Controllable Humanoid Running](https://arxiv.org/abs/2603.25902) | 2026.03 |  | ⏳ 待读 |
| 835  | [PCHC: Enabling Preference Conditioned Humanoid Control via Multi-Objective Reinforcement Learning](https://arxiv.org/abs/2603.24047) | 2026.03 |  | ⏳ 待读 |
| 836  | [Learning Safe-Stoppability Monitors for Humanoid Robots](https://arxiv.org/abs/2603.22703) | 2026.03 |  | ⏳ 待读 |
| 837  | [Evaluating Factor-Wise Auxiliary Dynamics Supervision for Latent Structure and Robustness in Simulated Humanoid Locomotion](https://arxiv.org/abs/2603.21268) | 2026.03 |  | ⏳ 待读 |
| 838  | [PRIOR: Perceptive Learning for Humanoid Locomotion with Reference Gait Priors](https://arxiv.org/abs/2603.18979) | 2026.03 |  | ⏳ 待读 |
| 839  | [ADAPT: Adaptive Dual-projection Architecture for Perceptive Traversal](https://arxiv.org/abs/2603.16328) | 2026.03 |  | ⏳ 待读 |
| 840  | [Task-Specified Compliance Bounds for Humanoids via Lipschitz-Constrained Policies](https://arxiv.org/abs/2603.16180) | 2026.03 |  | ⏳ 待读 |
| 841  | [Load-Aware Locomotion Control for Humanoid Robots in Industrial Transportation Tasks](https://arxiv.org/abs/2603.14308) | 2026.03 |  | ⏳ 待读 |
| 842  | [SCDP: Learning Humanoid Locomotion from Partial Observations via Mixed-Observation Distillation](https://arxiv.org/abs/2603.09574) | 2026.03 |  | ⏳ 待读 |
| 843  | [Omnidirectional Humanoid Locomotion on Stairs via Unsafe Stepping Penalty and Sparse LiDAR Elevation Mapping](https://arxiv.org/abs/2603.07928) | 2026.03 |  | ⏳ 待读 |
| 1188  | [GeoLoco: Leveraging 3D Geometric Priors from Visual Foundation Model for Robust RGB-Only Humanoid Locomotion](https://arxiv.org/abs/2603.07624) | 2026.03 |  | ⏳ 待读 |
| 844  | [Learning From Failures: Efficient Reinforcement Learning Control with Episodic Memory](https://arxiv.org/abs/2603.07110) | 2026.03 |  | ⏳ 待读 |
| 845  | [Moving Through Clutter: Scaling Data Collection and Benchmarking for 3D Scene-Aware Humanoid Locomotion via Virtual Reality](https://arxiv.org/abs/2603.05993) | 2026.03 |  | ⏳ 待读 |
| 846  | [X-Loco: Towards Generalist Humanoid Locomotion Control via Synergetic Policy Distillation](https://arxiv.org/abs/2603.03733) | 2026.03 |  | ⏳ 待读 |
| 847  | [CMoE: Contrastive Mixture of Experts for Motion Control and Terrain Adaptation of Humanoid Robots](https://arxiv.org/abs/2603.03067) | 2026.03 |  | ⏳ 待读 |
| 848  | [PMG: Parameterized Motion Generator for Human-like Locomotion Control](https://arxiv.org/abs/2602.12656) | 2026.02 |  | ⏳ 待读 |
| 849  | [TOLEBI: Learning Fault-Tolerant Bipedal Locomotion via Online Status Estimation and Fallibility Rewards](https://arxiv.org/abs/2602.05596) | 2026.02 |  | ⏳ 待读 |
| 850  | [Efficiently Learning Robust Torque-based Locomotion Through Reinforcement with Model-Based Supervision](https://arxiv.org/abs/2601.16109) | 2026.01 |  | ⏳ 待读 |
| 851  | [Locomotion Beyond Feet](https://arxiv.org/abs/2601.03607) | 2026.01 |  | ⏳ 待读 |
| 852  | [Learning Terrain Aware Bipedal Locomotion via Reduced Dimensional Perceptual Representations](https://arxiv.org/abs/2512.12993) | 2025.12 |  | ⏳ 待读 |
| 853  | [Sim2Real Reinforcement Learning for Soccer skills](https://arxiv.org/abs/2512.12437) | 2025.12 |  | ⏳ 待读 |
| 854  | [Beyond Topology: A Morphological Symmetry Graph Representation for Locomotion Policy Learning](https://arxiv.org/abs/2512.00727) | 2025.12 |  | ⏳ 待读 |
| 855  | [Human Imitated Bipedal Locomotion with Frequency Based Gait Generator Network](https://arxiv.org/abs/2511.17387) | 2025.11 |  | ⏳ 待读 |
| 856  | [Heuristic Step Planning for Learning Dynamic Bipedal Locomotion: A Comparative Study of Model-Based and Model-Free Approaches](https://arxiv.org/abs/2511.00840) | 2025.11 |  | ⏳ 待读 |
| 857  | [NaviGait: Navigating Dynamically Feasible Gait Libraries using Deep Reinforcement Learning](https://arxiv.org/abs/2510.11542) | 2025.10 |  | ⏳ 待读 |
| 858  | [RL-augmented Adaptive Model Predictive Control for Bipedal Locomotion over Challenging Terrain](https://arxiv.org/abs/2509.18466) | 2025.09 |  | ⏳ 待读 |
| 859  | [LIPM-Guided Reinforcement Learning for Stable and Perceptive Locomotion in Bipedal Robots](https://arxiv.org/abs/2509.09106) | 2025.09 |  | ⏳ 待读 |
| 860  | [Multi-Embodiment Locomotion at Scale with extreme Embodiment Randomization](https://arxiv.org/abs/2509.02815) | 2025.09 |  | ⏳ 待读 |
| 861  | [No More Blind Spots: Learning Vision-Based Omnidirectional Bipedal Locomotion for Challenging Terrain](https://arxiv.org/abs/2508.11929) | 2025.08 |  | ⏳ 待读 |
| 862  | [CLF-RL: Control Lyapunov Function Guided Reinforcement Learning](https://arxiv.org/abs/2508.09354) | 2025.08 |  | ⏳ 待读 |
| 863  | [Constrained Reinforcement Learning for Unstable Point-Feet Bipedal Locomotion Applied to the Bolt Robot](https://arxiv.org/abs/2508.02194) | 2025.08 |  | ⏳ 待读 |
| 864  | [Robust RL Control for Bipedal Locomotion with Closed Kinematic Chains](https://arxiv.org/abs/2507.10164) | 2025.07 |  | ⏳ 待读 |
| 865  | [Evaluating Robots Like Human Infants: A Case Study of Learned Bipedal Locomotion](https://arxiv.org/abs/2507.06426) | 2025.07 |  | ⏳ 待读 |
| 866  | [Attention-Based Map Encoding for Learning Generalized Legged Locomotion](https://arxiv.org/abs/2506.09588) | 2025.06 |  | ⏳ 待读 |
| 867  | [AURA: Autonomous Upskilling with Retrieval-Augmented Agents](https://arxiv.org/abs/2506.02507) | 2025.06 |  | ⏳ 待读 |
| 868  | [Bracing for Impact: Robust Humanoid Push Recovery and Locomotion with Reduced Order Models](https://arxiv.org/abs/2505.11495) | 2025.05 |  | ⏳ 待读 |
| 869  | [Teacher Motion Priors: Enhancing Robot Locomotion over Challenging Terrain](https://arxiv.org/abs/2504.10390) | 2025.04 |  | ⏳ 待读 |
| 870  | [VMTS: Vision-Assisted Teacher-Student Reinforcement Learning for Multi-Terrain Locomotion in Bipedal Robots](https://arxiv.org/abs/2503.07049) | 2025.03 |  | ⏳ 待读 |
| 871  | [Think on your feet: Seamless Transition between Human-like Locomotion in Response to Changing Commands](https://arxiv.org/abs/2502.18901) | 2025.02 |  | ⏳ 待读 |
| 872  | [HiLo: Learning Whole-Body Human-like Locomotion with Motion Tracking Controller](https://arxiv.org/abs/2502.03122) | 2025.02 |  | ⏳ 待读 |
| 873  | [Gait-Net-augmented Implicit Kino-dynamic MPC for Dynamic Variable-frequency Humanoid Locomotion over Discrete Terrains](https://arxiv.org/abs/2502.02934) | 2025.02 |  | ⏳ 待读 |
| 874  | [Enhancing Model-Based Step Adaptation for Push Recovery through Reinforcement Learning of Step Timing and Region](https://arxiv.org/abs/2411.01000) | 2024.11 |  | ⏳ 待读 |
| 1189  | [FRASA: An End-to-End Reinforcement Learning Agent for Fall Recovery and Stand Up of Humanoid Robots](https://arxiv.org/abs/2410.08655) | 2024.10 |  | ⏳ 待读 |
| 875  | [Online DNN-driven Nonlinear MPC for Stylistic Humanoid Robot Walking with Step Adjustment](https://arxiv.org/abs/2410.07849) | 2024.10 |  | ⏳ 待读 |
| 576  | [Tac4Loco: Learning Spatiotemporal Plantar Pressure Representations for Humanoid Locomotion](https://arxiv.org/abs/2608.15766) ✅ [笔记](05_Locomotion/Tac4Loco__Spatiotemporal_Plantar_Pressure_Representations_for_Humanoid_Locomotion/Tac4Loco__Spatiotemporal_Plantar_Pressure_Representations_for_Humanoid_Locomotion.md) | 2026-08-16 |     | ✅ 已总结 |
| 187  | [Biomechanical Comparisons Reveal Divergence of Human and Humanoid Gaits](https://arxiv.org/abs/2602.21666) ✅ [笔记](05_Locomotion/Biomechanical_Comparisons_Reveal_Divergence_of_Human_and_Humanoid_Gaits/Biomechanical_Comparisons_Reveal_Divergence_of_Human_and_Humanoid_Gaits.md) | 2026.02 |     | ✅ 已总结 |
| 188  | [APEX: Learning Adaptive High-Platform Traversal for Humanoid Robots](https://arxiv.org/abs/2602.11143) ✅ [笔记](05_Locomotion/APEX_Learning_Adaptive_High-Platform_Traversal_for_Humanoid_Robots/APEX_Learning_Adaptive_High-Platform_Traversal_for_Humanoid_Robots.md) | 2026.02 |     | ✅ 已总结 |
| 189  | [ECO: Energy-Constrained Optimization with Reinforcement Learning for Humanoid Walking](https://arxiv.org/abs/2602.06445)                                       | 2026.02 |     | ✅ 完成 |
| 190  | [Now You See That: Learning End-to-End Humanoid Locomotion from Raw Pixels](https://arxiv.org/abs/2602.06382) ✅ [笔记](05_Locomotion/Now_You_See_That_Learning_End-to-End_Humanoid_Locomotion_from_Raw_Pixels/Now_You_See_That_Learning_End-to-End_Humanoid_Locomotion_from_Raw_Pixels.md) | 2026.02 |     | ✅ 已总结 |
| 191  | [A Hybrid Autoencoder for Robust Heightmap Generation from Fused Lidar and Depth Data for Humanoid Robot Locomotion](https://arxiv.org/abs/2602.05855) ✅ [笔记](05_Locomotion/Hybrid_Autoencoder_for_Robust_Heightmap_from_Fused_Lidar_and_Depth_Data/Hybrid_Autoencoder_for_Robust_Heightmap_from_Fused_Lidar_and_Depth_Data.md) | 2026-05-23 |     | ✅ 已总结 |
| 192  | [Scalable and General Whole-Body Control for Cross-Humanoid Locomotion](https://arxiv.org/abs/2602.05791) ✅ [笔记](05_Locomotion/XHugWBC__Scalable_and_General_Whole-Body_Control_for_Cross-Humanoid_Locomotion/XHugWBC__Scalable_and_General_Whole-Body_Control_for_Cross-Humanoid_Locomotion.md) | 2026-05-28 |     | ✅ 已总结 |
| 193  | [HoRD: Robust Humanoid Control via History-Conditioned Reinforcement Learning and Online Distillation](https://arxiv.org/abs/2602.04412) ✅ [笔记](05_Locomotion/HoRD__Robust_Humanoid_Control_via_History-Conditioned_RL_and_Online_Distillation/HoRD__Robust_Humanoid_Control_via_History-Conditioned_RL_and_Online_Distillation.md) | 2026.02 |     | ✅ 已总结 |
| 194  | [CMR: Contractive Mapping Embeddings for Robust Humanoid Locomotion on Unstructured Terrains](https://arxiv.org/abs/2602.03511) ✅ [笔记](05_Locomotion/CMR__Contractive_Mapping_Embeddings_for_Robust_Humanoid_Locomotion/CMR__Contractive_Mapping_Embeddings_for_Robust_Humanoid_Locomotion.md)                                 | 2026.02 |     | ✅ 已总结 |
| 195  | [RPL: Learning Robust Humanoid Perceptive Locomotion on Challenging Terrains](https://arxiv.org/abs/2602.03002) ✅ [笔记](05_Locomotion/RPL__Learning_Robust_Humanoid_Perceptive_Locomotion_on_Challenging_Terrains/RPL__Learning_Robust_Humanoid_Perceptive_Locomotion_on_Challenging_Terrains.md) | 2026.02 |     | ✅ 已总结 |
| 196  | [FastStair: Learning to Run Up Stairs with Humanoid Robots](https://arxiv.org/abs/2601.10365) ✅ [笔记](05_Locomotion/FastStair__Learning_to_Run_Up_Stairs_with_Humanoid_Robots/FastStair__Learning_to_Run_Up_Stairs_with_Humanoid_Robots.md) | 2026-06-21 |     | ✅ 已总结 |
| 197  | [Walk the PLANC: Physics-Guided RL for Agile Humanoid Locomotion on Constrained Footholds](https://arxiv.org/abs/2601.06286) ✅ [笔记](05_Locomotion/Walk_the_PLANC__Physics-Guided_RL_for_Agile_Humanoid_Locomotion_on_Constrained_Footholds/Walk_the_PLANC__Physics-Guided_RL_for_Agile_Humanoid_Locomotion_on_Constrained_Footholds.md) | 2026-06-30 |     | ✅ 已总结 |
| 198  | [SKATER: Synthesized Kinematics for Advanced Traversing Efficiency on a Humanoid Robot via Roller Skate Swizzles](https://arxiv.org/abs/2601.04948) ✅ [笔记](05_Locomotion/SKATER__Synthesized_Kinematics_for_Advanced_Traversing_Efficiency_via_Roller_Skate_Swizzles/SKATER__Synthesized_Kinematics_for_Advanced_Traversing_Efficiency_via_Roller_Skate_Swizzles.md) | 2026.01 | 2026-08-12 | ✅ 已总结 |
| 199  | Walk the PLANC: Physics‑Guided RL for Agile Humanoid LocomotioN on Constrained Footholds                                                                        | 2026.01 |     | ⏳ 待读 |
| 200  | [Do You Have Freestyle? Expressive Humanoid Locomotion via Audio Control](https://arxiv.org/abs/2512.23650) ✅ [笔记](05_Locomotion/Do_You_Have_Freestyle__Expressive_Humanoid_Locomotion_via_Audio_Control/Do_You_Have_Freestyle__Expressive_Humanoid_Locomotion_via_Audio_Control.md) | 2025.12 |     | ✅ 已总结 |
| 201  | [RoboMirror: Understand Before You Imitate for Video to Humanoid Locomotion](https://arxiv.org/abs/2512.23649) ✅ [笔记](05_Locomotion/RoboMirror__Understand_Before_You_Imitate_for_Video_to_Humanoid_Locomotion/RoboMirror__Understand_Before_You_Imitate_for_Video_to_Humanoid_Locomotion.md) | 2025.12 | 2026-09-08 | ✅ 已总结 |
| 202  | [E-SDS: Environment-aware See it, Do it, Sorted - Automated Environment-Aware Reinforcement Learning for Humanoid Locomotion](https://arxiv.org/abs/2512.16446) ✅ [笔记](05_Locomotion/E-SDS__Environment-Aware_Automated_Reward_Generation_for_Humanoid_Locomotion/E-SDS__Environment-Aware_Automated_Reward_Generation_for_Humanoid_Locomotion.md) | 2025-12-18 |     | ✅ 已总结 |
| 203  | [Learning to Get Up Across Morphologies: Zero-Shot Recovery with a Unified Humanoid Policy](https://arxiv.org/abs/2512.12230) ✅ [笔记](05_Locomotion/Learning_to_Get_Up_Across_Morphologies__Zero-Shot_Recovery_with_a_Unified_Humanoid_Policy/Learning_to_Get_Up_Across_Morphologies__Zero-Shot_Recovery_with_a_Unified_Humanoid_Policy.md) | 2025-12-13 |     | ✅ 已总结 |
| 204  | [Symphony: A Heuristic Normalized Calibrated Advantage Actor and Critic Algorithm in application for Humanoid Robots](https://arxiv.org/abs/2512.10477)         | 2025.12 |     | ⏳ 待读 |
| 205  | [Learning Sim-to-Real Humanoid Locomotion in 15 Minutes](https://arxiv.org/abs/2512.01996)                                                                      | 2025.12 |     | ✅ 完成 |
| 206  | [H-Zero: Cross-Humanoid Locomotion Pretraining Enables Few-shot Novel Embodiment Transfer](https://arxiv.org/abs/2512.00971)                                    | 2025.12 |     | ⏳ 待读 |
| 207  | [A Hierarchical Framework for Humanoid Locomotion with Supernumerary Limbs](https://arxiv.org/abs/2512.00077)                                                   | 2025.12 |     | ⏳ 待读 |
| 208  | [GaussGym: An open-source real-to-sim framework for learning locomotion from pixels](https://arxiv.org/abs/2510.15352)                                          | 2025.10 |     | ⏳ 待读 |
| 209  | [Architecture Is All You Need: Diversity-Enabled Sweet Spots for Robust Humanoid Locomotion](https://arxiv.org/abs/2510.14947)                                  | 2025.10 |     | ⏳ 待读 |
| 210  | [PolygMap: A Perceptive Locomotion Framework for Humanoid Robot Stair Climbing](https://arxiv.org/abs/2510.12346)                                               | 2025.10 |     | ⏳ 待读 |
| 211  | [Preference-Conditioned Multi-Objective RL for Integrated Command Tracking and Force Compliance in Humanoid Locomotion](https://arxiv.org/abs/2510.10851)       | 2025.10 |     | ⏳ 待读 |
| 212  | [DPL: Depth-only Perceptive Humanoid Locomotion via Realistic Depth Synthesis and Cross-Attention Terrain Reconstruction](https://arxiv.org/abs/2510.07152)     | 2025.10 |     | ⏳ 待读 |
| 213  | [Stabilizing Humanoid Robot Trajectory Generation via Physics-Informed Learning](https://arxiv.org/abs/2509.24697)                                              | 2025.09 |     | ⏳ 待读 |
| 214  | [RuN: Residual Policy for Natural Humanoid Locomotion](https://arxiv.org/abs/2509.20696)                                                                        | 2025.09 |     | ⏳ 待读 |
| 215  | [Chasing Stability: Humanoid Running via Control Lyapunov Function Guided RL](https://arxiv.org/abs/2509.19573)                                                 | 2025.09 |     | ⏳ 待读 |
| 216  | [Reduced-Order Model-Guided RL for Demonstration-Free Humanoid Locomotion](https://arxiv.org/abs/2509.19023)                                                    | 2025.09 |     | ⏳ 待读 |
| 217  | [HuMam: Humanoid Motion Control via End-to-End Deep RL with Mamba](https://arxiv.org/abs/2509.18046)                                                            | 2025.09 |     | ⏳ 待读 |
| 218  | [Learning to Walk in Costume: Adversarial Motion Priors for Aesthetically Constrained Humanoids](https://arxiv.org/abs/2509.05581)                              | 2025.09 |     | ⏳ 待读 |
| 219  | LocoFormer: Generalist Locomotion via Long-Context Adaptation                                                                                                   | 2025.09 |     | ⏳ 待读 |
| 220  | [Traversing Narrow Paths: A Two-Stage RL Framework for Robust and Safe Humanoid Walking](https://arxiv.org/abs/2508.20661)                                      | 2025.08 |     | ⏳ 待读 |
| 221  | [No More Marching: Learning Humanoid Locomotion for Short-Range SE(2) Targets](https://arxiv.org/abs/2508.14098)                                                | 2025.08 |     | ⏳ 待读 |
| 222  | [Geometry-Aware Predictive Safety Filters on Humanoids](https://arxiv.org/abs/2508.11129)                                                                       | 2025.08 |     | ⏳ 待读 |
| 223  | [MASH: Cooperative-Heterogeneous Multi-Agent RL for Single Humanoid Robot Locomotion](https://arxiv.org/abs/2508.10423)                                         | 2025.08 |     | ⏳ 待读 |
| 224  | [End-to-End Humanoid Robot Safe and Comfortable Locomotion Policy](https://arxiv.org/abs/2508.07611)                                                            | 2025.08 |     | ⏳ 待读 |
| 225  | [Optimizing Bipedal Locomotion for The 100m Dash With Comparison to Human Running](https://arxiv.org/abs/2508.03070)                                            | 2025.08 |     | ⏳ 待读 |
| 226  | [Coordinated Humanoid Robot Locomotion with Symmetry Equivariant Reinforcement Learning Policy](https://arxiv.org/abs/2508.01247)                               | 2025.08 |     | ⏳ 待读 |
| 227  | [Success in Humanoid Reinforcement Learning under Partial Observation](https://arxiv.org/abs/2507.18883)                                                        | 2025.07 |     | ⏳ 待读 |
| 228  | [Learning Humanoid Arm Motion via Centroidal Momentum Regularized Multi-Agent Reinforcement Learning](https://arxiv.org/abs/2507.04140)                          | 2025.07 |     | ⏳ 待读 |
| 229  | [Mechanical Intelligence-Aware Curriculum RL for Humanoids with Parallel Actuation](https://arxiv.org/abs/2507.00273)                                           | 2025.07 |     | ⏳ 待读 |
| 230  | [Booster Gym: An End-to-End RL Framework for Humanoid Robot Locomotion](https://arxiv.org/abs/2506.15132)                                                       | 2025.06 |     | ⏳ 待读 |
| 231  | [DoublyAware: Dual Planning and Policy Awareness for Temporal Difference Learning in Humanoid Locomotion](https://arxiv.org/abs/2506.12095)                     | 2025.06 |     | ⏳ 待读 |
| 232  | [MoRE: Mixture of Residual Experts for Humanoid Lifelike Gaits Learning on Complex Terrains](https://arxiv.org/abs/2506.08840)                                  | 2025.06 |     | ⏳ 待读 |
| 233  | [A Gait Driven RL Framework for Humanoid Robots](https://arxiv.org/abs/2506.08416)                                                                              | 2025.06 |     | ⏳ 待读 |
| 234  | [Learning Aerodynamics for the Control of Flying Humanoid Robots](https://arxiv.org/abs/2506.00305)                                                             | 2025.06 |     | ⏳ 待读 |
| 235  | [FastTD3: Simple, Fast, and Capable Reinforcement Learning for Humanoid Control](https://arxiv.org/abs/2505.22642)                                              | 2025.05 |     | ⏳ 待读 |
| 236  | [Omni-Perception: Omnidirectional Collision Avoidance for Legged Locomotion in Dynamic Environments](https://arxiv.org/abs/2505.19214)                          | 2025.05 |     | ⏳ 待读 |
| 237  | [One Policy but Many Worlds: A Scalable Unified Policy for Versatile Humanoid Locomotion](https://arxiv.org/abs/2505.18780)                                     | 2025.05 |     | ⏳ 待读 |
| 238  | [TD-GRPC: Temporal Difference Learning with Group Relative Policy Constraint for Humanoid Locomotion](https://arxiv.org/abs/2505.13549)                         | 2025.05 |     | ⏳ 待读 |
| 239  | [Dribble Master: Learning Agile Humanoid Dribbling Through Legged Locomotion](https://arxiv.org/abs/2505.12679)                                                 | 2025.05 |     | ⏳ 待读 |
| 240  | [SHIELD: Safety on Humanoids via CBFs In Expectation on Learned Dynamics](https://arxiv.org/abs/2505.11494)                                                     | 2025.05 |     | ⏳ 待读 |
| 241  | [Let Humanoids Hike! Integrative Skill Development on Complex Trails](https://arxiv.org/abs/2505.06218)                                                         | 2025.05 |     | ⏳ 待读 |
| 242  | [VideoMimic: Visual imitation enables contextual humanoid control](https://arxiv.org/abs/2505.03729)                                                            | 2025.05 |     | ⏳ 待读 |
| 243  | [SoccerDiffusion: Toward Learning End-to-End Humanoid Robot Soccer from Gameplay Recordings](https://arxiv.org/abs/2504.20808)                                  | 2025.04 |     | ⏳ 待读 |
| 244  | [Robust Humanoid Walking on Compliant and Uneven Terrain with Deep RL](https://arxiv.org/abs/2504.13619)                                                        | 2025.04 |     | ⏳ 待读 |
| 245  | [PPF: Pre-training and Preservative Fine-tuning of Humanoid Locomotion](https://arxiv.org/abs/2504.09833)                                                       | 2025.04 |     | ⏳ 待读 |
| 246  | [Spectral Normalization for Lipschitz-Constrained Policies on Learning Humanoid Locomotion](https://arxiv.org/abs/2504.08246)                                   | 2025.04 |     | ⏳ 待读 |
| 247  | [Learning Bipedal Locomotion on Gear-Driven Humanoid Robot Using Foot-Mounted IMUs](https://arxiv.org/abs/2504.00614)                                           | 2025.04 |     | ⏳ 待读 |
| 248  | [StyleLoco: Generative Adversarial Distillation for Natural Humanoid Robot Locomotion](https://arxiv.org/abs/2503.15082)                                        | 2025.03 |     | ⏳ 待读 |
| 249  | [Natural Humanoid Robot Locomotion with Generative Motion Prior](https://arxiv.org/abs/2503.09015)                                                              | 2025.03 |     | ⏳ 待读 |
| 250  | [LiPS: Large-Scale Humanoid Robot RL with Parallel-Series Structures](https://arxiv.org/abs/2503.08349)                                                         | 2025.03 |     | ⏳ 待读 |
| 251  | [HWC-Loco: A Hierarchical Whole-Body Control Approach to Robust Humanoid Locomotion](https://arxiv.org/abs/2503.00923)                                          | 2025.03 |     | ⏳ 待读 |
| 252  | [Learning Perceptive Humanoid Locomotion over Challenging Terrain](https://arxiv.org/abs/2503.00692)                                                            | 2025.03 |     | ⏳ 待读 |
| 253  | [Humanoid Whole-Body Locomotion on Narrow Terrain via Dynamic Balance and Reinforcement Learning](https://arxiv.org/abs/2502.17219)                             | 2025.02 |     | ⏳ 待读 |
| 254  | [Learning Humanoid Locomotion with World Model Reconstruction](https://arxiv.org/abs/2502.16230)                                                                | 2025.02 |     | ⏳ 待读 |
| 255  | [VB-Com: Learning Vision-Blind Composite Humanoid Locomotion Against Deficient Perception](https://arxiv.org/abs/2502.14814)                                    | 2025.02 |     | ⏳ 待读 |
| 256  | [BeamDojo: Learning Agile Humanoid Locomotion on Sparse Footholds](https://arxiv.org/abs/2502.10363)                                                            | 2025.02 |     | ⏳ 待读 |
| 257  | [Learning Humanoid Locomotion with Perceptive Internal Model](https://arxiv.org/abs/2411.14386)                                                                 | 2024.11 |     | ⏳ 待读 |
| 258  | [Real-Time Polygonal Semantic Mapping for Humanoid Robot Stair Climbing](https://arxiv.org/abs/2411.01919)                                                      | 2024.11 |     | ⏳ 待读 |
| 259  | [Learning Smooth Humanoid Locomotion through Lipschitz-Constrained Policies](https://arxiv.org/abs/2410.11825)                                                  | 2024.10 |     | ⏳ 待读 |
| 260  | [Learning Humanoid Locomotion over Challenging Terrain](https://arxiv.org/abs/2410.03654)                                                                       | 2024.10 |     | ⏳ 待读 |
| 261  | Bi-Level Motion Imitation for Humanoid Robots                                                                                                                   | 2024.10 |     | ⏳ 待读 |
| 262  | [Advancing Humanoid Locomotion: Mastering Challenging Terrains with Denoising World Model Learning](https://arxiv.org/abs/2408.14472)                           | 2024.08 |     | ⏳ 待读 |
| 263  | [Humanoid Parkour Learning](https://arxiv.org/abs/2406.10759) ✅ [笔记](03_High_Impact_Selection/Humanoid_Parkour_Learning/Humanoid_Parkour_Learning.md)                                                                                                   | 2026-05-25 |     | ✅ 完成 |
| 264  | [Deep Reinforcement Learning for Bipedal Locomotion: A Brief Survey](https://arxiv.org/abs/2404.17070)                                                          | 2024.04 |     | ⏳ 待读 |
| 265  | [Humanoid Locomotion as Next Token Prediction](https://arxiv.org/abs/2402.19469)                                                                                | 2026-05-22 |     | ✅ 完成 |
| 266  | [Whole-body Humanoid Robot Locomotion with Human Reference](https://arxiv.org/abs/2402.18294)                                                                   | 2024.02 |     | ⏳ 待读 |
| 267  | [Reinforcement Learning for Versatile, Dynamic, and Robust Bipedal Locomotion Control](https://arxiv.org/abs/2401.16889)                                        | 2024.01 |     | ⏳ 待读 |
| 268  | [Learning to Walk and Fly with Adversarial Motion Priors](https://arxiv.org/abs/2309.12784)                                                                     | 2023.09 |     | ⏳ 待读 |
| 269  | [Real-World Humanoid Locomotion with Reinforcement Learning](https://arxiv.org/abs/2303.03381)                                                                  | 2023.03 |     | ⏳ 待读 |
| 270  | [Robust and Versatile Bipedal Jumping Control through Reinforcement Learning](https://arxiv.org/abs/2302.09450)                                                 | 2023.02 |     | ⏳ 待读 |
| 524  | [A Hierarchical, Model-Based System for High-Performance Humanoid Soccer](https://arxiv.org/abs/2512.09431)                                                    | 2025.12 |     | ⏳ 待读 |
| 525  | [Benchmarking Potential Based Rewards for Learning Humanoid Locomotion](https://arxiv.org/abs/2307.10142)                                                      | 2023.07 |     | ⏳ 待读 |


### Manipulation（105篇）


| #   | 论文                                                                                                                                                        | 日期      | 🌟  | 状态   |
| --- | --------------------------------------------------------------------------------------------------------------------------------------------------------- | ------- | --- | ---- |
| 1549  | [Autonomous Agentic Learning of Manipulation Skills from a Single Teleoperation Demonstration](https://arxiv.org/abs/2612.35284) | 2026.12 |   | ⏳ 待读 |
| 1550  | [Self-Fulfilling Views: Robot Policies Act Where They Look, Not on What They See](https://arxiv.org/abs/2612.35085) | 2026.12 |   | ⏳ 待读 |
| 1480  | [CHIMERA: Compact Hybrid Intelligence for Precise Long-Horizon Robotic Assembly](https://arxiv.org/abs/2612.24612) ✅ [笔记](06_Manipulation/CHIMERA__Compact_Hybrid_Intelligence_for_Robotic_Assembly/CHIMERA__Compact_Hybrid_Intelligence_for_Robotic_Assembly.md) | 2026.12 |   | ✅ 已总结 |
| 1481  | [HumarGen: Human-Like Arm Posture Generation for Long-Horizon Wrist Tracking in Humanoids](https://arxiv.org/abs/2612.17873) | 2026.12 |   | ⏳ 待读 |
| 1482  | [What Can My Robot Do? Revealing Policy Modes through Guided Diffusion for Shared Autonomy](https://arxiv.org/abs/2612.17166) | 2026.12 |   | ⏳ 待读 |
| 1483  | [PowerVLA: A Progress-Guided and Execution-Aware Vision-Language-Action Framework for Power Distribution Operations](https://arxiv.org/abs/2612.09076) | 2026.12 |   | ⏳ 待读 |
| 1484  | [AM-TEC: Action-Relevant Multimodal Token Routing via Expert Choice in Vision-Language-Action Models, AAAI 2027](https://arxiv.org/abs/2612.07450) | 2026.12 |   | ⏳ 待读 |
| 1485  | [SpikeFlowVLA: Vision-Language-Action Modeling with Logic-Gated Spiking Flow Matching](https://arxiv.org/abs/2612.00997) | 2026.12 |   | ⏳ 待读 |
| 1369  | [Autonomous Archery with a Humanoid Robot](https://arxiv.org/abs/2612.06032) ✅ [笔记](06_Manipulation/Autonomous_Archery_with_a_Humanoid_Robot/Autonomous_Archery_with_a_Humanoid_Robot.md) | 2026.12 |   | ✅ 已总结 |
| 1370  | [SkilledVLA: Integrating Classical Skills into Vision-Language-Action Models](https://arxiv.org/abs/2611.41634) | 2026.11 |   | ⏳ 待读 |
| 1305  | [FineDex: Bridging Fine-Grained Human-Object Interaction Generation to Dexterous Humanoid Manipulation](https://arxiv.org/abs/2611.34884) ✅ [笔记](06_Manipulation/FineDex__Bridging_Fine-Grained_Human-Object_Interaction_Generation_to_Dexterous_Humanoid_Manipulation/FineDex__Bridging_Fine-Grained_Human-Object_Interaction_Generation_to_Dexterous_Humanoid_Manipulation.md) | 2026.11 |   | ✅ 已总结 |
| 1306  | [RoboEvo²: Recursive Robot Self-Improvement via Harness-Policy Co-Evolution](https://arxiv.org/abs/2611.34675) | 2026.11 |   | ⏳ 待读 |
| 1256  | [Z-sight: Unifying Vision-Language-Action and Latent World Modeling](https://arxiv.org/abs/2611.24940) | 2026.11 |  | ⏳ 待读 |
| 1257  | [TMA: Sim-to-Real Forceful Humanoid Manipulation via Tactile-Driven Motor Adaptation](https://arxiv.org/abs/2611.18976) | 2026.11 |  | ⏳ 待读 |
| 1258  | [When Will You Hand It Over? A Hidden Start Delay Makes Self-Play Handover Robust to Unfamiliar Partners](https://arxiv.org/abs/2611.18491) | 2026.11 |  | ⏳ 待读 |
| 1259  | [Human2Any: Human-to-Robot Transfer via Constraint-Aware Compositional Planning](https://arxiv.org/abs/2606.28813) | 2026.06 |  | ⏳ 待读 |
| 1227  | [Bridging Task Planning and Execution for Language-Conditioned Bimanual Manipulation](https://arxiv.org/abs/2611.12409) ✅ [笔记](06_Manipulation/Bridging_Task_Planning_and_Execution_for_Language-Conditioned_Bimanual_Manipulation/Bridging_Task_Planning_and_Execution_for_Language-Conditioned_Bimanual_Manipulation.md) | 2026.11 |  | ✅ 已总结 |
| 1228  | [Thermo-VLA: A Thermal-Aware Vision-Language-Action Model with Gated Residual Modulation for Robotic Manipulation](https://arxiv.org/abs/2611.11981) | 2026.11 |  | ⏳ 待读 |
| 1229  | [Decoupled Asynchronous System for Humanoids (DASH): Latency-Agnostic Scaling of Vision-Language-Action Models for Humanoid Manipulation](https://arxiv.org/abs/2611.11854) | 2026.11 |  | ⏳ 待读 |
| 1196  | [AffectiveVLA: Safe and Intent-Aware VLA Control for Human-Humanoid Social Interaction](https://arxiv.org/abs/2611.07712) ✅ [笔记](06_Manipulation/AffectiveVLA__Safe_and_Intent-Aware_VLA_Control_for_Human-Humanoid_Social_Interaction/AffectiveVLA__Safe_and_Intent-Aware_VLA_Control_for_Human-Humanoid_Social_Interaction.md) | 2026.11 |  | ✅ 已总结 |
| 1197  | [RoboTryOn: Synthesizing Dexterous Robot Demonstrations from Human Videos via Virtual Try-On](https://arxiv.org/abs/2611.05163) | 2026.11 |  | ⏳ 待读 |
| 1184  | [Catch It All!: Generalizable Dynamic Catching with a Dexterous Hand](https://arxiv.org/abs/2610.39044) | 2026.10 |  | ⏳ 待读 |
| 1157  | [EmbodyHOI: Embodiment-Aware Generation of Hand-Object Interactions for Humanoid Dexterous Manipulation](https://arxiv.org/abs/2610.27242) ✅ [笔记](06_Manipulation/EmbodyHOI__Embodiment-Aware_Generation_of_Hand-Object_Interactions_for_Humanoid_Dexterous_Manipulation/EmbodyHOI__Embodiment-Aware_Generation_of_Hand-Object_Interactions_for_Humanoid_Dexterous_Manipulation.md) | 2026.10 |  | ✅ 已总结 |
| 1158  | [Data-Efficient Learning from Demonstration for Humanoid Robots via Feature-Level Perception and Prompt-Based Object Detection](https://arxiv.org/abs/2610.26170) | 2026.10 |  | ⏳ 待读 |
| 1159  | [Compositional Humanoid Manipulation through Isomorphic Teleoperation and Independent Skill Routing](https://arxiv.org/abs/2610.26169) | 2026.10 |  | ⏳ 待读 |
| 1126  | [Spark-0: Scaling Spatially Aligned Tactile Pretraining for Robot Dexterous Manipulation](https://arxiv.org/abs/2610.22342) ✅ [笔记](06_Manipulation/Spark-0__Spatially_Aligned_Tactile_Pretraining_for_Robot_Dexterous_Manipulation/Spark-0__Spatially_Aligned_Tactile_Pretraining_for_Robot_Dexterous_Manipulation.md) | 2026.10 | 🌟 | ✅ 已总结 |
| 731  | [AutodidactWAM: Cross-Modal Self-Distillation from Generated Video to Robot Actions](https://arxiv.org/abs/2610.08119) | 2026.10 |  | ⏳ 待读 |
| 732  | [MobileVISTA: Generative Data Augmentation for Pose Generalization in Mobile Manipulation](https://arxiv.org/abs/2610.07511) | 2026.10 |  | ⏳ 待读 |
| 733  | [IronMind: Scaling Humanoid Dexterous Manipulation via Camera-Space Ego-Centric Pretraining](https://arxiv.org/abs/2609.39403) | 2026.09 |  | ⏳ 待读 |
| 734  | [Principal Steering Subspaces for Online Adaptation of Frozen Generative Robot Policies](https://arxiv.org/abs/2609.33765) | 2026.09 |  | ⏳ 待读 |
| 735  | [XPACE: Joint World and Action Modeling from Heterogeneous Experience](https://arxiv.org/abs/2609.17372) | 2026.09 |  | ⏳ 待读 |
| 736  | [How to Better Train VLAs: Lessons Learned From the REAL-I Challenge at ICRA 2026](https://arxiv.org/abs/2609.13679) | 2026.09 |  | ⏳ 待读 |
| 737  | [EATR-Stereo: Embodiment-Aware Token Routing of Paired Stereo Evidence for Humanoid Vision-Language-Action Control](https://arxiv.org/abs/2608.17453) | 2026.08 |  | ⏳ 待读 |
| 738  | [Policy-Induced Hand Priors in Humanoid Dual-Arm Manipulation: Diagnosing and Mitigating Initial-Pose Dependence](https://arxiv.org/abs/2608.11769) | 2026.08 |  | ⏳ 待读 |
| 739  | [CLIFT: Turning Gemini Robotics On-Device into Humanoid Specialists via Non-Invasive Closed-Loop Iterative Fine-Tuning](https://arxiv.org/abs/2607.29172) | 2026.07 |  | ⏳ 待读 |
| 740  | [Closing the Lab-to-Store Gap: A Data-Efficient Post-Training and Experience-Driven Learning VLA Framework for Retail Humanoids](https://arxiv.org/abs/2607.20345) | 2026.07 |  | ⏳ 待读 |
| 741  | [AgenticFocus: Object-Preserving Mixed Reality Synthesis from Human FPV Video for Dexterous Humanoid Learning](https://arxiv.org/abs/2607.08857) | 2026.07 |  | ⏳ 待读 |
| 742  | [Human-as-Humanoid: Enabling Zero-Shot Humanoid Learning from Ego-Exo Human Videos with Human-Aligned Embodiments](https://arxiv.org/abs/2606.32009) | 2026.06 |  | ⏳ 待读 |
| 743  | [ROVE: Unlocking Human Interventions for Humanoid Manipulation via Reinforcement Learning](https://arxiv.org/abs/2606.17011) | 2026.06 |  | ⏳ 待读 |
| 744  | [Energy-Efficient Arm Reaching for a Humanoid Robot via Deep Reinforcement Learning with Identified Power Models](https://arxiv.org/abs/2606.15918) | 2026.06 |  | ⏳ 待读 |
| 745  | [Vision-Guided Dual-Arm Humanoid Robotic Disassembly of End-of-Life 18650 Lithium-ion Battery Packs](https://arxiv.org/abs/2606.08152) | 2026.06 |  | ⏳ 待读 |
| 746  | [Ego-Pi: VLA Fine-Tuning for Ego-Centric Human and Robot Data](https://arxiv.org/abs/2606.08107) | 2026.06 |  | ⏳ 待读 |
| 747  | [Gaze2Act: Gaze-Conditioned Vision-Language-Action Policies for Interactive Robot Manipulation](https://arxiv.org/abs/2605.30282) | 2026.05 |  | ⏳ 待读 |
| 748  | [RLDX-1 Technical Report](https://arxiv.org/abs/2605.03269) | 2026.05 |  | ⏳ 待读 |
| 749  | [A Rapid Deployment Pipeline for Autonomous Humanoid Grasping Based on Foundation Models](https://arxiv.org/abs/2604.17258) | 2026.04 |  | ⏳ 待读 |
| 750  | [DIAL: Decoupling Intent and Action via Latent World Modeling for End-to-End VLA](https://arxiv.org/abs/2603.29844) | 2026.03 |  | ⏳ 待读 |
| 751  | [Active Stereo-Camera Outperforms Multi-Sensor Setup in ACT Imitation Learning for Humanoid Manipulation](https://arxiv.org/abs/2603.28422) | 2026.03 |  | ⏳ 待读 |
| 752  | [Multifingered force-aware control for humanoid robots](https://arxiv.org/abs/2603.08142) | 2026.03 | 🌟 | ⏳ 待读 |
| 753  | [OmniDP: Beyond-FOV Large-Workspace Humanoid Manipulation with Omnidirectional 3D Perception](https://arxiv.org/abs/2603.05355) | 2026.03 |  | ⏳ 待读 |
| 754  | [Task-oriented grasping for dexterous robots using postural synergies and reinforcement learning](https://arxiv.org/abs/2602.20915) | 2026.02 |  | ⏳ 待读 |
| 755  | [Act, Sense, Act: Learning Active Perception from Large-Scale Egocentric Human Data](https://arxiv.org/abs/2602.04600) | 2026.02 |  | ⏳ 待读 |
| 756  | [Modality-Augmented Fine-Tuning of Foundation Robot Policies for Cross-Embodiment Manipulation on GR1 and G1](https://arxiv.org/abs/2512.01358) | 2025.12 |  | ⏳ 待读 |
| 757  | [DexMan: Learning Bimanual Dexterous Manipulation from Human and Generated Videos](https://arxiv.org/abs/2510.08475) | 2025.10 |  | ⏳ 待读 |
| 758  | [mimic-one: a Scalable Model Recipe for General Purpose Robot Dexterity](https://arxiv.org/abs/2506.11916) | 2025.06 |  | ⏳ 待读 |
| 759  | [Extremum Flow Matching for Offline Goal Conditioned Reinforcement Learning](https://arxiv.org/abs/2505.19717) | 2025.05 |  | ⏳ 待读 |
| 760  | [OminiAdapt: Learning Cross-Task Invariance for Robust and Environment-Aware Robotic Manipulation](https://arxiv.org/abs/2503.21257) | 2025.03 |  | ⏳ 待读 |
| 761  | [High-Precision Transformer-Based Visual Servoing for Humanoid Robots in Aligning Tiny Objects](https://arxiv.org/abs/2503.04862) | 2025.03 |  | ⏳ 待读 |
| 593  | [Immiscible Diffusion Policy: Preserving Multimodal Robot Actions through Label-Free Noise Assignment](https://arxiv.org/abs/2610.09369) ✅ [笔记](06_Manipulation/Immiscible_Diffusion_Policy__Preserving_Multimodal_Robot_Actions_through_Label-Free_Noise_Assignment/Immiscible_Diffusion_Policy__Preserving_Multimodal_Robot_Actions_through_Label-Free_Noise_Assignment.md) | 2026-10-07 |     | ✅ 已总结 |
| 581  | [AnyWorld: Factorized Egocentric World Models for Cross-Embodiment Generalization](https://arxiv.org/abs/2608.29242) 🌟 ✅ [笔记](06_Manipulation/AnyWorld__Factorized_Egocentric_World_Models_for_Cross-Embodiment_Generalization/AnyWorld__Factorized_Egocentric_World_Models_for_Cross-Embodiment_Generalization.md) | 2026.08 | 2026-09-04 | ✅ 已总结 |
| 271  | [HumDex: Humanoid Dexterous Manipulation Made Easy](https://arxiv.org/abs/2603.12260) ✅ [笔记](06_Manipulation/HumDex_Humanoid_Dexterous_Manipulation_Made_Easy/HumDex_Humanoid_Dexterous_Manipulation_Made_Easy.md) | 2026.03 |     | ✅ 完成 |
| 272  | [cuRoboV2: Dynamics-Aware Motion Generation with Depth-Fused Distance Fields for High-DoF Robots](https://arxiv.org/abs/2603.05493) ✅ [笔记](06_Manipulation/cuRoboV2_Dynamics-Aware_Motion_Generation_with_Depth-Fused_Distance_Fields/cuRoboV2_Dynamics-Aware_Motion_Generation_with_Depth-Fused_Distance_Fields.md) | 2026.03 |     | ✅ 完成 |
| 273  | [DreamDojo: A Generalist Robot World Model from Large-Scale Human Videos](https://arxiv.org/abs/2602.06949) ✅ [笔记](06_Manipulation/DreamDojo_A_Generalist_Robot_World_Model_from_Large-Scale_Human_Videos/DreamDojo_A_Generalist_Robot_World_Model_from_Large-Scale_Human_Videos.md) | 2026.02 |     | ✅ 完成 |
| 274  | [HumanoidVLM: Vision-Language-Guided Impedance Control for Contact-Rich Humanoid Manipulation](https://arxiv.org/abs/2601.14874) ✅ [笔记](06_Manipulation/HumanoidVLM_Vision-Language-Guided_Impedance_Control_for_Contact-Rich_Humanoid_Manipulation/HumanoidVLM_Vision-Language-Guided_Impedance_Control_for_Contact-Rich_Humanoid_Manipulation.md) | 2026.01 |     | ✅ 完成 |
| 275  | [Generalizable Geometric Prior and Recurrent Spiking Feature Learning for Humanoid Robot Manipulation](https://arxiv.org/abs/2601.09031) ✅ [笔记](06_Manipulation/RGMP-S__Generalizable_Geometric_Prior_and_Recurrent_Spiking_Feature_Learning_for_Humanoid_Manipulation/RGMP-S__Generalizable_Geometric_Prior_and_Recurrent_Spiking_Feature_Learning_for_Humanoid_Manipulation.md) | 2026.01 |     | ✅ 完成 |
| 276  | [DexterCap: An Affordable and Automated System for Capturing Dexterous Hand-Object Manipulation](https://arxiv.org/abs/2601.05844) ✅ [笔记](06_Manipulation/DexterCap__An_Affordable_and_Automated_System_for_Capturing_Dexterous_Hand-Object/DexterCap__An_Affordable_and_Automated_System_for_Capturing_Dexterous_Hand-Object.md) | 2026-06-15 |     | ✅ 完成 |
| 277  | [Genie Sim 3.0 : A High-Fidelity Comprehensive Simulation Platform for Humanoid Robot](https://arxiv.org/abs/2601.02078) ✅ [笔记](06_Manipulation/Genie_Sim_3.0__A_High-Fidelity_Comprehensive_Simulation_Platform_for_Humanoid_Robot/Genie_Sim_3.0__A_High-Fidelity_Comprehensive_Simulation_Platform_for_Humanoid_Robot.md) | 2026-06-15 |     | ✅ 完成 |
| 278  | [Visual-tactile pretraining and online multitask learning for humanlike manipulation dexterity](https://www.science.org/doi/10.1126/scirobotics.ady2869) ✅ [笔记](06_Manipulation/Visual-Tactile_Pretraining_and_Online_Multitask_Learning_for_Humanlike_Manipulation_Dexterity/Visual-Tactile_Pretraining_and_Online_Multitask_Learning_for_Humanlike_Manipulation_Dexterity.md) | 2026.01 |     | ✅ 已总结 |
| 279  | [SafeHumanoid: VLM-RAG-driven Control of Upper Body Impedance for Humanoid Robot](https://arxiv.org/abs/2511.23300) ✅ [笔记](06_Manipulation/SafeHumanoid__VLM-RAG-driven_Control_of_Upper_Body_Impedance/SafeHumanoid__VLM-RAG-driven_Control_of_Upper_Body_Impedance.md) | 2025.11 | 2026-06-22 | ✅ 已总结 |
| 280  | [Dexterity from Smart Lenses: Multi-Fingered Robot Manipulation with In-the-Wild Human Demonstrations](https://arxiv.org/abs/2511.16661)                  | 2025.11 |     | ⏳ 待读 |
| 281  | [In-N-On: Scaling Egocentric Manipulation with in-the-wild and on-task Data](https://arxiv.org/abs/2511.15704)                                            | 2025.11 |     | ⏳ 待读 |
| 282  | [RGMP: Recurrent Geometric-prior Multimodal Policy for Generalizable Humanoid Robot Manipulation](https://arxiv.org/abs/2511.09141) ✅ [笔记](06_Manipulation/RGMP__Recurrent_Geometric-prior_Multimodal_Policy_for_Generalizable_Humanoid_Manipulation/RGMP__Recurrent_Geometric-prior_Multimodal_Policy_for_Generalizable_Humanoid_Manipulation.md) | 2025.11 | 2026-07-12 | ✅ 已总结 |
| 283  | [Lightning Grasp: High Performance Procedural Grasp Synthesis with Contact Fields](https://arxiv.org/abs/2511.07418)                                      | 2025.11 |     | ⏳ 待读 |
| 284  | [EgoMI: Learning Active Vision and Whole-Body Manipulation from Egocentric Human Demonstrations](https://arxiv.org/abs/2511.00153)                        | 2025.11 |     | ⏳ 待读 |
| 285  | [Endowing GPT-4 with a Humanoid Body: Building the Bridge Between Off-the-Shelf VLMs and the Physical World](https://arxiv.org/abs/2511.00041)            | 2025.11 |     | ⏳ 待读 |
| 286  | [Towards Proprioception-Aware Embodied Planning for Dual-Arm Humanoid Robots](https://arxiv.org/abs/2510.07882)                                           | 2025.10 |     | ⏳ 待读 |
| 287  | [ActiveUMI: Robotic Manipulation with Active Perception from Robot‑Free Human Demonstrations](https://arxiv.org/abs/2510.01607) ✅ [笔记](06_Manipulation/ActiveUMI__Robotic_Manipulation_with_Active_Perception_from_Robot-Free_Human_Demonstrations/ActiveUMI__Robotic_Manipulation_with_Active_Perception_from_Robot-Free_Human_Demonstrations.md) | 2025.10 | 2026-07-23 | ✅ 已总结 |
| 288  | [EgoDemoGen: Novel Egocentric Demonstration Generation Enables Viewpoint-Robust Manipulation](https://arxiv.org/abs/2509.22578)                           | 2025.09 |     | ⏳ 待读 |
| 289  | [Residual Off-Policy RL for Finetuning Behavior Cloning Policies](https://arxiv.org/abs/2509.19301)                                                       | 2025.09 |     | ⏳ 待读 |
| 290  | [MimicDroid: In-Context Learning for Humanoid Robot Manipulation from Human Play Videos](https://arxiv.org/abs/2509.09769)                                | 2025.09 |     | ⏳ 待读 |
| 291  | [Masquerade: Learning from In-the-wild Human Videos using Data-Editing](https://arxiv.org/abs/2508.09976)                                                 | 2025.08 |     | ⏳ 待读 |
| 292  | [TOP: Time Optimization Policy for Stable and Accurate Standing Manipulation with Humanoid Robots](https://arxiv.org/abs/2508.00355)                      | 2025.08 |     | ⏳ 待读 |
| 293  | [H-RDT: Human Manipulation Enhanced Bimanual Robotic Manipulation](https://arxiv.org/abs/2507.23523)                                                      | 2025.07 |     | ⏳ 待读 |
| 294  | [Being-H0: Vision-Language-Action Pretraining from Large-Scale Human Videos](https://arxiv.org/abs/2507.15597)                                            | 2025.07 |     | ⏳ 待读 |
| 295  | [EgoVLA: Learning Vision-Language-Action Models from Egocentric Human Videos](https://arxiv.org/abs/2507.12440) ✅ [笔记](06_Manipulation/EgoVLA__Learning_Vision-Language-Action_Models_from_Egocentric_Human_Videos/EgoVLA__Learning_Vision-Language-Action_Models_from_Egocentric_Human_Videos.md) | 2025.07 | 2026-07-01 | ✅ 已总结 |
| 296  | [Robot Drummer: Learning Rhythmic Skills for Humanoid Drumming](https://arxiv.org/abs/2507.11498)                                                         | 2025.07 |     | ⏳ 待读 |
| 297  | [Hierarchical Vision-Language Planning for Multi-Step Humanoid Manipulation](https://arxiv.org/abs/2506.22827)                                            | 2025.06 |     | ⏳ 待读 |
| 298  | [Vision in Action: Learning Active Perception from Human Demonstrations](https://arxiv.org/abs/2506.15666)                                                | 2025.06 |     | ⏳ 待读 |
| 299  | [DreamGen: Unlocking Generalization in Robot Learning through Neural Trajectories](https://arxiv.org/abs/2505.12705)                                      | 2025.05 |     | ⏳ 待读 |
| 300  | [EgoDex: Learning Dexterous Manipulation from Large-Scale Egocentric Video](https://arxiv.org/abs/2505.11709)                                             | 2025.05 |     | ⏳ 待读 |
| 301  | [DexUMI: Using Human Hand as the Universal Manipulation Interface for Dexterous Manipulation](https://arxiv.org/abs/2505.21864) ✅ [笔记](06_Manipulation/DexUMI__Using_Human_Hand_as_the_Universal_Manipulation_Interface/DexUMI__Using_Human_Hand_as_the_Universal_Manipulation_Interface.md) | 2025.05 |     | ⏳ 待读 |
| 302  | [GR00T N1: An Open Foundation Model for Generalist Humanoid Robots](https://arxiv.org/abs/2503.14734)                                                     | 2025.03 |     | ⏳ 待读 |
| 303  | [Humanoid Policy ~ Human Policy](https://arxiv.org/abs/2503.13441)                                                                                        | 2025.03 |     | ⏳ 待读 |
| 304  | [Humanoids in Hospitals: A Technical Study of Humanoid Surrogates for Dexterous Medical Interventions](https://arxiv.org/abs/2503.12725)                  | 2025.03 |     | ⏳ 待读 |
| 305  | [Unified Video Action Model](https://arxiv.org/abs/2503.00200)                                                                                            | 2025.03 |     | ⏳ 待读 |
| 306  | [Dexterous Safe Control for Humanoids in Cluttered Environments via Projected Safe Set Algorithm](https://arxiv.org/abs/2502.02858)                       | 2025.02 |     | ⏳ 待读 |
| 307  | [MobileH2R: Learning Generalizable Human to Mobile Robot Handover Exclusively from Scalable and Diverse Synthetic Data](https://arxiv.org/abs/2501.04595) | 2025.01 |     | ⏳ 待读 |
| 308  | [ARMADA: Augmented Reality for Robot Manipulation and Robot-Free Data Acquisition](https://arxiv.org/abs/2412.10631)                                      | 2024.12 |     | ⏳ 待读 |
| 309  | [Object-Centric Dexterous Manipulation from Human Motion Data](https://arxiv.org/abs/2411.04005)                                                          | 2024.11 |     | ⏳ 待读 |
| 310  | [DexHub and DART: Towards Internet-Scale Robot Data Collection](https://arxiv.org/abs/2411.02214)                                                         | 2024.11 |     | ⏳ 待读 |
| 311  | [Learning to Look Around: Enhancing Teleoperation and Learning with a Human-like Actuated Neck](https://arxiv.org/abs/2411.00704)                         | 2024.11 |     | ⏳ 待读 |
| 312  | [EgoMimic: Scaling Imitation Learning via Egocentric Video](https://arxiv.org/abs/2410.24221)                                                             | 2024.10 |     | ⏳ 待读 |
| 313  | [Learning to Look: Seeking Information for Decision Making via Policy Factorization](https://arxiv.org/abs/2410.18964)                                    | 2024.10 |     | ⏳ 待读 |
| 314  | [OKAMI: Teaching Humanoid Robots Manipulation Skills through Single Video Imitation](https://arxiv.org/abs/2410.11792)                                    | 2024.10 |     | ⏳ 待读 |
| 315  | [Generalizable Humanoid Manipulation with Improved 3D Diffusion Policies](https://arxiv.org/abs/2410.10803)                                               | 2024.10 |     | ⏳ 待读 |
| 316  | Bimanual Dexterity for Complex Tasks                                                                                                                      | 2024.09 |     | ⏳ 待读 |
| 317  | [ACE: A Cross-Platform Visual-Exoskeletons System for Low-Cost Dexterous Teleoperation](https://arxiv.org/abs/2408.11805)                                 | 2024.08 |     | ⏳ 待读 |
| 318  | [Bunny-VisionPro: Real-Time Bimanual Dexterous Teleoperation for Imitation Learning](https://arxiv.org/abs/2407.03162)                                    | 2024.07 |     | ⏳ 待读 |
| 319  | [Open-TeleVision: Teleoperation with Immersive Active Visual Feedback](https://arxiv.org/abs/2407.01512) ✅ [笔记](07_Teleoperation/Open-TeleVision__Teleoperation_with_Immersive_Active_Visual_Feedback/Open-TeleVision__Teleoperation_with_Immersive_Active_Visual_Feedback.md)                                                  | 2024.07 |     | ⏳ 待读 |
| 320  | [Learning Visuotactile Skills with Two Multifingered Hands](https://arxiv.org/abs/2404.16823)                                                             | 2024.04 |     | ⏳ 待读 |
| 321  | [DexCap: Scalable and Portable Mocap Data Collection System for Dexterous Manipulation](https://arxiv.org/abs/2403.07788)                                 | 2024.03 |     | ⏳ 待读 |
| 322  | [DreamZero: World Action Models are Zero-shot Policies](https://arxiv.org/abs/2602.15922) ✅ [笔记](06_Manipulation/DreamZero_World_Action_Models_are_Zero-shot_Policies/DreamZero_World_Action_Models_are_Zero-shot_Policies.md) | 2026.02 |     | ✅ 完成 |
| 323  | A Systematic Study of Data Modalities and Strategies for Co-training Large Behavior Models for Robot Manipulation                                         | -       |     | ⏳ 待读 |
| 324  | [Learning to Grasp Anything by Playing with Random Toys](https://arxiv.org/abs/2510.12866) ✅ [笔记](06_Manipulation/LEGO__Learning_to_Grasp_Anything_by_Playing_with_Random_Toys/LEGO__Learning_to_Grasp_Anything_by_Playing_with_Random_Toys.md) | 2025.10 | 2026-08-02 | ✅ 已总结 |
| 325  | [A Humanoid Visual-Tactile-Action Dataset for Contact-Rich Manipulation](https://arxiv.org/abs/2510.25725) | 2025.10 |  | ⏳ 待读 |
| 326  | [Humanoid Everyday: A Comprehensive Robotic Dataset for Open-World Humanoid Manipulation](https://arxiv.org/abs/2510.08807) ✅ [笔记](06_Manipulation/Humanoid_Everyday__A_Comprehensive_Robotic_Dataset_for_Open-World_Humanoid_Manipulation/Humanoid_Everyday__A_Comprehensive_Robotic_Dataset_for_Open-World_Humanoid_Manipulation.md) | 2025.10 | 2026-09-09 | ✅ 已总结 |
| 327  | [Sim-and-Real Co-Training: A Simple Recipe for Vision-Based Robotic Manipulation](https://arxiv.org/abs/2503.24361) | 2025.03 |  | ⏳ 待读 |
| 328  | Is imitation learning the route to humanoid robots? | - |  | ⏳ 待读 |
| 526  | [Sim-to-Real Reinforcement Learning for Vision-Based Dexterous Manipulation on Humanoids](https://toruowo.github.io/recipe/) | 2025.02 |  | ⏳ 待读 |
| 542  | [Learning Versatile Humanoid Manipulation with Touch Dreaming](https://arxiv.org/abs/2604.13015) ✅ [笔记](06_Manipulation/HTD__Learning_Versatile_Humanoid_Manipulation_with_Touch_Dreaming/HTD__Learning_Versatile_Humanoid_Manipulation_with_Touch_Dreaming.md) | 2026.04 | 2026-06-16 | ✅ 已总结 |
| 567  | [RoboTacDex: A Dexterous Visual-Tactile-Action Dataset for Humanoid Manipulation](https://arxiv.org/abs/2606.31836) ✅ [笔记](06_Manipulation/RoboTacDex__A_Dexterous_Visual-Tactile-Action_Dataset_for_Humanoid_Manipulation/RoboTacDex__A_Dexterous_Visual-Tactile-Action_Dataset_for_Humanoid_Manipulation.md) | 2026.06 | 2026-08-13 | ✅ 已总结 |
| 577  | [RoboEdit: Turning Human Manipulation Videos into Scalable Robot Experience](https://arxiv.org/abs/2608.18948) ✅ [笔记](06_Manipulation/RoboEdit__Turning_Human_Manipulation_Videos_into_Scalable_Robot_Experience/RoboEdit__Turning_Human_Manipulation_Videos_into_Scalable_Robot_Experience.md) | 2026.08 | 2026-08-24 | ✅ 已总结 |


### Teleoperation（51篇）


| #   | 论文                                                                                                                                                             | 日期      | 🌟  | 状态   |
| --- | -------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------- | --- | ---- |
| 1551  | [RGBMimic: Direct Humanoid Control from Monocular RGB Video](https://arxiv.org/abs/2612.37182) ✅ [笔记](07_Teleoperation/RGBMimic__Direct_Humanoid_Control_from_Monocular_RGB_Video/RGBMimic__Direct_Humanoid_Control_from_Monocular_RGB_Video.md) | 2026.12 |   | ✅ 已总结 |
| 1552  | [MiroHOI: From Multi-View Human-Object Interaction to Cross-Embodiment Robot Learning](https://arxiv.org/abs/2612.32280) | 2026.12 |   | ⏳ 待读 |
| 1486  | [SoloXR: Streamlined XR Teleoperation for Humanoid Data Collection](https://arxiv.org/abs/2612.21978) | 2026.12 |   | ⏳ 待读 |
| 1487  | [PATH: Probabilistic Assistance for Teleoperated Humanoids via Hierarchical Intent Beliefs](https://arxiv.org/abs/2612.21807) | 2026.12 |   | ⏳ 待读 |
| 1488  | [MTC 2.0: An Immersive Data Collection System for Humanoid Tasks in Cluttered Spaces](https://arxiv.org/abs/2612.19352) | 2026.12 |   | ⏳ 待读 |
| 1371  | [iCub-LeRobot: A VR Teleoperation Framework for Scalable VLA Dataset Generation](https://arxiv.org/abs/2612.00389) ✅ [笔记](07_Teleoperation/iCub-LeRobot__A_VR_Teleoperation_Framework_for_Scalable_VLA_Dataset_Generation/iCub-LeRobot__A_VR_Teleoperation_Framework_for_Scalable_VLA_Dataset_Generation.md) | 2026.11 |  | ✅ 已总结 |
| 1307  | [CA-GMT: Contact-Aware Low-Rank Adaptation of Motion Tracking for Whole-Body Teleoperation](https://openreview.net/forum?id=u2dtQWAFQo) | 2026.11 |   | ⏳ 待读 |
| 1260  | [MoViC: Real-Time Humanoid Whole-Body Control from Monocular Video Streams](https://arxiv.org/abs/2611.19998) ✅ [笔记](07_Teleoperation/MoViC__Real-Time_Humanoid_Whole-Body_Control_from_Monocular_Video_Streams/MoViC__Real-Time_Humanoid_Whole-Body_Control_from_Monocular_Video_Streams.md) | 2026.11 |  | ✅ 已总结 |
| 1230  | [Gated Residual Body-Hand Coordination for Whole-Body Humanoid Teleoperation](https://arxiv.org/abs/2609.18763) | 2026.09 |  | ⏳ 待读 |
| 1231  | [Towards Miniature Humanoid Tele-Loco-Manipulation Using Virtual Reality and Reinforcement Learning](https://arxiv.org/abs/2607.20399) | 2026.07 |  | ⏳ 待读 |
| 1232  | [HEFT: Heavy-Payload Full-size Humanoid Teleoperation with Privileged Motion Guidance and Windowed Payload Curriculum](https://arxiv.org/abs/2607.02332) | 2026.07 |  | ⏳ 待读 |
| 1160  | [HuMiT: Low-Latency Whole-Body Humanoid Teleoperation via Compact Reference Tracking](https://arxiv.org/abs/2610.29903) ✅ [笔记](07_Teleoperation/HuMiT__Low-Latency_Whole-Body_Humanoid_Teleoperation_via_Compact_Reference_Tracking/HuMiT__Low-Latency_Whole-Body_Humanoid_Teleoperation_via_Compact_Reference_Tracking.md) | 2026.10 |  | ✅ 已总结 |
| 1161  | [Evaluating Lightweight Contact Feedback in Dual-Operator Collaborative Humanoid Teleoperation](https://arxiv.org/abs/2610.24257) ✅ [笔记](07_Teleoperation/Evaluating_Lightweight_Contact_Feedback_in_Dual-Operator_Collaborative_Humanoid_Teleoperation/Evaluating_Lightweight_Contact_Feedback_in_Dual-Operator_Collaborative_Humanoid_Teleoperation.md) | 2026.10 |  | ✅ 已总结 |
| 714  | [Toward Humanoid Robots in Construction: A Teleoperation Feasibility Study](https://arxiv.org/abs/2610.00718) ✅ [笔记](07_Teleoperation/Toward_Humanoid_Robots_in_Construction__A_Teleoperation_Feasibility_Study/Toward_Humanoid_Robots_in_Construction__A_Teleoperation_Feasibility_Study.md) | 2026.10 |  | ✅ 已总结 |
| 715  | [NEXUS: Perceptive Whole-Body Control for Terrain-Adaptive Teleoperation](https://arxiv.org/abs/2609.39000) ✅ [笔记](07_Teleoperation/NEXUS__Perceptive_Whole-Body_Control_for_Terrain-Adaptive_Teleoperation/NEXUS__Perceptive_Whole-Body_Control_for_Terrain-Adaptive_Teleoperation.md) | 2026.09 |  | ✅ 已总结 |
| 716  | [GAE: General Action Expert for Real-Time Humanoid Teleoperation](https://arxiv.org/abs/2609.34233) | 2026.09 |  | ⏳ 待读 |
| 717  | [MATE: Multi-Agent Virtual Teleoperation Platform for Humanoid Collaboration Data Collection](https://arxiv.org/abs/2609.26520) | 2026.09 |  | ⏳ 待读 |
| 718  | [SPOT: Spatial Perception-Oriented Long-Horizon Humanoid Teleoperation](https://arxiv.org/abs/2609.07933) | 2026.09 |  | ⏳ 待读 |
| 719  | [Immersive Social Interaction with VR and LLM-Assisted Humanoids](https://arxiv.org/abs/2607.07430) | 2026.07 |  | ⏳ 待读 |
| 720  | [WT-UMI: Tactile-based Whole-Body Manipulation via Force-Supervised Contact-Aware Planning](https://arxiv.org/abs/2606.13232) | 2026.06 |  | ⏳ 待读 |
| 721  | [Domain-Adaptive Communication-Rate Optimization for Sim-to-Real Humanoid-Robot Wireless XR Teleoperation](https://arxiv.org/abs/2605.19293) | 2026.05 |  | ⏳ 待读 |
| 722  | [Real-Time Whole-Body Teleoperation of a Humanoid Robot Using IMU-Based Motion Capture with Sim2Sim and Sim2Real Validation](https://arxiv.org/abs/2605.12347) | 2026.05 |  | ⏳ 待读 |
| 723  | [BifrostUMI: Bridging Robot-Free Demonstrations and Humanoid Whole-Body Manipulation](https://arxiv.org/abs/2605.03452) | 2026.05 |  | ⏳ 待读 |
| 724  | [Leveraging VR Robot Games to Facilitate Data Collection for Embodied Intelligence Tasks](https://arxiv.org/abs/2604.16903) | 2026.04 |  | ⏳ 待读 |
| 725  | [MIRROR: Visual Motion Imitation via Real-time Retargeting and Teleoperation with Parallel Differential Inverse Kinematics](https://arxiv.org/abs/2603.23995) | 2026.03 |  | ⏳ 待读 |
| 726  | [OmniClone: Engineering a Robust, All-Rounder Whole-Body Humanoid Teleoperation System](https://arxiv.org/abs/2603.14327) | 2026.03 |  | ⏳ 待读 |
| 727  | [CaFe-TeleVision: A Coarse-to-Fine Teleoperation System with Immersive Situated Visualization for Enhanced Ergonomics](https://arxiv.org/abs/2512.14270) | 2025.12 | 🌟 | ⏳ 待读 |
| 728  | [Anticipatory and Adaptive Footstep Streaming for Teleoperated Bipedal Robots](https://arxiv.org/abs/2508.11802) | 2025.08 |  | ⏳ 待读 |
| 729  | [Effective Virtual Reality Teleoperation of an Upper-body Humanoid with Modified Task Jacobians and Relaxed Barrier Functions for Self-Collision Avoidance](https://arxiv.org/abs/2411.07534) | 2024.11 |  | ⏳ 待读 |
| 730  | [Mixed Reality Teleoperation Assistance for Direct Control of Humanoids](https://arxiv.org/abs/2411.01014) | 2024.11 |  | ⏳ 待读 |
| 594  | [Beyond Retargeting: Low-Latency and Robust Humanoid Whole-Body Teleoperation with Learned Atomic Motion Primitives](https://arxiv.org/abs/2610.07891) ✅ [笔记](07_Teleoperation/Beyond_Retargeting__Low-Latency_Robust_Humanoid_Whole-Body_Teleoperation_with_Atomic_Motion_Primitives/Beyond_Retargeting__Low-Latency_Robust_Humanoid_Whole-Body_Teleoperation_with_Atomic_Motion_Primitives.md) | 2026-10-06 |     | ✅ 已总结 |
| 329  | [CLOT: Closed-Loop Global Motion Tracking for Whole-Body Humanoid Teleoperation](https://arxiv.org/abs/2602.15060)                                             | 2026-05-17 |     | ✅ 完成 |
| 330  | [ExtremControl: Low-Latency Humanoid Teleoperation with Direct Extremity Control](https://arxiv.org/abs/2602.11321) ✅ [笔记](07_Teleoperation/ExtremControl__Low-Latency_Humanoid_Teleoperation_with_Direct_Extremity_Control/ExtremControl__Low-Latency_Humanoid_Teleoperation_with_Direct_Extremity_Control.md) | 2026-05-19 |     | ✅ 完成 |
| 331  | [TeleGate: Whole-Body Humanoid Teleoperation via Gated Expert Selection with Motion Prior](https://arxiv.org/abs/2602.09628) ✅ [笔记](07_Teleoperation/TeleGate__Whole-Body_Humanoid_Teleoperation_via_Gated_Expert_Selection_with_Motion_Prior/TeleGate__Whole-Body_Humanoid_Teleoperation_via_Gated_Expert_Selection_with_Motion_Prior.md) | 2026-05-20 |     | ✅ 完成 |
| 332  | [A Closed-Form Geometric Retargeting Solver for Upper Body Humanoid Robot Teleoperation](https://arxiv.org/abs/2602.01632) ✅ [笔记](07_Teleoperation/SEW-Mimic__Closed-Form_Geometric_Retargeting_Solver_for_Upper_Body_Humanoid_Teleoperation/SEW-Mimic__Closed-Form_Geometric_Retargeting_Solver_for_Upper_Body_Humanoid_Teleoperation.md) | 2026-05-25 |     | ✅ 完成 |
| 333  | [Learning Adaptive Neural Teleoperation for Humanoid Robots](https://arxiv.org/abs/2511.12390) ✅ [笔记](07_Teleoperation/Learning_Adaptive_Neural_Teleoperation_for_Humanoid_Robots/Learning_Adaptive_Neural_Teleoperation_for_Humanoid_Robots.md) | 2026-05-30 |     | ✅ 已总结 |
| 334  | [Development of an Intuitive GUI for Non-Expert Teleoperation of Humanoid Robots](https://arxiv.org/abs/2510.13594) ✅ [笔记](07_Teleoperation/Intuitive_GUI_for_Non-Expert_Teleoperation_of_Humanoid_Robots/Intuitive_GUI_for_Non-Expert_Teleoperation_of_Humanoid_Robots.md) | 2026-06-16 |     | ✅ 已总结 |
| 335  | [Stability-Aware Retargeting for Humanoid Multi-Contact Teleoperation](https://arxiv.org/abs/2510.04353) ✅ [笔记](07_Teleoperation/Stability-Aware_Retargeting_for_Humanoid_Multi-Contact_Teleoperation/Stability-Aware_Retargeting_for_Humanoid_Multi-Contact_Teleoperation.md) | 2026-06-16 |     | ✅ 已总结 |
| 336  | [LapSurgie: Humanoid Robots Performing Surgery via Teleoperated Handheld Laparoscopy](https://arxiv.org/abs/2510.03529) ✅ [笔记](07_Teleoperation/LapSurgie__Humanoid_Robots_Performing_Surgery_via_Teleoperated_Handheld_Laparoscopy/LapSurgie__Humanoid_Robots_Performing_Surgery_via_Teleoperated_Handheld_Laparoscopy.md) | 2026-06-23 |     | ✅ 完成 |
| 337  | [Whole-Body Bilateral Teleoperation with Multi-Stage Object Parameter Estimation for Wheeled Humanoid Locomanipulation](https://arxiv.org/abs/2508.09846)      | 2025.08 |     | ⏳ 待读 |
| 338  | [CHILD: a Whole-Body Humanoid Teleoperation System](https://arxiv.org/abs/2508.00162)                                                                          | 2025.08 |     | ⏳ 待读 |
| 339  | CHILD: Controller for Humanoid Imitation and Live Demonstration a Whole-Body Humanoid Teleoperation System                                                     | 2025.08 |     | ⏳ 待读 |
| 340  | [CLONE: Closed-Loop Whole-Body Humanoid Teleoperation for Long-Horizon Tasks](https://arxiv.org/abs/2506.08931) ✅ [笔记](07_Teleoperation/CLONE__Closed-Loop_Whole-Body_Humanoid_Teleoperation_for_Long-Horizon_Tasks/CLONE__Closed-Loop_Whole-Body_Humanoid_Teleoperation_for_Long-Horizon_Tasks.md) | 2026-07-02 |     | ✅ 已总结 |
| 341  | [Heavy lifting tasks via haptic teleoperation of a wheeled humanoid](https://arxiv.org/abs/2505.19530)                                                         | 2025.05 |     | ⏳ 待读 |
| 342  | [TeleOpBench: A Simulator-Centric Benchmark for Dual-Arm Dexterous Teleoperation](https://arxiv.org/abs/2505.12748)                                            | 2025.05 |     | ⏳ 待读 |
| 343  | [Human-Robot Collaboration for the Remote Control of Mobile Humanoid Robots](https://arxiv.org/abs/2505.05773)                                                 | 2025.05 |     | ⏳ 待读 |
| 344  | [NuExo: A Wearable Exoskeleton Covering all Upper Limb ROM for Outdoor Data Collection and Teleoperation of Humanoid Robots](https://arxiv.org/abs/2503.10554) | 2025.03 |     | ⏳ 待读 |
| 345  | [Generalizable Humanoid Manipulation with 3D Diffusion Policies](https://arxiv.org/abs/2410.10803)                                                             | 2024.10 |     | ⏳ 待读 |
| 346  | [High-Speed and Impact Resilient Teleoperation of Humanoid Robots](https://arxiv.org/abs/2409.04639v1)                                                         | 2024.09 |     | ⏳ 待读 |
| 347  | [Deep Imitation Learning for Humanoid Loco-manipulation through Human Teleoperation](https://arxiv.org/abs/2309.01952) ✅ [笔记](07_Teleoperation/TRILL__Deep_Imitation_Learning_for_Humanoid_Loco-manipulation_through_Human_Teleoperation/TRILL__Deep_Imitation_Learning_for_Humanoid_Loco-manipulation_through_Human_Teleoperation.md) | 2023.09 | 2026-09-05 | ✅ 已总结 |
| 348  | [Teleoperation of Humanoid Robots: A Survey](https://arxiv.org/abs/2301.04317)                                                                                 | 2023.01 |     | ⏳ 待读 |
| 349  | [iCub3 Avatar System: Enabling Remote Fully-Immersive Embodiment of Humanoid Robots](https://arxiv.org/abs/2203.06972)                                         | 2022.03 |     | ⏳ 待读 |
| 535  | [EgoPoser: Robust Real-Time Egocentric Pose Estimation from Sparse and Intermittent Observations Everywhere](https://arxiv.org/pdf/2308.06493) 🌟              | ECCV 2024 |     | ⏳ 待读 |
| 536  | [AvatarPoser: Articulated Full-Body Pose Tracking from Sparse Motion Sensing](https://arxiv.org/abs/2207.13784) 🌟                                             | ECCV 2022 |     | ⏳ 待读 |
| 537  | [A Mobile Robot Hand-Arm Teleoperation System by Vision and IMU](https://arxiv.org/pdf/2003.05212) 🌟                                                          | IROS 2020 |     | ⏳ 待读 |
| 555  | [Humanoid-GPT: Scaling Data and Structure for Zero-Shot Motion Tracking](https://arxiv.org/abs/2606.03985) 🌟 ✅ [笔记](07_Teleoperation/Humanoid-GPT__Scaling_Data_and_Structure_for_Zero-Shot_Motion_Tracking/Humanoid-GPT__Scaling_Data_and_Structure_for_Zero-Shot_Motion_Tracking.md) | 2026.06 | 2026-07-24 | ✅ 已总结 |
| 568  | [Teleopit: A Full-Embodiment Humanoid Teleoperation System](https://arxiv.org/abs/2608.01834) 🌟 ✅ [笔记](07_Teleoperation/Teleopit__A_Full-Embodiment_Humanoid_Teleoperation_System/Teleopit__A_Full-Embodiment_Humanoid_Teleoperation_System.md) | 2026.08 | 2026-08-14 | ✅ 已总结 |
| 578  | [Event-Based Upper-Body Humanoid Teleoperation Under Challenging Illumination](https://arxiv.org/abs/2607.29227) ✅ [笔记](07_Teleoperation/Event-Based_Upper-Body_Humanoid_Teleoperation_Under_Challenging_Illumination/Event-Based_Upper-Body_Humanoid_Teleoperation_Under_Challenging_Illumination.md) | 2026.07 | 2026-08-25 | ✅ 已总结 |
| 585  | [X-OP: Cross-Morphology Whole-Body Teleoperation via MPC Retargeting](https://arxiv.org/abs/2606.07934) ✅ [笔记](07_Teleoperation/X-OP__Cross-Morphology_Whole-Body_Teleoperation_via_MPC_Retargeting/X-OP__Cross-Morphology_Whole-Body_Teleoperation_via_MPC_Retargeting.md) | 2026.06 | 2026-09-10 | ✅ 已总结 |


### Navigation（37篇）


| #   | 论文                                                                                                                                                         | 日期      | 🌟  | 状态   |
| --- | ---------------------------------------------------------------------------------------------------------------------------------------------------------- | ------- | --- | ---- |
| 1553  | [Can NVIDIA Alpamayo2-Edge-Robotics Replace Nav2? Lessons from Testing a Vision-Language-Action Model for Indoor Navigation](https://arxiv.org/abs/2612.31680) ✅ [笔记](08_Navigation/Alpamayo2-Edge-Robotics_vs_Nav2_for_Indoor_Navigation/Alpamayo2-Edge-Robotics_vs_Nav2_for_Indoor_Navigation.md) | 2026.12 |   | ✅ 已总结 |
| 1554  | [What goals are ahead? Kerl: Kernel Mean Embedding to scale RL](https://arxiv.org/abs/2612.31531) | 2026.12 | 🌟 | ⏳ 待读 |
| 1489  | [STREAM-Nav: Two-Stage Route-Guided Generation of Whole-Body Motion for Humanoid Navigation in Dynamic Crowds](https://arxiv.org/abs/2612.21739) | 2026.12 |   | ⏳ 待读 |
| 1490  | [Learning Contact-Guided Blind Navigation for Humanoid Robots](https://arxiv.org/abs/2612.20769) | 2026.12 |   | ⏳ 待读 |
| 1491  | [RPGNav: Reference-Route Progress Guidance for Online Topological Vision-Language Navigation](https://arxiv.org/abs/2612.18229) | 2026.12 |   | ⏳ 待读 |
| 1492  | [LoopVLN: A Dual-Brain Harness Coupling Reasoning and VLA Execution Loops for Agentic Vision-and-Language Navigation](https://arxiv.org/abs/2612.08956) | 2026.12 | 🌟 | ⏳ 待读 |
| 1426  | [LoNG: Learning Unified Humanoid Locomotion, Navigation, and Gaze](https://arxiv.org/abs/2612.15247) ✅ [笔记](08_Navigation/LoNG__Learning_Unified_Humanoid_Locomotion_Navigation_and_Gaze/LoNG__Learning_Unified_Humanoid_Locomotion_Navigation_and_Gaze.md) | 2026.12 |   | ✅ 已总结 |
| 1427  | [HU2NUT: Human-Aware Humanoid Navigation Over Uneven Terrain via Hierarchical Deep Reinforcement Learning](https://arxiv.org/abs/2612.12609) | 2026.12 |   | ⏳ 待读 |
| 1372  | [RoboLINE: Learning Interaction-Aware Navigation from Egocentric Human Videos](https://arxiv.org/abs/2612.06297) | 2026.12 |   | ⏳ 待读 |
| 1373  | [ReSOAR: Towards Responsive and Self-organizing Agentic Robot Systems](https://arxiv.org/abs/2612.02952) | 2026.12 |   | ⏳ 待读 |
| 1374  | [Language-Guided Hierarchical Locomotion for Small-Scale Bipedal Robots: From Reinforcement Learning to Voice-Controlled Maze Navigation](https://arxiv.org/abs/2611.39991) | 2026.11 |   | ⏳ 待读 |
| 1375  | [EmbodiedBrain: 3D Visual Harness for Embodied Agents](https://arxiv.org/abs/2611.39655) | 2026.11 |   | ⏳ 待读 |
| 1376  | [Beyond Decoupled Control: Rethinking Whole-Body Navigation for Humanoid Robots](https://arxiv.org/abs/2611.37799) | 2026.11 |   | ⏳ 待读 |
| 1377  | [Latent Safety Filtering for Humanoid Locomotion Using Hamilton-Jacobi Reachability](https://arxiv.org/abs/2611.36684) | 2026.11 |   | ⏳ 待读 |
| 1308  | [What Must a Model Tell a Planner? Outcome Interfaces for Risk-Aware Planning After Robot Damage](https://arxiv.org/abs/2611.27939) ✅ [笔记](08_Navigation/What_Must_a_Model_Tell_a_Planner__Outcome_Interfaces_for_Risk-Aware_Planning_After_Robot_Damage/What_Must_a_Model_Tell_a_Planner__Outcome_Interfaces_for_Risk-Aware_Planning_After_Robot_Damage.md) | 2026.11 |   | ✅ 已总结 |
| 1309  | [NavRSI: Recursive Harness Self-Improvement for Vision-and-Language Navigation](https://arxiv.org/abs/2611.27499) | 2026.11 |   | ⏳ 待读 |
| 1269  | [X-Nav Technical Report: Real-World Long-Horizon Indoor-to-Outdoor Navigation on a Humanoid Robot](https://arxiv.org/abs/2611.17598) | 2026.11 |  | ⏳ 待读 |
| 1233  | [LHNav: Long-Horizon Humanoid Navigation via Multirate Coordination and Physics-Grounded Action Data](https://arxiv.org/abs/2611.12136) ✅ [笔记](08_Navigation/LHNav__Long-Horizon_Humanoid_Navigation_via_Multirate_Coordination_and_Physics-Grounded_Action_Data/LHNav__Long-Horizon_Humanoid_Navigation_via_Multirate_Coordination_and_Physics-Grounded_Action_Data.md) | 2026.11 |  | ✅ 已总结 |
| 1234  | [HINT-VLM: Humanoid Interactive Navigation over Rough Terrain with Embodiment-Grounded Vision-Language Model](https://arxiv.org/abs/2611.11665) | 2026.11 |  | ⏳ 待读 |
| 1235  | [Learning Humanoid Navigation from Human Data](https://arxiv.org/abs/2604.00416) | 2026.04 |  | ⏳ 待读 |
| 1195  | [Caging Vision-Language Navigation for Legged Robots via Barrier-Certified Safety Architecture](https://arxiv.org/abs/2611.04972) ✅ [笔记](08_Navigation/Caging_Vision-Language_Navigation_for_Legged_Robots_via_Barrier-Certified_Safety_Architecture/Caging_Vision-Language_Navigation_for_Legged_Robots_via_Barrier-Certified_Safety_Architecture.md) | 2026.11 |  | ✅ 已总结 |
| 1162  | [Adaptive Traversal Tubes for Posture-Aware Navigation of Bipedal Humanoids](https://arxiv.org/abs/2610.27688) ✅ [笔记](08_Navigation/Adaptive_Traversal_Tubes_for_Posture-Aware_Navigation_of_Bipedal_Humanoids/Adaptive_Traversal_Tubes_for_Posture-Aware_Navigation_of_Bipedal_Humanoids.md) | 2026.10 | 🌟 | ✅ 已总结 |
| 706  | [What the Elevation Map Cannot See: Semantic-Aware Locomotion and Execution-Aware Navigation for Humanoid Robot](https://arxiv.org/abs/2610.07396) ✅ [笔记](08_Navigation/What_the_Elevation_Map_Cannot_See__Semantic-Aware_Locomotion_and_Execution-Aware_Navigation/What_the_Elevation_Map_Cannot_See__Semantic-Aware_Locomotion_and_Execution-Aware_Navigation.md) | 2026.10 |  | ✅ 已总结 |
| 707  | [DODGER: Safety-Guided Reinforcement Learning for Robot Navigation Among Dynamic Obstacles](https://arxiv.org/abs/2609.38873) | 2026.09 |  | ⏳ 待读 |
| 708  | [Learning Safe Humanoid Navigation from Reduced Order Models](https://arxiv.org/abs/2609.19272) | 2026.09 |  | ⏳ 待读 |
| 709  | [RAVEN: Reinforcement-Adaptive Visibility-Graph Planning for Robust Humanoid Navigation with Collision-Free MPC](https://arxiv.org/abs/2607.15701) | 2026.07 |  | ⏳ 待读 |
| 710  | [LP-NavOA: Integrated Local Navigation and Obstacle Avoidance for Humanoid Robots under Limited Perception](https://arxiv.org/abs/2606.23249) | 2026.06 |  | ⏳ 待读 |
| 711  | [Learning to Evolve: Multi-modal Interactive Fields for Robust Humanoid Navigation in Dynamic Environments](https://arxiv.org/abs/2605.21935) | 2026.05 |  | ⏳ 待读 |
| 712  | [Action Agent: Agentic Video Generation Meets Flow-Constrained Diffusion](https://arxiv.org/abs/2605.01477) | 2026.05 |  | ⏳ 待读 |
| 713  | [EmoBipedNav: Emotion-aware Social Navigation for Bipedal Robots with Deep Reinforcement Learning](https://arxiv.org/abs/2503.12538) | 2025.03 |  | ⏳ 待读 |
| 595  | [TAPNAV: Humanoid Navigation through Tactile Active Perception](https://arxiv.org/abs/2610.10748) ✅ [笔记](08_Navigation/TAPNAV__Humanoid_Navigation_through_Tactile_Active_Perception/TAPNAV__Humanoid_Navigation_through_Tactile_Active_Perception.md) | 2026-10-07 |     | ✅ 已总结 |
| 350  | [EgoActor: Grounding Task Planning into Spatial-aware Egocentric Actions for Humanoid Robots via Visual-Language Models](https://arxiv.org/abs/2602.04515) ✅ [笔记](08_Navigation/EgoActor__Grounding_Task_Planning_into_Spatial-aware_Egocentric_Actions_for_Hum/EgoActor__Grounding_Task_Planning_into_Spatial-aware_Egocentric_Actions_for_Hum.md) | 2026.02 |     | ✅ 完成 |
| 351  | [FocusNav: Spatial Selective Attention with Waypoint Guidance for Humanoid Local Navigation](https://arxiv.org/abs/2601.12790) ✅ [笔记](08_Navigation/FocusNav__Spatial_Selective_Attention_with_Waypoint_Guidance_for_Humanoid_Local/FocusNav__Spatial_Selective_Attention_with_Waypoint_Guidance_for_Humanoid_Local.md) | 2026-05-19 |     | ✅ 完成 |
| 352  | [STATE-NAV: Stability-Aware Traversability Estimation for Bipedal Navigation on Rough Terrain](https://arxiv.org/abs/2506.01046) ✅ [笔记](08_Navigation/STATE-NAV__Stability-Aware_Traversability_Estimation_for_Bipedal_Navigation_on_Rough_Terrain/STATE-NAV__Stability-Aware_Traversability_Estimation_for_Bipedal_Navigation_on_Rough_Terrain.md) | 2026-05-20 |     | ✅ 完成 |
| 353  | [Thinking in 360: Humanoid Visual Search in the Wild](https://arxiv.org/abs/2511.20351) ✅ [笔记](08_Navigation/Thinking_in_360__Humanoid_Visual_Search_in_the_Wild/Thinking_in_360__Humanoid_Visual_Search_in_the_Wild.md) | 2026-05-26 |     | ✅ 完成 |
| 354  | [Quantum deep reinforcement learning for humanoid robot navigation task](https://arxiv.org/abs/2509.11388) ✅ [笔记](08_Navigation/Quantum_Deep_RL_for_Humanoid_Robot_Navigation/Quantum_Deep_RL_for_Humanoid_Robot_Navigation.md) | 2025.09 |     | ✅ 完成 |
| 355  | [LookOut: Real-World Humanoid Egocentric Navigation](https://arxiv.org/abs/2508.14466) ✅ [笔记](08_Navigation/LookOut__Real-World_Humanoid_Egocentric_Navigation/LookOut__Real-World_Humanoid_Egocentric_Navigation.md) | 2026-06-17 |     | ✅ 已总结 |
| 356  | [INTENTION: Inferring Tendencies of Humanoid Robot Motion Through Interactive Intuition and Grounded VLM](https://arxiv.org/abs/2508.04931) ✅ [笔记](08_Navigation/INTENTION__Inferring_Tendencies_of_Humanoid_Robot_Motion_Through_Interactive_Int/INTENTION__Inferring_Tendencies_of_Humanoid_Robot_Motion_Through_Interactive_Int.md) | 2025.08 |     | ✅ 已总结 |
| 357  | [Hand-Eye Autonomous Delivery: Learning Humanoid Navigation, Locomotion and Reaching](https://arxiv.org/abs/2508.03068)                                    | 2025.08 |     | ⏳ 待读 |
| 358  | [Humanoid Occupancy: Enabling A Generalized Multimodal Occupancy Perception System on Humanoid Robots](https://arxiv.org/abs/2507.20217)                    | 2025.07 |     | ⏳ 待读 |
| 359  | LOVON: Legged Open-Vocabulary Object Navigator                                                                                                             | 2025.07 |     | ⏳ 待读 |
| 360  | [RL with Data Bootstrapping for Dynamic Subgoal Pursuit in Humanoid Robot Navigation](https://arxiv.org/abs/2506.02206)                                    | 2025.06 |     | ⏳ 待读 |
| 361  | [HumanoidPano: Hybrid Spherical Panoramic-LiDAR Cross-Modal Perception for Humanoid Robots](https://arxiv.org/abs/2503.09010) ✅ [笔记](08_Navigation/HumanoidPano__Hybrid_Spherical_Panoramic-LiDAR_Cross-Modal_Perception/HumanoidPano__Hybrid_Spherical_Panoramic-LiDAR_Cross-Modal_Perception.md) | 2025.03 |     | ✅ 已总结 |
| 362  | [NaVILA: Legged Robot Vision-Language-Action Model for Navigation](https://arxiv.org/abs/2412.04453)                                                       | 2024.12 |     | ⏳ 待读 |
| 363  | [ARMOR: Egocentric Perception for Humanoid Robot Collision Avoidance and Motion Planning](https://arxiv.org/abs/2412.00396) ✅ [笔记](08_Navigation/ARMOR__Egocentric_Perception_for_Humanoid_Robot_Collision_Avoidance/ARMOR__Egocentric_Perception_for_Humanoid_Robot_Collision_Avoidance.md) | 2024.12 |     | ✅ 已总结 |
| 364  | [NoMaD: Goal Masked Diffusion Policies for Navigation and Exploration](https://arxiv.org/abs/2310.07896) ✅ [笔记](08_Navigation/NoMaD__Goal_Masked_Diffusion_Policies_for_Navigation_and_Exploration/NoMaD__Goal_Masked_Diffusion_Policies_for_Navigation_and_Exploration.md) | 2023.10 |     | ✅ 已总结 |
| 365  | [Gallant: Voxel Grid-based Humanoid Locomotion and Local-navigation across 3D Constrained Terrains](https://arxiv.org/abs/2511.14625) ✅ [笔记](08_Navigation/Gallant__Voxel_Grid-based_Humanoid_Locomotion_and_Local-navigation_across_3D_Constrained_Terrains/Gallant__Voxel_Grid-based_Humanoid_Locomotion_and_Local-navigation_across_3D_Constrained_Terrains.md) | 2025-11-18 |  | ✅ 已总结 |
| 366  | [Learning Social Navigation from Positive and Negative Demonstrations and Rule-Based Specifications](https://arxiv.org/abs/2508.06779) | 2025.08 |  | ⏳ 待读 |
| 367  | [NavDP: Learning Sim-to-Real Navigation Diffusion Policy with Privileged Information Guidance](https://arxiv.org/abs/2505.08712) | 2025.05 |  | ⏳ 待读 |
| 368  | [LOVON: Legged Open-Vocabulary Object Navigator](https://arxiv.org/abs/2507.06747) ✅ [笔记](08_Navigation/LOVON__Legged_Open-Vocabulary_Object_Navigator/LOVON__Legged_Open-Vocabulary_Object_Navigator.md) | 2025-07-09 |  | ✅ 已总结 |
| 369  | [GuideWalk: Learning Unified Autonomous Navigation and Locomotion for Humanoid Robots across Versatile Terrains](https://arxiv.org/abs/2606.10449) ✅ [笔记](08_Navigation/GuideWalk__Learning_Unified_Autonomous_Navigation_and_Locomotion_for_Humanoid/GuideWalk__Learning_Unified_Autonomous_Navigation_and_Locomotion_for_Humanoid.md) | 2026-06-09 |  | ✅ 已总结 |
| 579  | [HumanoidVLN: A Physics-Grounded Simulator and Benchmark for Vision-Language Navigation Across Diverse Humanoid Embodiments](https://arxiv.org/abs/2608.12860) ✅ [笔记](08_Navigation/HumanoidVLN__Physics-Grounded_Simulator_and_Benchmark_for_Vision-Language_Navigation/HumanoidVLN__Physics-Grounded_Simulator_and_Benchmark_for_Vision-Language_Navigation.md) | 2026-08-13 | 2026-08-26 | ✅ 已总结 |
| 584  | [EgoNav: Bridging Learned Waypoints and Geometry-Aware Local Control for Robust Indoor Navigation](https://arxiv.org/abs/2608.25642) ✅ [笔记](08_Navigation/EgoNav__Bridging_Learned_Waypoints_and_Geometry-Aware_Local_Control/EgoNav__Bridging_Learned_Waypoints_and_Geometry-Aware_Local_Control.md) | 2026-08-26 | 2026-09-06 | ✅ 已总结 |
| 586  | [TANGO: Humanoid Navigation in Cluttered Environments with a Whole-Body Vision-Language-Action Model](https://arxiv.org/abs/2609.09158) ✅ [笔记](08_Navigation/TANGO__Whole-Body_Vision-Language_Navigation_in_Cluttered_Environments/TANGO__Whole-Body_Vision-Language_Navigation_in_Cluttered_Environments.md) | 2026-09-08 | 2026-09-11 | ✅ 已总结 |


### State Estimation（28篇）


| #   | 论文                                                                                                                                       | 日期      | 🌟  | 状态   |
| --- | ---------------------------------------------------------------------------------------------------------------------------------------- | ------- | --- | ---- |
| 1555  | [Fine-Tuning World Models Without Losing Their Sense of External Forces](https://arxiv.org/abs/2612.38820) ✅ [笔记](09_State_Estimation/Fine-Tuning_World_Models_Without_Losing_Their_Sense_of_External_Forces/Fine-Tuning_World_Models_Without_Losing_Their_Sense_of_External_Forces.md) | 2026.12 |   | ✅ 已总结（原文已核验） |
| 1493  | [PRED: Proprioception-Aware Event-Stream Decomposition for Independently Moving Objects Segmentation and Forecasting on Humanoids](https://arxiv.org/abs/2612.23708) | 2026.12 |   | ⏳ 待读 |
| 1494  | [PINE: Learning Humanoid State Estimation from Collocation Points under Physical Constraints](https://arxiv.org/abs/2612.18951) | 2026.12 |   | ⏳ 待读 |
| 1495  | [A Non-Visual, Ego-Centric Predictive World Model for RoboCup Soccer Games](https://arxiv.org/abs/2612.13376) | 2026.12 |   | ⏳ 待读 |
| 1310  | [HumanoidPose: Monocular 3D Pose Estimation for Humanoid Robots](https://arxiv.org/abs/2611.27181) ✅ [笔记](09_State_Estimation/HumanoidPose__Monocular_3D_Pose_Estimation_for_Humanoid_Robots/HumanoidPose__Monocular_3D_Pose_Estimation_for_Humanoid_Robots.md) | 2026.11 |   | ✅ 已总结 |
| 1236  | [A Unified Inertial Encoder for Human and Humanoid Motion](https://arxiv.org/abs/2611.10137) ✅ [笔记](09_State_Estimation/A_Unified_Inertial_Encoder_for_Human_and_Humanoid_Motion/A_Unified_Inertial_Encoder_for_Human_and_Humanoid_Motion.md) | 2026.11 |  | ✅ 已总结 |
| 1163  | [Vision as Proprioception: Estimating Humanoid Robot Pose from Video](https://arxiv.org/abs/2610.25288) ✅ [笔记](09_State_Estimation/Vision_as_Proprioception__Estimating_Humanoid_Robot_Pose_from_Video/Vision_as_Proprioception__Estimating_Humanoid_Robot_Pose_from_Video.md) | 2026.10 | 🌟 | ✅ 已总结 |
| 699  | [PRIMO: Prior-Informed Odometry from Human-Motion Tracking for Humanoid Robots](https://arxiv.org/abs/2609.23610) ✅ [笔记](09_State_Estimation/PRIMO__Prior-Informed_Odometry_from_Human-Motion_Tracking_for_Humanoid_Robots/PRIMO__Prior-Informed_Odometry_from_Human-Motion_Tracking_for_Humanoid_Robots.md) | 2026.09 | 🌟 | ✅ 已总结 |
| 700  | [A Multimodal Label Forecasting Method for Aperiodic Visuo-Motor Time Series](https://arxiv.org/abs/2609.07930) ✅ [笔记](09_State_Estimation/A_Multimodal_Label_Forecasting_Method_for_Aperiodic_Visuo-Motor_Time_Series/A_Multimodal_Label_Forecasting_Method_for_Aperiodic_Visuo-Motor_Time_Series.md) | 2026.09 |  | ✅ 已总结 |
| 701  | [FOCUS: Foot Observation Confidence for Robust Humanoid Proprioceptive Odometry](https://arxiv.org/abs/2609.02222) ✅ [笔记](09_State_Estimation/FOCUS__Foot_Observation_Confidence_for_Robust_Humanoid_Proprioceptive_Odometry/FOCUS__Foot_Observation_Confidence_for_Robust_Humanoid_Proprioceptive_Odometry.md) | 2026.09 |  | ✅ 已总结（原文已核验） |
| 702  | [Proprioceptive-visual correspondence enables self-other distinction in humanoid robots](https://arxiv.org/abs/2606.13222) ✅ [笔记](09_State_Estimation/Proprioceptive-Visual_Correspondence_Enables_Self-Other_Distinction_in_Humanoid_Robots/Proprioceptive-Visual_Correspondence_Enables_Self-Other_Distinction_in_Humanoid_Robots.md) | 2026.06 |  | ✅ 已总结 |
| 703  | [CoCo-InEKF: State Estimation with Learned Contact Covariances in Dynamic, Contact-Rich Scenarios](https://arxiv.org/abs/2605.15122) | 2026.05 |  | ⏳ 待读 |
| 704  | [SixthSense: Task-Agnostic Proprioception-Only Whole-Body Wrench Estimation for Humanoids](https://arxiv.org/abs/2605.01427) | 2026.05 |  | ⏳ 待读 |
| 705  | [Standing Tall: Sim to Real Fall Classification and Lead Time Prediction for Bipedal Robots](https://arxiv.org/abs/2506.01141) | 2025.06 |  | ⏳ 待读 |
| —    | [Iterated Invariant EKF for Quadruped Robot Odometry](https://arxiv.org/abs/2604.15449) ✅ [笔记](09_State_Estimation/Iterated_Invariant_EKF_for_Quadruped_Robot_Odometry/Iterated_Invariant_EKF_for_Quadruped_Robot_Odometry.md) | 2026-04-16 | 2026-08-16 | ✅ 已总结 |
| —    | [OCELOT: Odometry and Contact Estimation for Legged Robots](https://arxiv.org/abs/2605.21863) ✅ [笔记](09_State_Estimation/OCELOT__Odometry_and_Contact_Estimation_for_Legged_Robots/OCELOT__Odometry_and_Contact_Estimation_for_Legged_Robots.md) | 2026-05-21 | 2026-08-05 | ✅ 已总结 |
| —    | [PRIME: Physically-consistent Robotic Inertial and Motion Estimation for Legged and Humanoid Robots](https://arxiv.org/abs/2605.17681) ✅ [笔记](09_State_Estimation/PRIME__Physically-consistent_Robotic_Inertial_and_Motion_Estimation/PRIME__Physically-consistent_Robotic_Inertial_and_Motion_Estimation.md) | 2026-05-17 | 2026-08-27 | ✅ 已总结 |
| 543  | [Learning Contact Representation for Leg Odometry](https://arxiv.org/abs/2606.05501) ✅ [笔记](09_State_Estimation/Learning_Contact_Representation_for_Leg_Odometry/Learning_Contact_Representation_for_Leg_Odometry.md) | 2026-06-03 |     | ✅ 已总结 |
| 539  | [Adaptive Invariant Extended Kalman Filter for Legged Robot State Estimation](https://arxiv.org/abs/2510.16755) ✅ [笔记](09_State_Estimation/Adaptive_Invariant_Extended_Kalman_Filter_for_Legged_Robot_State_Estimation/Adaptive_Invariant_Extended_Kalman_Filter_for_Legged_Robot_State_Estimation.md) | 2025.10 |     | ✅ 已总结 |
| 368  | [AutoOdom: Learning Auto-regressive Proprioceptive Odometry for Legged Locomotion](https://arxiv.org/abs/2511.18857) ✅ [笔记](09_State_Estimation/AutoOdom__Learning_Auto-regressive_Proprioceptive_Odometry_for_Legged_Locomotio/AutoOdom__Learning_Auto-regressive_Proprioceptive_Odometry_for_Legged_Locomotio.md)                     | 2025.11 |     | ✅ 完成 |
| 369  | [InEKFormer: A Hybrid State Estimator for Humanoid Robots](https://arxiv.org/abs/2511.16306) ✅ [笔记](09_State_Estimation/InEKFormer__A_Hybrid_State_Estimator_for_Humanoid_Robots/InEKFormer__A_Hybrid_State_Estimator_for_Humanoid_Robots.md)                                             | 2025.11 |     | ✅ 完成 |
| 370  | [Physics-Informed Neural Networks with Unscented Kalman Filter for Sensorless Joint Torque Estimation](https://arxiv.org/abs/2507.10105) ✅ [笔记](09_State_Estimation/Physics-Informed_Neural_Networks_with_UKF_for_Sensorless_Joint_Torque_Estimation/Physics-Informed_Neural_Networks_with_UKF_for_Sensorless_Joint_Torque_Estimation.md) | 2025.07 |     | ✅ 完成 |
| 371  | [An Empirical Evaluation of Four Off-the-Shelf Proprietary Visual-Inertial Odometry Systems](https://arxiv.org/abs/2207.06780) ✅ [笔记](09_State_Estimation/An_Empirical_Evaluation_of_Four_Off-the-Shelf_Proprietary_VIO_Systems/An_Empirical_Evaluation_of_Four_Off-the-Shelf_Proprietary_VIO_Systems.md) | 2026-05-27 |     | ✅ 完成 |
| 372  | [Contact-Aided Invariant Extended Kalman Filtering for Robot State Estimation](https://arxiv.org/abs/1904.09251) ✅ [笔记](09_State_Estimation/Contact-Aided_Invariant_EKF_for_Legged_Robots/Contact-Aided_Invariant_EKF_for_Legged_Robots.md) | 2019.04 |     | ✅ 完成 |
| 373  | [Legged Robot State-Estimation Through Combined Forward Kinematic and Preintegrated Contact Factors](https://arxiv.org/abs/1712.05873) ✅ [笔记](09_State_Estimation/Legged_Robot_State-Estimation_via_Forward_Kinematic_and_Preintegrated_Contact_Factors/Legged_Robot_State-Estimation_via_Forward_Kinematic_and_Preintegrated_Contact_Factors.md)   | 2017.05 |     | ✅ 完成 |
| 374  | [The invariant extended Kalman filter as a stable observer](https://arxiv.org/abs/1410.1465) ✅ [笔记](09_State_Estimation/The_Invariant_Extended_Kalman_Filter_as_a_Stable_Observer/The_Invariant_Extended_Kalman_Filter_as_a_Stable_Observer.md) | 2014.10 | 2026-06-25 | ✅ 已总结 |
| —    | [GAIT: Legged Robot Proprioceptive State Estimation with Attention over Inertial-Leg Tokens](https://arxiv.org/abs/2606.14160) ✅ [笔记](09_State_Estimation/GAIT__Legged_Robot_Proprioceptive_State_Estimation_with_Attention_over_Inertia/GAIT__Legged_Robot_Proprioceptive_State_Estimation_with_Attention_over_Inertia.md) | 2026.06 | 2026-07-04 | ✅ 已总结 |
| 285  | [Proprioceptive Invariant State Estimation for Humanoid Robots on Non-Inertial Ground](https://arxiv.org/abs/2606.19512) ✅ [笔记](09_State_Estimation/Proprioceptive_Invariant_State_Estimation_for_Humanoid_Robots_on_Non-Inertial_Ground/Proprioceptive_Invariant_State_Estimation_for_Humanoid_Robots_on_Non-Inertial_Ground.md) | 2026-06-17 | 2026-07-15 | ✅ 已总结 |
| 587  | [KILVO: Kinematic-Inertial-LiDAR-Visual Odometry with Robust Multimodal Adaptation for Humanoid Robots](https://arxiv.org/abs/2608.05647) ✅ [笔记](09_State_Estimation/KILVO__Kinematic-Inertial-LiDAR-Visual_Odometry_for_Humanoid_Robots/KILVO__Kinematic-Inertial-LiDAR-Visual_Odometry_for_Humanoid_Robots.md) | 2026-08-06 | 2026-09-12 | ✅ 已总结 |
| 375  | GTSAM: Factor graphs for Sensor Fusion in Robotics                                                                                       | -       |     | ⏳ 待读 |
| 376  | [Kimera: an Open-Source Library for Real-Time Metric-Semantic Localization and Mapping](https://arxiv.org/abs/1910.02490) ✅ [笔记](09_State_Estimation/Kimera__Open-Source_Library_for_Real-Time_Metric-Semantic_Localization_and_Mapping/Kimera__Open-Source_Library_for_Real-Time_Metric-Semantic_Localization_and_Mapping.md) | 2019-10-06 | 🌟 | ✅ 已总结 |
| 377  | [ORB-SLAM3: An Accurate Open-Source Library for Visual, Visual-Inertial and Multi-Map SLAM](https://arxiv.org/abs/2007.11898) ✅ [笔记](09_State_Estimation/ORB-SLAM3__Visual_Visual-Inertial_and_Multi-Map_SLAM/ORB-SLAM3__Visual_Visual-Inertial_and_Multi-Map_SLAM.md) | 2020-07-23 | 🌟 | ✅ 已总结 |
| 378  | VINS-Fusion: An optimization-based multi-sensor state estimator | - |  | ⏳ 待读 |


### Sim-to-Real（27篇）


| #   | 论文                                                                                                                                             | 日期      | 🌟  | 状态   |
| --- | ---------------------------------------------------------------------------------------------------------------------------------------------- | ------- | --- | ---- |
| 1556  | [ReTone: Online Joint Impedance Adaptation for Any Frozen Humanoid Motion Tracker](https://arxiv.org/abs/2612.38709) ✅ [笔记](10_Sim-to-Real/ReTone__Online_Joint_Impedance_Adaptation_for_Any_Frozen_Humanoid_Motion_Tracker/ReTone__Online_Joint_Impedance_Adaptation_for_Any_Frozen_Humanoid_Motion_Tracker.md) | 2026.12 | 🌟 | ✅ 已总结 |
| 1557  | [Certified Exciting Trajectories to Identify the Limbs of a Full-Size Humanoid for Sim-to-Real Imitation](https://arxiv.org/abs/2612.33252) | 2026.12 |   | ⏳ 待读 |
| 1558  | [ShadowMimic: Frozen Proprioceptive Dynamics for Humanoid Motion Tracking and Structured Hardware Adaptation](https://arxiv.org/abs/2612.29589) | 2026.12 |   | ⏳ 待读 |
| 1496  | [URA: Universal Real-World Adaptation for Humanoid Motion Tracking in Minutes](https://arxiv.org/abs/2612.29055) | 2026.12 |   | ⏳ 待读 |
| 1497  | [World-Model-Based System Identification and Adaptive Humanoid Control](https://arxiv.org/abs/2612.25700) | 2026.12 |   | ⏳ 待读 |
| 1498  | [RoboRAS: A Unified Calibration and Domain Randomization System for Zero-Shot Sim-to-Real](https://arxiv.org/abs/2612.12589) | 2026.12 |   | ⏳ 待读 |
| 1428  | [AgentMimic: Cross-Embodiment Transfer for Humanoid Whole-Body Control with Agentic Weight Editing](https://arxiv.org/abs/2612.12289) ✅ [笔记](10_Sim-to-Real/AgentMimic__Cross-Embodiment_Transfer_for_Humanoid_Whole-Body_Control_with_Agentic_Weight_Editing/AgentMimic__Cross-Embodiment_Transfer_for_Humanoid_Whole-Body_Control_with_Agentic_Weight_Editing.md) | 2026.12 |   | ✅ 已总结 |
| 1378  | [What Matters for Sim-to-Real Locomotion on Your Newly Built Humanoid](https://arxiv.org/abs/2612.03747) ✅ [笔记](10_Sim-to-Real/What_Matters_for_Sim-to-Real_Locomotion_on_Your_Newly_Built_Humanoid/What_Matters_for_Sim-to-Real_Locomotion_on_Your_Newly_Built_Humanoid.md) | 2026.12 | 🌟 | ✅ 已总结 |
| 1379  | [SplatSlopes: A Real2Sim2Real RGB-D Test-Time Training Framework for Humanoid Locomotion on Challenging Terrain](https://arxiv.org/abs/2612.03074) | 2026.12 |   | ⏳ 待读 |
| 1311  | [Beyond Domain Randomization: Real-World Policy Adaptation in Learned Dynamics for Legged Robots](https://arxiv.org/abs/2611.30784) | 2026.11 |   | ⏳ 待读 |
| 1270  | [Towards Probabilistically Safe Reinforcement Learning: Theory and Deployment on Humanoid and Aerial Robots](https://arxiv.org/abs/2611.19616) [笔记](10_Sim-to-Real/Towards_Probabilistically_Safe_Reinforcement_Learning/Towards_Probabilistically_Safe_Reinforcement_Learning.md) | 2026.11 |  | ✅ 已总结 |
| 1237  | [Reading the Table: Sim-to-Real Game State Detection for the Chef's Hat Card Game](https://arxiv.org/abs/2611.15524) | 2026.11 |  | ⏳ 待读 |
| 1190  | [Delay Randomization Widens the Delay Margin of Learned Humanoid Motion Trackers](https://arxiv.org/abs/2610.32277) ✅ [笔记](10_Sim-to-Real/Delay_Randomization_Widens_the_Delay_Margin_of_Learned_Humanoid_Motion_Trackers/Delay_Randomization_Widens_the_Delay_Margin_of_Learned_Humanoid_Motion_Trackers.md) | 2026.10 |  | ✅ 已总结 |
| 1127  | [Contact-UAN: Unsupervised Actuator Networks as a Residual World Model for Humanoid Control](https://arxiv.org/abs/2610.18991) ✅ [笔记](10_Sim-to-Real/Contact-UAN__Unsupervised_Actuator_Networks_as_a_Residual_World_Model/Contact-UAN__Unsupervised_Actuator_Networks_as_a_Residual_World_Model.md) | 2026.10 |  | ✅ 已总结 |
| 692  | [Informationally Decoupled Trajectory Design for Sim-to-Real System Identification](https://arxiv.org/abs/2610.10905) ✅ [笔记](10_Sim-to-Real/IDTD__Informationally_Decoupled_Trajectory_Design_for_Sim-to-Real_System_Identification/IDTD__Informationally_Decoupled_Trajectory_Design_for_Sim-to-Real_System_Identification.md) | 2026.10 |  | ✅ 已总结 |
| 693  | [Bundled Contact Gradients: Stabilizing Differentiable Simulation for Deployable Dynamic Tasks](https://arxiv.org/abs/2609.30951) ✅ [笔记](10_Sim-to-Real/Bundled_Contact_Gradients__Stabilizing_Differentiable_Simulation_for_Deployable_Dynamic_Tasks/Bundled_Contact_Gradients__Stabilizing_Differentiable_Simulation_for_Deployable_Dynamic_Tasks.md) | 2026.09 |  | ✅ 已总结 |
| 694  | [Online Sim-to-Real Adaptation via Closed-Loop System Modeling](https://arxiv.org/abs/2609.28878) | 2026.09 |  | ⏳ 待读 |
| 695  | [asRoBallet: Closing the Sim2Real Gap via Friction-Aware Reinforcement Learning for Underactuated Spherical Dynamics](https://arxiv.org/abs/2604.24916) | 2026.04 |  | ⏳ 待读 |
| 696  | [AGILE: A Comprehensive Workflow for Humanoid Loco-Manipulation Learning](https://arxiv.org/abs/2603.20147) | 2026.03 |  | ⏳ 待读 |
| 697  | [Sim-to-Real Transfer in Deep Reinforcement Learning for Bipedal Locomotion](https://arxiv.org/abs/2511.06465) | 2025.11 |  | ⏳ 待读 |
| 698  | [Achieving Precise and Reliable Locomotion with Differentiable Simulation-Based System Identification](https://arxiv.org/abs/2508.04696) | 2025.08 |  | ⏳ 待读 |
| —    | [Bridging the Sim-to-Real Gap in Parallel-Link Leg Mechanisms via Simulator-Side Dynamics Normalization](https://arxiv.org/abs/2608.01697) ✅ [笔记](10_Sim-to-Real/Bridging_the_Sim-to-Real_Gap_in_Parallel-Link_Leg_Mechanisms/Bridging_the_Sim-to-Real_Gap_in_Parallel-Link_Leg_Mechanisms.md) | 2026-08-03 | 2026-08-17 | ✅ 已总结 |
| 588  | [World Translation: Minimizing Sim-to-Real Gap with Backward Dynamics Extraction and Unpaired Domain Translation](https://arxiv.org/abs/2607.18154) ✅ [笔记](10_Sim-to-Real/World_Translation__Minimizing_Sim-to-Real_Gap_via_Backward_Dynamics_Extraction/World_Translation__Minimizing_Sim-to-Real_Gap_via_Backward_Dynamics_Extraction.md) | 2026-07-20 | 2026-09-13 | ✅ 已总结 |
| —    | [Actuator Reality Shaping for Zero-Shot Sim-to-Real Robot Learning](https://arxiv.org/abs/2607.02205) ✅ [笔记](10_Sim-to-Real/Actuator_Reality_Shaping_for_Zero-Shot_Sim-to-Real_Robot_Learning/Actuator_Reality_Shaping_for_Zero-Shot_Sim-to-Real_Robot_Learning.md) | 2026-07-02 | 2026-08-06 | ✅ 已总结 |
| —    | [FADA: Few-Shot Domain Adaptation via Dynamics Alignment for Humanoid Control](https://arxiv.org/abs/2606.28476) ✅ [笔记](10_Sim-to-Real/FADA__Few-Shot_Domain_Adaptation_via_Dynamics_Alignment_for_Humanoid_Control/FADA__Few-Shot_Domain_Adaptation_via_Dynamics_Alignment_for_Humanoid_Control.md) | 2026-06-26 |     | ✅ 已总结 |
| 551  | [Simulator Adaptation for Sim-to-Real Learning of Legged Locomotion via Proprioceptive Distribution Matching](https://arxiv.org/abs/2604.11090) ✅ [笔记](10_Sim-to-Real/Simulator_Adaptation_via_Proprioceptive_Distribution_Matching/Simulator_Adaptation_via_Proprioceptive_Distribution_Matching.md) | 2026-04-13 |     | ✅ 已总结 |
| 540  | [HALO: Closing Sim-to-Real Gap for Heavy-loaded Humanoid Agile Motion Skills via Differentiable Simulation](https://arxiv.org/abs/2603.15084) ✅ [笔记](10_Sim-to-Real/HALO_Closing_Sim-to-Real_Gap_for_Heavy-loaded_Humanoid_Agile_Motion/HALO_Closing_Sim-to-Real_Gap_for_Heavy-loaded_Humanoid_Agile_Motion.md) | 2026.03 |     | ✅ 已总结 |
| 379  | [RAPT: Model-Predictive Out-of-Distribution Detection and Failure Diagnosis for Sim-to-Real Humanoid Robots](https://arxiv.org/abs/2602.01515) | 2026.02 |     | ✅ 完成 |
| 380  | [Towards Bridging the Gap between Large-Scale Pretraining and Efficient Finetuning for Humanoid Control](https://arxiv.org/abs/2601.21363)     | 2026-05-19 |     | ✅ 完成 |
| 381  | [PolySim: Bridging the Sim-to-Real Gap for Humanoid Control via Multi-Simulator Dynamics Randomization](https://arxiv.org/abs/2510.01708) ✅ [笔记](10_Sim-to-Real/PolySim__Bridging_the_Sim-to-Real_Gap_for_Humanoid_Control_via_Multi-Simulato/PolySim__Bridging_the_Sim-to-Real_Gap_for_Humanoid_Control_via_Multi-Simulato.md) | 2026-05-20 |     | ✅ 已总结 |
| 382  | [Contrastive Representation Learning for Robust Sim-to-Real Transfer of Adaptive Humanoid Locomotion](https://arxiv.org/abs/2509.12858) ✅ [笔记](10_Sim-to-Real/Contrastive_Representation_Learning_for_Adaptive_Humanoid_Locomotion/Contrastive_Representation_Learning_for_Adaptive_Humanoid_Locomotion.md) | 2026-05-28 |     | ✅ 已总结 |
| 383  | [Towards bridging the gap: Systematic sim-to-real transfer for diverse legged robots](https://arxiv.org/abs/2509.06342) ✅ [笔记](10_Sim-to-Real/PACE_Systematic_Sim-to-Real_Transfer_for_Diverse_Legged_Robots/PACE_Systematic_Sim-to-Real_Transfer_for_Diverse_Legged_Robots.md) | 2026-06-08 |     | ✅ 已总结 |
| 384  | [Robot Trains Robot: Automatic Real-World Policy Adaptation and Learning for Humanoids](https://arxiv.org/abs/2508.12252) ✅ [笔记](10_Sim-to-Real/Robot_Trains_Robot_Automatic_Real-World_Policy_Adaptation_and_Learning/Robot_Trains_Robot_Automatic_Real-World_Policy_Adaptation_and_Learning.md) | 2025.08 |     | ✅ 已总结 |
| 385  | [DiffCoTune: Differentiable Co-Tuning for Cross-domain Robot Control](https://arxiv.org/abs/2505.24068)                                        | 2025.05 |     | ⏳ 待读 |
| 385a | [Sampling-Based System Identification with Active Exploration for Legged Robot Sim2Real Learning](https://arxiv.org/abs/2505.14266) ✅ [笔记](10_Sim-to-Real/SPI-Active__Sampling-Based_System_Identification_with_Active_Exploration/SPI-Active__Sampling-Based_System_Identification_with_Active_Exploration.md) | 2025.05 | 🌟 | ✅ 已总结 |
| 386  | [Sim-to-Real of Humanoid Locomotion Policies via Joint Torque Space Perturbation Injection](https://arxiv.org/abs/2504.06585) ✅ [笔记](10_Sim-to-Real/Sim-to-Real_Humanoid_Locomotion_via_Joint_Torque_Space_Perturbation_Injection/Sim-to-Real_Humanoid_Locomotion_via_Joint_Torque_Space_Perturbation_Injection.md) | 2025.04 |     | ✅ 已总结 |
| 387  | [Bridging the Sim-to-Real Gap for Athletic Loco-Manipulation](https://arxiv.org/abs/2502.10894) ✅ [笔记](10_Sim-to-Real/Bridging_the_Sim-to-Real_Gap_for_Athletic_Loco-Manipulation/Bridging_the_Sim-to-Real_Gap_for_Athletic_Loco-Manipulation.md) | 2025.02 | 🌟 | ✅ 已总结 |
| 388  | [Learning Agile and Dynamic Motor Skills for Legged Robots](https://arxiv.org/abs/1901.08652)                                                  | 2019.01 |     | ⏳ 待读 |


### Simulation Benchmark（53篇）


| #   | 论文                                                                                                                                         | 日期      | 🌟  | 状态   |
| --- | ------------------------------------------------------------------------------------------------------------------------------------------ | ------- | --- | ---- |
| 1559  | [AWKN-Mark: A Stage-Level Benchmark for Whole-Body Humanoid Loco-Manipulation with Real-to-Sim Validation](https://arxiv.org/abs/2612.41209) ✅ [笔记](11_Simulation_Benchmark/AWKN-Mark__Stage-Level_Benchmark_for_Whole-Body_Humanoid_Loco-Manipulation/AWKN-Mark__Stage-Level_Benchmark_for_Whole-Body_Humanoid_Loco-Manipulation.md) | 2026-12-24 |   | ✅ 已总结 |
| 1560  | [Body-of-Thought: Benchmarking Agentic Programming with Whole-body Physical Reasoning](https://arxiv.org/abs/2612.37604) | 2026.12 |   | ⏳ 待读 |
| 1561  | [CoMeBench: A Contract-Structured Benchmark for Memory-Dependent Humanoid Loco-Manipulation](https://arxiv.org/abs/2612.36576) | 2026.12 |   | ⏳ 待读 |
| 1499  | [Tabletop Benchmarks Hide the Gap: Evaluating Frontier LLMs on Real Humanoids and Dexterous Hands](https://arxiv.org/abs/2612.19531) ✅ [笔记](11_Simulation_Benchmark/CurrentDojo__Tabletop_Benchmarks_Hide_the_Gap/CurrentDojo__Tabletop_Benchmarks_Hide_the_Gap.md) | 2026-12-12 |   | ✅ 已总结 |
| 1500  | [NablaEngine: Efficient Differentiable Simulation with Exact Gradients of Convex Soft-Contact Dynamics for Robotics](https://arxiv.org/abs/2612.14423) | 2026.12 |   | ⏳ 待读 |
| 1501  | [RallyTT:A Motion-Capture Dataset with Benchmarks for Multi-Skill Control and Interaction Modeling in Humanoid Table Tennis, AAAI 2027](https://arxiv.org/abs/2612.14158) | 2026.12 |   | ⏳ 待读 |
| 1502  | [RoboDeliberator: Benchmarking Agentic Cognitive Capabilities in Interactive Embodied Tasks](https://arxiv.org/abs/2612.10561) | 2026.12 |   | ⏳ 待读 |
| 1503  | [Robo3DSG: Benchmarking Spatial Understanding in Vision-Language-Action Models](https://arxiv.org/abs/2612.09378) | 2026.12 |   | ⏳ 待读 |
| 1504  | [Who Moved the Robot? Humanoid Datasets Remember Their Operators, NeurIPS 2026](https://arxiv.org/abs/2612.08583) | 2026.12 | 🌟 | ⏳ 待读 |
| 1429  | [Scalable Simulation of Humanoid Walking on Sand with Learned Contact](https://arxiv.org/abs/2612.12146) | 2026.12 |   | ⏳ 待读 |
| 1430  | [HumanoidDojo: A Comprehensive Humanoid Loco-Manipulation Benchmark for Whole-Body Coordination and Long-Horizon Tasks](https://arxiv.org/abs/2612.11989) | 2026.12 |   | ⏳ 待读 |
| 1431  | [Humanoid World: A Comprehensive Benchmark for Humanoid Loco-Manipulation from Simulation to the Real World](https://arxiv.org/abs/2612.11498) | 2026.12 |   | ⏳ 待读 |
| 1380  | [HuGEM: A Humanoid Manipulation Dataset with Paired Goal- and Execution-Level Instructions](https://arxiv.org/abs/2612.05026) ✅ [笔记](11_Simulation_Benchmark/HuGEM__Humanoid_Manipulation_Dataset_with_Paired_Goal_and_Execution_Instructions/HuGEM__Humanoid_Manipulation_Dataset_with_Paired_Goal_and_Execution_Instructions.md) | 2026.12 | 🌟 | ✅ 已总结 |
| 1381  | [RobotZero: Learning Embodiment-Agnostic Action-Contact World Modeling from Human Videos](https://arxiv.org/abs/2612.03019) | 2026.12 |   | ⏳ 待读 |
| 1382  | [LocoMan: A Large-Scale Dataset and Benchmark for Whole-Body Humanoid Loco-Manipulation](https://arxiv.org/abs/2612.01678) | 2026.12 |   | ⏳ 待读 |
| 1383  | [PersonaRobotBench: A Benchmark for User-Preference Inference and Personalized Robot Execution](https://arxiv.org/abs/2612.01475) | 2026.12 |   | ⏳ 待读 |
| 1384  | [HUMANO: A Large-Scale Benchmark for Generalist Humanoid Loco-Manipulation](https://arxiv.org/abs/2611.41337) | 2026.11 |   | ⏳ 待读 |
| 1385  | [Plausible Is Not Executable: What Text-to-Motion Metrics Miss on a Simulated Humanoid Robot](https://arxiv.org/abs/2612.00551) | 2026.11 |   | ⏳ 待读 |
| 1386  | [RoboHome: Whole-Home Simulation Scene and Data Generation for Embodied Long-Horizon Loco-Manipulation](https://arxiv.org/abs/2611.37700) | 2026.11 |   | ⏳ 待读 |
| 1387  | [DexHLM: An Egocentric Dexterous Human Loco-Manipulation Dataset for Humanoids with Tactile Prediction](https://arxiv.org/abs/2611.35954) | 2026.11 |   | ⏳ 待读 |
| 1273  | [PhyDEX: A Benchmark for Physical Reasoning in Vision-Language-Action Models via Dynamic Extrinsic Dexterity](https://arxiv.org/abs/2611.26565) ✅ [笔记](11_Simulation_Benchmark/PhyDEX/PhyDEX.md) | 2026.11 |  | ✅ 已总结 |
| 1274  | [LocoMuJoCo: A Comprehensive Imitation Learning Benchmark for Whole-Body Control](https://arxiv.org/abs/2611.26293) | 2026.11 | 🌟 | ⏳ 待读 |
| 1275  | [Kamino: GPU-based Simulation of Rigid Multi-Body Physics with Kinematic Loops](https://arxiv.org/abs/2603.16536) | 2026.03 |  | ⏳ 待读 |
| 1238  | [Elastra: A Simulation Framework for Elastic Bodies](https://arxiv.org/abs/2611.15112) | 2026.11 | 🌟 | ⏳ 待读 |
| 1239  | [RoboMoCap: A Large-Scale Whole-Body Motion Capture Dataset with Egocentric Vision for Robot Learning](https://arxiv.org/abs/2611.10994) | 2026.11 |  | ⏳ 待读 |
| 1240  | [ThorArena: Benchmarking Humanoid Physical Interaction with Human Motion-Force Demonstrations](https://arxiv.org/abs/2607.06052) | 2026.07 |  | ⏳ 待读 |
| 1164  | [LocoManiLab: A Unified Testbed for Data, Policies, Controllers, and Deployment in Humanoid Loco-Manipulation](https://arxiv.org/abs/2610.30876) ✅ [笔记](11_Simulation_Benchmark/LocoManiLab__Unified_Testbed_for_Humanoid_Loco-Manipulation/LocoManiLab__Unified_Testbed_for_Humanoid_Loco-Manipulation.md) | 2026.10 |  | ✅ 已总结 |
| 1128  | [RoboQuest: Generalist Physical Agents that Search, Inspect and Test](https://arxiv.org/abs/2610.10388) ✅ [笔记](11_Simulation_Benchmark/RoboQuest__Generalist_Physical_Agents_that_Search_Inspect_and_Test/RoboQuest__Generalist_Physical_Agents_that_Search_Inspect_and_Test.md) | 2026.10 | 🌟 | ✅ 已总结 |
| 671  | [Benchmarking Behavioral Steerability in Behavior Foundation Models](https://arxiv.org/abs/2610.10198) ✅ [笔记](11_Simulation_Benchmark/RoboSteer__Benchmarking_Behavioral_Steerability_in_Behavior_Foundation_Models/RoboSteer__Benchmarking_Behavioral_Steerability_in_Behavior_Foundation_Models.md) | 2026.10 |  | ✅ 已总结 |
| 672  | [BiGym 2.0: Benchmarking Learned and Agent-Developed Policies for Humanoid Household Manipulation](https://arxiv.org/abs/2610.07594) ✅ [笔记](11_Simulation_Benchmark/BiGym2__Benchmarking_Learned_and_Agent-Developed_Policies_for_Humanoid_Household_Manipulation/BiGym2__Benchmarking_Learned_and_Agent-Developed_Policies_for_Humanoid_Household_Manipulation.md) | 2026.10 | 🌟 | ✅ 已总结 |
| 673  | [R2RI: A Multi-View Event and RGB Dataset for Robot-to-Robot Interaction](https://arxiv.org/abs/2610.07117) | 2026.10 | 🌟 | ⏳ 待读 |
| 674  | [HumanoidToolBench: Benchmarking Humanoid Tool Use from Selection to Mobile Execution](https://arxiv.org/abs/2610.02089) | 2026.10 |  | ⏳ 待读 |
| 675  | [Fiatlux: A Long-Horizon Benchmark for Humanoid Ladder Climbing and Light-Bulb Replacement](https://arxiv.org/abs/2609.38216) | 2026.09 |  | ⏳ 待读 |
| 676  | [CoHuB: A Simulation Benchmark for Multi-Humanoid Collaboration](https://arxiv.org/abs/2609.34782) | 2026.09 |  | ⏳ 待读 |
| 677  | [Traceable Human-to-Humanoid Sign Language Benchmarking](https://arxiv.org/abs/2609.33354) | 2026.09 |  | ⏳ 待读 |
| 678  | [MSK-Bench: Benchmarking Full-Body Musculoskeletal Motor Control Across Tasks, Control Paradigms, and Physiological Metrics](https://arxiv.org/abs/2609.26872) | 2026.09 |  | ⏳ 待读 |
| 679  | [HiPHI: A Large-Scale Benchmark for High-Precision Human Motion and Object-Interaction](https://arxiv.org/abs/2608.16222) | 2026.08 |  | ⏳ 待读 |
| 680  | [HumanTracker: Towards Comprehensive and Human-Aligned Motion Tracking Benchmark](https://arxiv.org/abs/2608.13555) | 2026.08 |  | ⏳ 待读 |
| 681  | [EgoHTR: Egocentric 4D Demonstrations of Human Terrain Traversal](https://arxiv.org/abs/2607.13472) | 2026.07 |  | ⏳ 待读 |
| 682  | [Humanoid-OmniOcc: Stereo-Based Full-View Occupancy Dataset for Embodied AI](https://arxiv.org/abs/2606.22971) | 2026.06 |  | ⏳ 待读 |
| 683  | [HumanoidArena: Benchmarking Egocentric Hierarchical Whole-body Learning](https://arxiv.org/abs/2606.17833) | 2026.06 |  | ⏳ 待读 |
| 684  | [TAVIS: A Benchmark for Egocentric Active Vision and Anticipatory Gaze in Imitation Learning](https://arxiv.org/abs/2605.07943) | 2026.05 | 🌟 | ⏳ 待读 |
| 685  | [Moving Through Clutter: Scaling Data Collection and Benchmarking for 3D Scene-Aware Humanoid Locomotion via Virtual Reality](https://arxiv.org/abs/2603.05993) | 2026.03 |  | ⏳ 待读 |
| 686  | [X-Humanoid: Robotize Human Videos to Generate Humanoid Videos at Scale](https://arxiv.org/abs/2512.04537) | 2025.12 |  | ⏳ 待读 |
| 687  | [Switch-JustDance: Benchmarking Whole Body Motion Tracking Controllers Using a Commercial Console Game](https://arxiv.org/abs/2511.17925) | 2025.11 |  | ⏳ 待读 |
| 688  | [Isaac Lab: A GPU-Accelerated Simulation Framework for Multi-Modal Robot Learning](https://arxiv.org/abs/2511.04831) | 2025.11 | 🌟 | ⏳ 待读 |
| 689  | [RealMirror: A Comprehensive, Open-Source Vision-Language-Action Platform for Embodied AI](https://arxiv.org/abs/2509.14687) | 2025.09 |  | ⏳ 待读 |
| 690  | [Switch4EAI: Leveraging Console Game Platform for Benchmarking Robotic Athletics](https://arxiv.org/abs/2508.13444) | 2025.08 |  | ⏳ 待读 |
| 691  | [GenTe: Generative Real-world Terrains for General Legged Robot Locomotion Control](https://arxiv.org/abs/2504.09997) | 2025.04 |  | ⏳ 待读 |
| 389  | [GRUtopia: Dream General Robots in a City at Scale](https://arxiv.org/abs/2407.10943)                                                      | 2407.10 |     | ✅ 完成 |
| 390  | [Towards Motion Turing Test: Evaluating Human-Likeness in Humanoid Robots](https://arxiv.org/abs/2603.06181) ✅ [笔记](11_Simulation_Benchmark/Towards_Motion_Turing_Test__Evaluating_Human-Likeness_in_Humanoid_Robots/Towards_Motion_Turing_Test__Evaluating_Human-Likeness_in_Humanoid_Robots.md) | 2026.03 |     | ✅ 已总结 |
| 391  | [MolmoSpaces: A Large-Scale Open Ecosystem for Robot Navigation and Manipulation](https://arxiv.org/abs/2602.11337) ✅ [笔记](11_Simulation_Benchmark/MolmoSpaces__A_Large-Scale_Open_Ecosystem_for_Robot_Navigation_and_Manipulation/MolmoSpaces__A_Large-Scale_Open_Ecosystem_for_Robot_Navigation_and_Manipulation.md) | 2026.02 |     | ✅ 已总结 |
| 392  | [Benchmarking Humanoid Imitation Learning with Motion Difficulty](https://arxiv.org/abs/2512.07248) ✅ [笔记](11_Simulation_Benchmark/Benchmarking_Humanoid_Imitation_Learning_with_Motion_Difficulty/Benchmarking_Humanoid_Imitation_Learning_with_Motion_Difficulty.md) | 2026-05-29 |     | ✅ 已总结 |
| 393  | [Generative World Modelling for Humanoids: 1X World Model Challenge Technical Report](https://arxiv.org/abs/2510.07092) ✅ [笔记](11_Simulation_Benchmark/Generative_World_Modelling_for_Humanoids__1X_World_Model_Challenge_Technical_Report/Generative_World_Modelling_for_Humanoids__1X_World_Model_Challenge_Technical_Report.md) | 2025.10 |     | ✅ 已总结 |
| 394  | [HumanoidGen: Data Generation for Bimanual Dexterous Manipulation via LLM Reasoning](https://arxiv.org/abs/2507.00833)                     | 2025.07 |     | ⏳ 待读 |
| 395  | [DualTHOR: A Dual-Arm Humanoid Simulation Platform for Contingency-Aware Planning](https://arxiv.org/abs/2506.16012)                       | 2025.06 |     | ⏳ 待读 |
| 396  | [Learning with pyCub: A Simulation and Exercise Framework for Humanoid Robotics](https://arxiv.org/abs/2506.01756)                         | 2025.06 |     | ⏳ 待读 |
| 397  | [Humanoid World Models: Open World Foundation Models for Humanoid Robotics](https://arxiv.org/abs/2506.01182)                              | 2025.06 |     | ⏳ 待读 |
| 398  | [Mimicking-Bench: A Benchmark for Generalizable Humanoid-Scene Interaction Learning via Human Mimicking](https://arxiv.org/abs/2412.17730) | 2024.12 |     | ⏳ 待读 |
| 399  | [ManiSkill-HAB: A Benchmark for Low-Level Manipulation in Home Rearrangement Tasks](https://arxiv.org/abs/2412.13211)                      | 2024.12 |     | ⏳ 待读 |
| 400  | [Genesis: A Generative and Universal Physics Engine for Robotics and Beyond](https://github.com/Genesis-Embodied-AI/genesis-world) ✅ [笔记](11_Simulation_Benchmark/Genesis__A_Generative_and_Universal_Physics_Engine_for_Robotics_and_Beyond/Genesis__A_Generative_and_Universal_Physics_Engine_for_Robotics_and_Beyond.md) | 2024-12-18 | 🌟 | ✅ 已总结 |
| 401  | [DexMimicGen: Automated Data Generation for Bimanual Dexterous Manipulation via Imitation Learning](https://arxiv.org/abs/2410.24185)      | 2024.10 |     | ⏳ 待读 |
| 402  | [ManiSkill3: GPU Parallelized Robotics Simulation and Rendering for Generalizable Embodied AI](https://arxiv.org/abs/2410.00425) ✅ [笔记](11_Simulation_Benchmark/ManiSkill3__GPU_Parallelized_Robotics_Simulation_and_Rendering/ManiSkill3__GPU_Parallelized_Robotics_Simulation_and_Rendering.md) | 2024-10-01 | 🌟 | ✅ 已总结 |
| 403  | [BiGym: A Demo-Driven Mobile Bi-Manual Manipulation Benchmark](https://arxiv.org/abs/2407.07788)                                           | 2024.07 |     | ⏳ 待读 |
| 404  | [RoboCasa: Large-Scale Simulation of Everyday Tasks for Generalist Robots](https://arxiv.org/abs/2406.02523)                               | 2024.06 |     | ⏳ 待读 |
| 405  | [Humanoid-Gym: Reinforcement Learning for Humanoid Robot with Zero-Shot Sim2Real Transfer](https://arxiv.org/abs/2404.05695)               | 2024.04 |     | ⏳ 待读 |
| 406  | [HumanoidBench: Simulated Humanoid Benchmark for Whole-Body Locomotion and Manipulation](https://arxiv.org/abs/2403.10506)                 | 2024.03 |     | ⏳ 待读 |
| 407  | RoboCasa365: A Large-Scale Simulation Framework for Training and Benchmarking Generalist Robots                                            | -       |     | ⏳ 待读 |
| 408  | [ComFree-Sim: A GPU-Parallelized Analytical Contact Physics Engine for Scalable Contact-Rich Robotics Simulation and Control](https://arxiv.org/abs/2603.12185) ✅ [笔记](11_Simulation_Benchmark/ComFree-Sim__GPU-Parallelized_Analytical_Contact_Physics_Engine/ComFree-Sim__GPU-Parallelized_Analytical_Contact_Physics_Engine.md) | 2026.03 |  | ✅ 已总结 |
| 409  | [Humanoid Everyday: A Comprehensive Robotic Dataset for Open-World Humanoid Manipulation](https://arxiv.org/abs/2510.08807) ✅ [笔记](11_Simulation_Benchmark/Humanoid_Everyday__Comprehensive_Robotic_Dataset_for_Open-World_Humanoid_Manipulation/Humanoid_Everyday__Comprehensive_Robotic_Dataset_for_Open-World_Humanoid_Manipulation.md) | 2025.10 |  | ✅ 已总结 |
| 552  | [GRAIL: Generating Humanoid Loco-Manipulation from 3D Assets and Video Priors](https://arxiv.org/abs/2606.05160) ✅ [笔记](11_Simulation_Benchmark/GRAIL__Generating_Humanoid_Loco-Manipulation_from_3D_Assets_and_Video_Priors/GRAIL__Generating_Humanoid_Loco-Manipulation_from_3D_Assets_and_Video_Priors.md) | 2026-06-03 |  | ✅ 已总结 |
| 553  | [SIMPLE: Simulation-Based Policy Learning and Evaluation for Humanoid Loco-manipulation](https://arxiv.org/abs/2606.08278) ✅ [笔记](11_Simulation_Benchmark/SIMPLE__Simulation-Based_Policy_Learning_and_Evaluation_for_Humanoid_Loco-manipulation/SIMPLE__Simulation-Based_Policy_Learning_and_Evaluation_for_Humanoid_Loco-manipulation.md) | 2026-06-06 | 🌟 | ✅ 已总结 |
| 527  | [MuJoCo Playground: An Open-Source Framework for GPU-Accelerated Robot Learning and Sim-to-Real Transfer](https://arxiv.org/abs/2502.08844) ✅ [笔记](11_Simulation_Benchmark/MuJoCo_Playground__An_Open-Source_Framework_for_GPU-Accelerated_Robot_Learning/MuJoCo_Playground__An_Open-Source_Framework_for_GPU-Accelerated_Robot_Learning.md) | 2025.01 | 🌟 | ✅ 已总结 |
| 560  | [Labimus: A Simulation and Benchmark for Humanoid Dexterous Manipulation in Chemical Laboratory](https://arxiv.org/abs/2606.31037) ✅ [笔记](11_Simulation_Benchmark/Labimus__A_Simulation_and_Benchmark_for_Humanoid_Dexterous_Manipulation_in_Chemical_Lab/Labimus__A_Simulation_and_Benchmark_for_Humanoid_Dexterous_Manipulation_in_Chemical_Lab.md) | 2026-06-30 |     | ✅ 已总结 |
| 564  | [RoboDojo: A Unified Sim-and-Real Benchmark for Comprehensive Evaluation of Generalist Robot Manipulation Policies](https://arxiv.org/abs/2607.04434) ✅ [笔记](11_Simulation_Benchmark/RoboDojo__A_Unified_Sim-and-Real_Benchmark_for_Generalist_Manipulation_Policies/RoboDojo__A_Unified_Sim-and-Real_Benchmark_for_Generalist_Manipulation_Policies.md) | 2026-07 | 🌟 | ✅ 已总结 |
| 589  | [HumanoidMimicGen: Data Generation for Loco-Manipulation via Whole-Body Planning](https://arxiv.org/abs/2605.27724) ✅ [笔记](11_Simulation_Benchmark/HumanoidMimicGen__Data_Generation_for_Loco-Manipulation_via_Whole-Body_Planning/HumanoidMimicGen__Data_Generation_for_Loco-Manipulation_via_Whole-Body_Planning.md) | 2026-05-26 |  | ✅ 已总结 |


### Hardware Design（63篇）


| #   | 论文                                                                                                                                                                     | 日期      | 🌟  | 状态   |
| --- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------- | --- | ---- |
| 1562  | [Design and Control of an Open-Source Biped under Intrinsic Structural Compliance](https://arxiv.org/abs/2612.35944) ✅ [笔记](12_Hardware_Design/Design_and_Control_of_an_Open-Source_Biped_under_Intrinsic_Structural_Compliance/Design_and_Control_of_an_Open-Source_Biped_under_Intrinsic_Structural_Compliance.md) | 2026-12-21 |   | ✅ 已总结 |
| 1388  | [State-Dependent Effects of Leg Linkage Mechanisms on Joint-Space Dynamics in Humanoid Robots](https://arxiv.org/abs/2612.03166) ✅ [笔记](12_Hardware_Design/State-Dependent_Effects_of_Leg_Linkage_Mechanisms_on_Joint-Space_Dynamics/State-Dependent_Effects_of_Leg_Linkage_Mechanisms_on_Joint-Space_Dynamics.md) | 2026.12 |   | ✅ 已总结 |
| 1389  | [Control of a Biomimetic Robotic Finger Using Antagonistic Twisted and Coiled Polymer Actuators: Simulation and Experimental Validation](https://arxiv.org/abs/2611.37099) | 2026.11 |   | ⏳ 待读 |
| 1312  | [Arcadian: Open-Source Humanoid Ecosystem for Accessible and Customizable Research and Education](https://arxiv.org/abs/2611.29868) ✅ [笔记](12_Hardware_Design/Arcadian__Open-Source_Humanoid_Ecosystem/Arcadian__Open-Source_Humanoid_Ecosystem.md) | 2026-11-23 |   | ✅ 已总结 |
| 1271  | [QDD-MM: A Simple and Compact Open-Source Muscle Module with Quasi-Direct-Drive Motor for Tendon-driven Robots](https://arxiv.org/abs/2611.24279) ✅ [笔记](12_Hardware_Design/QDD-MM/QDD-MM.md) | 2026.11 |  | ✅ 已总结 |
| 1272  | [ROSE: A Shared Cross-Embodiment Facial-Motion Latent Space for Humanoid Robot Expression](https://arxiv.org/abs/2611.20950) | 2026.11 |  | ⏳ 待读 |
| 1193  | [PACT: Pose-Robust Actuation Co-Design for Tendon-Driven Robotic Hands](https://arxiv.org/abs/2611.05302) ✅ [笔记](12_Hardware_Design/PACT__Pose-Robust_Actuation_Co-Design_for_Tendon-Driven_Robotic_Hands/PACT__Pose-Robust_Actuation_Co-Design_for_Tendon-Driven_Robotic_Hands.md) | 2026.11 |  | ✅ 已总结 |
| 1194  | [RAIPAL: A Powerful and Agile Humanoid Arm for Human Tasks](https://arxiv.org/abs/2611.04334) | 2026.11 |  | ⏳ 待读 |
| 1191  | [A fully articulated humanoid dexterous hand with human-level joint structure enabled by linkage-based actuation](https://arxiv.org/abs/2610.36789) ✅ [笔记](12_Hardware_Design/Torch-Hand__Fully_Articulated_Humanoid_Dexterous_Hand_with_Linkage-Based_Actuation/Torch-Hand__Fully_Articulated_Humanoid_Dexterous_Hand_with_Linkage-Based_Actuation.md) | 2026.10 |  | ✅ 已总结 |
| 1165  | [PHD-Hand: A Printable Humanoid Dexterous Hand with Linkage-Driven 3-DOA Digits](https://arxiv.org/abs/2610.29030) ✅ [笔记](12_Hardware_Design/PHD-Hand__Printable_Humanoid_Dexterous_Hand_with_Linkage-Driven_3-DOA_Digits/PHD-Hand__Printable_Humanoid_Dexterous_Hand_with_Linkage-Driven_3-DOA_Digits.md) | 2026.10 |  | ✅ 已总结 |
| 1129  | [Design and Analysis of a Nonlinear Parallel Mechanism Coupling for Dynamic Humanoid Legs](https://arxiv.org/abs/2610.16604) | 2026.10 |  | ⏳ 待读 |
| 656  | [PhoneBot: A Low-Cost Open Humanoid Robot Platform Reusing Smartphones](https://arxiv.org/abs/2610.08737) ✅ [笔记](12_Hardware_Design/PhoneBot__A_Low-Cost_Open_Humanoid_Robot_Platform_Reusing_Smartphones/PhoneBot__A_Low-Cost_Open_Humanoid_Robot_Platform_Reusing_Smartphones.md) | 2026.10 |  | ✅ 已总结 |
| 657  | [GlowTact: Simple and Compact Vision-Based Tactile Sensing with High Sensitivity and Spatial Resolution](https://arxiv.org/abs/2609.32471) | 2026.09 |  | ⏳ 待读 |
| 658  | [Tactile Sensing Array for Multi-Phalanx Sensing in Humanoid Hands](https://arxiv.org/abs/2609.30506) | 2026.09 |  | ⏳ 待读 |
| 659  | [Visible-Reachable Workspace for Perception-Aware Humanoid Design](https://arxiv.org/abs/2609.08905) | 2026.09 |  | ⏳ 待读 |
| 660  | [BRIDGE: An Open-Source Humanoid Platform via Morphology-Control Co-Design for Physical AI](https://arxiv.org/abs/2609.03497) | 2026.09 |  | ⏳ 待读 |
| 661  | [Design of a Biomimetic Joint-Covering Skin with Tissue-Like Structure to Enhance Proprioception in a Musculoskeletal Humanoid](https://arxiv.org/abs/2608.23304) | 2026.08 |  | ⏳ 待读 |
| 662  | [Toward Geometry-Scalable Whole-Body Touch for Humanoids: A 3D-Printed Conformal EIT Skin](https://arxiv.org/abs/2608.02080) | 2026.08 |  | ⏳ 待读 |
| 663  | [Towards Shared Embodied Intelligence in Humanoid Robots through Optimization Development and Testing of the Human Aware ergoCub Robot](https://arxiv.org/abs/2605.26991) | 2026.05 |  | ⏳ 待读 |
| 664  | [LEGO: Latent-space Exploration for Geometry-aware Optimization of Humanoid Kinematic Design](https://arxiv.org/abs/2604.08636) | 2026.04 |  | ⏳ 待读 |
| 1167  | [Ruka-v2: Tendon Driven Open-Source Dexterous Hand with Wrist and Abduction for Robot Learning](https://arxiv.org/abs/2603.26660) | 2026.03 |  | ⏳ 待读 |
| 665  | [Dynamic Properties and Motion Reproducibility of a Compact Pneumatically Actuated Humanoid Upper Body for Data-Driven Control](https://arxiv.org/abs/2603.14787) | 2026.03 |  | ⏳ 待读 |
| 666  | [MOBIUS: A Multi-Modal Bipedal Robot that can Walk, Crawl, Climb, and Roll](https://arxiv.org/abs/2511.01774) | 2025.11 |  | ⏳ 待读 |
| 667  | [MEVITA: Open-Source Bipedal Robot Assembled from E-Commerce Components via Sheet Metal Welding](https://arxiv.org/abs/2508.17684) | 2025.08 | 🌟 | ⏳ 待读 |
| 668  | [From Screen to Stage: Kid Cosmo, A Life-Like, Torque-Controlled Humanoid for Entertainment Robotics](https://arxiv.org/abs/2508.11884) | 2025.08 |  | ⏳ 待读 |
| 669  | [Zippy: The smallest power-autonomous bipedal robot](https://arxiv.org/abs/2505.05686) | 2025.05 |  | ⏳ 待读 |
| 670  | [CubiXMusashi: Fusion of Wire-Driven CubiX and Musculoskeletal Humanoid Musashi toward Unlimited Performance](https://arxiv.org/abs/2410.23682) | 2024.10 |  | ⏳ 待读 |
| 590  | [A Dual-Cam Parallel Elastic Actuator with Shared Gas-Spring Compensation for Humanoid Ankles](https://arxiv.org/abs/2608.30832) ✅ [笔记](12_Hardware_Design/Dual-Cam_Parallel_Elastic_Actuator_with_Shared_Gas-Spring_for_Humanoid_Ankles/Dual-Cam_Parallel_Elastic_Actuator_with_Shared_Gas-Spring_for_Humanoid_Ankles.md) | 2026-08-31 |  | ✅ 已总结 |
| 572  | [Handroid: Bridging Dexterous Hand and Humanoid](https://arxiv.org/abs/2607.16187) ✅ [笔记](12_Hardware_Design/Handroid__Bridging_Dexterous_Hand_and_Humanoid/Handroid__Bridging_Dexterous_Hand_and_Humanoid.md) | 2026-07-17 | 🌟 | ✅ 已总结 |
| 565  | [MIDAS Hand: Modular low-Impedance Direct-drive Anthropomorphic Sensing Hand](https://arxiv.org/abs/2607.14487) ✅ [笔记](12_Hardware_Design/MIDAS_Hand__Modular_low-Impedance_Direct-drive_Anthropomorphic_Sensing_Hand/MIDAS_Hand__Modular_low-Impedance_Direct-drive_Anthropomorphic_Sensing_Hand.md) | 2026-07 | 🌟 | ✅ 已总结 |
| 410  | [Characteristics, Management, and Utilization of Muscles in Musculoskeletal Humanoids](https://arxiv.org/abs/2602.08518) ✅ [笔记](12_Hardware_Design/Characteristics_Management_and_Utilization_of_Muscles_in_Musculoskeletal_Humanoids/Characteristics_Management_and_Utilization_of_Muscles_in_Musculoskeletal_Humanoids.md) | 2026-05-23 |     | ✅ 已总结 |
| 411  | [Fauna Sprout: A lightweight, approachable, developer-ready humanoid robot](https://arxiv.org/abs/2601.18963) ✅ [笔记](12_Hardware_Design/Fauna_Sprout_A_lightweight_approachable_developer-ready_humanoid_robot/Fauna_Sprout_A_lightweight_approachable_developer-ready_humanoid_robot.md) | 2026-05-24 |     | ✅ 已总结 |
| 412  | [Antagonistic Bowden-Cable Actuation of a Lightweight Robotic Hand: Toward Dexterous Manipulation for Payload Constrained Humanoids](https://arxiv.org/abs/2512.24657) ✅ [笔记](12_Hardware_Design/Antagonistic_Bowden-Cable_Actuation_of_a_Lightweight_Robotic_Hand/Antagonistic_Bowden-Cable_Actuation_of_a_Lightweight_Robotic_Hand.md) | 2026-05-20 |     | ✅ 已总结 |
| 413  | [Olaf: Bringing an Animated Character to Life in the Physical World](https://arxiv.org/abs/2512.16705) ✅ [笔记](12_Hardware_Design/Olaf_Bringing_an_Animated_Character_to_Life_in_the_Physical_World/Olaf_Bringing_an_Animated_Character_to_Life_in_the_Physical_World.md) | 2026-05-27 |     | ✅ 已总结 |
| 414  | [OSMO: Open-Source Tactile Glove for Human-to-Robot Skill Transfer](https://arxiv.org/abs/2512.08920) ✅ [笔记](12_Hardware_Design/OSMO_Open-Source_Tactile_Glove_for_Human-to-Robot_Skill_Transfer/OSMO_Open-Source_Tactile_Glove_for_Human-to-Robot_Skill_Transfer.md) | 2026-06-10 |     | ✅ 已总结 |
| 415  | [DIJIT: A Robotic Head for an Active Observer](https://arxiv.org/abs/2512.07998) ✅ [笔记](12_Hardware_Design/DIJIT_A_Robotic_Head_for_an_Active_Observer/DIJIT_A_Robotic_Head_for_an_Active_Observer.md) | 2026-06-11 |     | ✅ 已总结 |
| 544  | [X2-N: A Transformable Wheel-legged Humanoid Robot with Dual-mode Locomotion and Manipulation](https://arxiv.org/abs/2604.21541) ✅ [笔记](12_Hardware_Design/X2-N__Transformable_Wheel-legged_Humanoid_Robot_with_Dual-mode_Locomotion_and_Manipulation/X2-N__Transformable_Wheel-legged_Humanoid_Robot_with_Dual-mode_Locomotion_and_Manipulation.md) | 2026-04 |     | ✅ 已总结 |
| 416  | [DecARt Leg: Design and Evaluation of a Novel Humanoid Robot Leg with Decoupled Actuation for Agile Locomotion](https://arxiv.org/abs/2511.10021)                      | 2025.11 |     | ⏳ 待读 |
| 417  | [Human-Level Actuation for Humanoids](https://arxiv.org/abs/2511.06796) ✅ [笔记](12_Hardware_Design/Human-Level_Actuation_for_Humanoids/Human-Level_Actuation_for_Humanoids.md) | 2025-11-10 |     | ✅ 已总结 |
| 418  | [Toward Humanoid Brain-Body Co-design: Joint Optimization of Control and Morphology for Fall Recovery](https://arxiv.org/abs/2510.22336)                               | 2025.10 |     | ⏳ 待读 |
| 419  | [Embracing Evolution: A Call for Body-Control Co-Design in Embodied Humanoid Robot](https://arxiv.org/abs/2510.03081) ✅ [笔记](12_Hardware_Design/Embracing_Evolution_A_Call_for_Body-Control_Co-Design_in_Embodied_Humanoid_Robot/Embracing_Evolution_A_Call_for_Body-Control_Co-Design_in_Embodied_Humanoid_Robot.md) | 2025-10-03 |     | ✅ 已总结 |
| 420  | [Evolutionary Continuous Adaptive RL-Powered Co-Design for Humanoid Chin-Up Performance](https://arxiv.org/abs/2509.26082) ✅ [笔记](12_Hardware_Design/EA-CoRL_Evolutionary_Continuous_Adaptive_RL_Co-Design_for_Humanoid_Chin-Up/EA-CoRL_Evolutionary_Continuous_Adaptive_RL_Co-Design_for_Humanoid_Chin-Up.md) | 2025-09-30 |     | ✅ 已总结 |
| 421  | [A Framework for Optimal Ankle Design of Humanoid Robots](https://arxiv.org/abs/2509.16469) ✅ [笔记](12_Hardware_Design/Framework_for_Optimal_Ankle_Design_of_Humanoid_Robots/Framework_for_Optimal_Ankle_Design_of_Humanoid_Robots.md) | 2025-09-19 |     | ✅ 已总结 |
| 422  | [CAD-Driven Co-Design for Flight-Ready Jet-Powered Humanoids](https://arxiv.org/abs/2509.14935)                                                                        | 2025.09 |     | ⏳ 待读 |
| 423  | [AGILOped: Agile Open-Source Humanoid Robot for Research](https://arxiv.org/abs/2509.09364)                                                                            | 2025.09 |     | ⏳ 待读 |
| 424  | [A 21-DOF Humanoid Dexterous Hand with Hybrid SMA-Motor Actuation: CYJ Hand-0](https://arxiv.org/abs/2507.14538)                                                       | 2025.07 |     | ⏳ 待读 |
| 425  | [Dexterous Teleoperation of 20-DoF ByteDexter Hand via Human Motion Retargeting](https://arxiv.org/abs/2507.03227)                                                     | 2025.07 |     | ⏳ 待读 |
| 426  | [PIMBS: Efficient Body Schema Learning for Musculoskeletal Humanoids](https://arxiv.org/abs/2506.20343)                                                                | 2025.06 |     | ⏳ 待读 |
| 427  | [Explosive Output to Enhance Jumping Ability: A Variable Reduction Ratio Design Paradigm for Humanoid Robots Knee Joint](https://arxiv.org/abs/2506.12314)             | 2025.06 |     | ⏳ 待读 |
| 428  | [RAPID Hand: A Robust, Affordable, Perception-Integrated, Dexterous Manipulation Platform for Generalist Robot Autonomy](https://arxiv.org/abs/2506.07490)             | 2025.06 |     | ⏳ 待读 |
| 429  | [iRonCub 3: The Jet-Powered Flying Humanoid Robot](https://arxiv.org/abs/2506.01125)                                                                                   | 2025.06 |     | ⏳ 待读 |
| 430  | [Berkeley Humanoid Lite: An Open-source, Accessible, and Customizable 3D-printed Humanoid Robot](https://arxiv.org/abs/2504.17249)                                     | 2025.04 |     | ⏳ 待读 |
| 431  | [RUKA: Rethinking the Design of Humanoid Hands with Learning](https://arxiv.org/abs/2504.13165)                                                                        | 2025.04 |     | ⏳ 待读 |
| 432  | [ORCA: Open-Source, Reliable, Cost-Effective, Anthropomorphic Robotic Hand for Uninterrupted Dexterous Task Learning](https://arxiv.org/abs/2504.04259)                | 2025.04 |     | ⏳ 待读 |
| 433  | [Control of Humanoid Robots with Parallel Mechanisms using Kinematic Actuation Models](https://arxiv.org/abs/2503.22459)                                               | 2025.03 |     | ⏳ 待读 |
| 434  | [Exceeding the Maximum Speed Limit of the Joint Angle for the Redundant Tendon-driven Structures of Musculoskeletal Humanoids](https://arxiv.org/abs/2502.12808)       | 2025.02 |     | ⏳ 待读 |
| 435  | [ToddlerBot: Open-Source ML-Compatible Humanoid Platform for Loco-Manipulation](https://arxiv.org/abs/2502.00893) ✅ [笔记](12_Hardware_Design/ToddlerBot_Open-Source_ML-Compatible_Humanoid_Platform_for_Loco-Manipulation/ToddlerBot_Open-Source_ML-Compatible_Humanoid_Platform_for_Loco-Manipulation.md) | 2025.02 | 🌟 | ✅ 已总结 |
| 436  | [Design and Control of a Bipedal Robotic Character](https://arxiv.org/abs/2501.05204)                                                                                  | 2025.01 |     | ⏳ 待读 |
| 437  | [The Duke Humanoid: Design and Control For Energy Efficient Bipedal Locomotion Using Passive Dynamics](https://arxiv.org/abs/2409.19795)                               | 2024.09 |     | ⏳ 待读 |
| 438  | [The MIT Humanoid Robot: Design, Motion Planning, and Control For Acrobatic Behaviors](https://arxiv.org/abs/2104.09025)                                               | 2021.04 |     | ⏳ 待读 |
| 439  | [Quasi-Direct Drive for Low-Cost Compliant Robotic Manipulation](https://arxiv.org/abs/1904.03815)                                                                     | 2019.04 |     | ⏳ 待读 |
| 440  | Micro-Wheeled_leg-Robot                                                                                                                                                | -       |     | ⏳ 待读 |
| 441  | Aero Hand Open                                                                                                                                                         | -       |     | ⏳ 待读 |
| 442  | DexWrist: A Robotic Wrist for Constrained and Dynamic Manipulation                                                                                                     | -       |     | ⏳ 待读 |
| 443  | ByteWrist: A Parallel Robotic Wrist Enabling Flexible and Anthropomorphic Motion for Confined Spaces                                                                   | -       |     | ⏳ 待读 |
| 444  | Integrated linkage-driven dexterous anthropomorphic robotic hand                                                                                                       | -       |     | ⏳ 待读 |
| 445  | Proprioceptive actuator design in the MIT Cheetah: Impact mitigation and high‑bandwidth physical interaction for dynamic legged robots                                 | -       |     | ⏳ 待读 |
| 446  | [Berkeley Humanoid: A Research Platform for Learning-based Control](https://arxiv.org/abs/2407.21781) ✅ [笔记](12_Hardware_Design/Berkeley_Humanoid_A_Research_Platform_for_Learning-based_Control/Berkeley_Humanoid_A_Research_Platform_for_Learning-based_Control.md) | 2024.07 | 🌟 | ✅ 已总结 |
| 531  | [Zeroth Bot](https://github.com/zeroth-robotics/zeroth-bot)                                                                                                            | -       |     | ⏳ 待读 |


### Physics-Based Character Animation（81篇）


| #   | 论文                                                                                                                                               | 日期      | 🌟  | 状态   |
| --- | ------------------------------------------------------------------------------------------------------------------------------------------------ | ------- | --- | ---- |
| 1563  | [Close encounters: decentralized multi-agent policy learning for contact-rich embodied interaction](https://arxiv.org/abs/2612.37736) | 2026.12 | 🌟 | ⏳ 待读 |
| 1505  | [PMM: Physicalizing the Motion Manifold through Supervised Tracking](https://arxiv.org/abs/2612.26671) ✅ [笔记](13_Physics-Based_Animation/PMM__Physicalizing_the_Motion_Manifold_through_Supervised_Tracking/PMM__Physicalizing_the_Motion_Manifold_through_Supervised_Tracking.md) | 2026-12-16 | 🌟 | ✅ 已总结 |
| 1506  | [UpMimic: Unified Physical Grounding of Heterogeneous Motion and Diverse Shapes in Human-Object Interaction](https://arxiv.org/abs/2612.17239) | 2026.12 |   | ⏳ 待读 |
| 1432  | [SoLO: Single-lookahead Latent Humanoid cOntroller for Robust Trajectory Tracking](https://arxiv.org/abs/2612.14127) | 2026.12 |   | ⏳ 待读 |
| 1390  | [Reinforcement Learning for Diverse Motion Tracking in Musculoskeletal Simulation with Biased Sampling](https://arxiv.org/abs/2612.01350) ✅ [笔记](13_Physics-Based_Animation/Reinforcement_Learning_for_Diverse_Motion_Tracking_in_Musculoskeletal_Simulation/Reinforcement_Learning_for_Diverse_Motion_Tracking_in_Musculoskeletal_Simulation.md) | 2026.12 |   | ✅ 已总结 |
| 1391  | [Art2Sim: Learning Physically Executable Full-Body Humanoid Interaction with Articulated Objects from Video Priors](https://arxiv.org/abs/2611.41803) | 2026.11 |   | ⏳ 待读 |
| 1392  | [Terrain-as-Mimic: Co-Optimization of Terrain and Policy for Multi-Contact Physics-Based Humanoid Motion Imitation](https://arxiv.org/abs/2611.41517) | 2026.11 |   | ⏳ 待读 |
| 1393  | [Myodyssey: A Muscle-Driven Motion Generalist Trained through a Differentiable Musculoskeletal World Model](https://arxiv.org/abs/2611.40448) | 2026.11 |   | ⏳ 待读 |
| 1394  | [AdjointMimic: Hybrid Physics-Neural Adjoints for Generalizable Musculoskeletal Motion Imitation](https://arxiv.org/abs/2612.00517) | 2026.11 |   | ⏳ 待读 |
| 1395  | [Who and Where Am I? Embodied Cognition-Aware Humanoid Agents](https://arxiv.org/abs/2611.37012) | 2026.11 |   | ⏳ 待读 |
| 1396  | [VolMusCo: Learning Full-Body Motion Control with Volumetric Muscles](https://arxiv.org/abs/2611.36883) | 2026.11 |   | ⏳ 待读 |
| 1313  | [Fast Muscle-Driven Whole-Body Motion Tracking with a Differentiable World Model](https://arxiv.org/abs/2611.33460) | 2026.11 |   | ⏳ 待读 |
| 1314  | [MESSI: Multi-Expert Soccer Skill Integration for Physics-Based Character Control](https://arxiv.org/abs/2611.33011) | 2026.11 |   | ⏳ 待读 |
| 1315  | [One Policy, Many Bodies: Cooperative Human-Object Interaction with Heterogeneous Teams](https://arxiv.org/abs/2611.30312) | 2026.11 |   | ⏳ 待读 |
| 1316  | [CarlHOI: Counterfactual Predictive Imagination for Generalizable Multi-Humanoid Object Interaction under Constrained Environments](https://arxiv.org/abs/2611.29749) | 2026.11 |   | ⏳ 待读 |
| 1317  | [Synthesizing Expressive Human-Object Interactions via Test-time Latent Adaptation](https://arxiv.org/abs/2611.27603) | 2026.11 |   | ⏳ 待读 |
| 1276  | [MixReact: Physics-Based Reactive Humanoid Control from Multimodal Cues via a Discrete-Continuous Mixture of Transformers](https://arxiv.org/abs/2611.26218) | 2026.11 |  | ⏳ 待读 |
| 1277  | [Learning Martial Arts Motion Skills for Animating Opponents in VR Sparring Games](https://arxiv.org/abs/2611.23825) | 2026.11 |  | ⏳ 待读 |
| 1278  | [ImpedanceMimic: Learned Impedance as Action Space for Force-Accurate Motion Imitation](https://arxiv.org/abs/2611.19153) | 2026.11 |  | ⏳ 待读 |
| 1279  | [SMP: Reusable Score-Matching Motion Priors for Physics-Based Character Control](https://arxiv.org/abs/2512.03028) | 2025.12 |  | ⏳ 待读 |
| 1280  | [AMP: Adversarial Motion Priors for Stylized Physics-Based Character Control](https://arxiv.org/abs/2104.02180) | 2021.04 | 🌟 | ⏳ 待读 |
| 1241  | [ASE: Large-Scale Reusable Adversarial Skill Embeddings for Physically Simulated Characters](https://arxiv.org/abs/2205.01906) | 2022.05 | 🌟 | ⏳ 待读 |
| 1242  | [DeepMimic: Example-Guided Deep Reinforcement Learning of Physics-Based Character Skills](https://arxiv.org/abs/1804.02717) | 2018.04 | 🌟 | ⏳ 待读 |
| 1166  | [PhysibleMDM: Enforcing Inference-Time Physical Feasibility Constraints on Motion Diffusion Models via Noise Optimization](https://arxiv.org/abs/2610.30500) ✅ [笔记](13_Physics-Based_Animation/PhysibleMDM__Inference-Time_Physical_Feasibility_Constraints_on_Motion_Diffusion_Models/PhysibleMDM__Inference-Time_Physical_Feasibility_Constraints_on_Motion_Diffusion_Models.md) | 2026.10 |  | ✅ 已总结 |
| 1130  | [Walk Like This: Stylized Locomotion for Physics-Based Characters through Example-Driven Diffusion](https://arxiv.org/abs/2610.18147) ✅ [笔记](13_Physics-Based_Animation/Walk_Like_This__Stylized_Locomotion_for_Physics-Based_Characters_through_Example-Driven_Diffusion/Walk_Like_This__Stylized_Locomotion_for_Physics-Based_Characters_through_Example-Driven_Diffusion.md) | 2026.10 |  | ✅ 已总结 |
| 1131  | [Scalable Multi-Human Cooperative Manipulation via Commander-Executor Coordination](https://arxiv.org/abs/2610.14911) ✅ [笔记](13_Physics-Based_Animation/Scalable_Multi-Human_Cooperative_Manipulation_via_Commander-Executor_Coordination/Scalable_Multi-Human_Cooperative_Manipulation_via_Commander-Executor_Coordination.md) | 2026.10 | 🌟 | 📝 简明笔记（原文部分核验） |
| 617  | [From Digital Human Interactions to Physics-Based Humanoid Skills: Physics-Grounded Post-Training of Interaction Generators](https://arxiv.org/abs/2610.10322) ✅ [笔记](13_Physics-Based_Animation/DIGHT__Physics-Grounded_Post-Training_of_Interaction_Generators/DIGHT__Physics-Grounded_Post-Training_of_Interaction_Generators.md) | 2026.10 |  | ✅ 已总结 |
| 618  | [Co²Skill: Whole-Body Control via Skill Composition for Long-Horizon Human-Environment Interaction](https://arxiv.org/abs/2610.09291) | 2026.10 |  | ⏳ 待读 |
| 619  | [LYRIC: Language-Driven Physics-Based Character Control for Contact-Rich Whole-Body Object Interaction](https://arxiv.org/abs/2609.19688) | 2026.09 |  | ⏳ 待读 |
| 620  | [DSD: Learning Diverse and Reusable Motor Skills via Diffusion Skill Discovery](https://arxiv.org/abs/2609.17682) | 2026.09 |  | ⏳ 待读 |
| 621  | [InstantMimic: A High Performance System for Learning Physics-based Skills in Seconds](https://arxiv.org/abs/2609.09821) | 2026.09 |  | ⏳ 待读 |
| 622  | [Unifying Physics-Based Humanoid Interaction with a Context-Conditioned Interaction Prior](https://arxiv.org/abs/2609.06591) | 2026.09 |  | ⏳ 待读 |
| 623  | [Progressively Learning Heterogeneous Skills in a Unified Latent Space](https://arxiv.org/abs/2608.23258) | 2026.08 |  | ⏳ 待读 |
| 624  | [Tired Actor: Fatigue-Informed Character Control](https://arxiv.org/abs/2608.03528) | 2026.08 |  | ⏳ 待读 |
| 625  | [Learning Context-Aware Motion Priors for Humanoid Control](https://arxiv.org/abs/2608.03234) | 2026.08 |  | ⏳ 待读 |
| 626  | [WristMimic: Full-Body Humanoid Control with Wrist-Guided Manipulation](https://arxiv.org/abs/2607.06438) | 2026.07 |  | ⏳ 待读 |
| 627  | [GPC: Large-Scale Generative Pretraining for Transferable Motor Control](https://arxiv.org/abs/2606.29148) | 2026.06 |  | ⏳ 待读 |
| 628  | [MIND: Multi-Scale Intent Diffusion for Text-Driven Physics-Based Humanoid Control](https://arxiv.org/abs/2605.26006) | 2026.05 |  | ⏳ 待读 |
| 629  | [SCRIPT: Scalable Diffusion Policy with Multi-stage Training for Language-driven Physics-Based Humanoid Control](https://arxiv.org/abs/2605.22894) | 2026.05 |  | ⏳ 待读 |
| 630  | [NaP-Control: Navigating Diffusion Prior for Versatile and Fast Character Control](https://arxiv.org/abs/2605.20209) | 2026.05 |  | ⏳ 待读 |
| 631  | [MUSIC: Learning Muscle-Driven Dexterous Hand Control](https://arxiv.org/abs/2604.23886) | 2026.04 |  | ⏳ 待读 |
| 632  | [SynAgent: Generalizable Cooperative Humanoid Manipulation via Solo-to-Cooperative Agent Synergy](https://arxiv.org/abs/2604.18557) | 2026.04 |  | ⏳ 待读 |
| 633  | [Neural Assistive Impulses: Synthesizing Exaggerated Motions for Physics-based Characters](https://arxiv.org/abs/2604.05394) | 2026.04 |  | ⏳ 待读 |
| 634  | [Scaling Whole-Body Human Musculoskeletal Behavior Emulation for Specificity and Diversity](https://arxiv.org/abs/2603.29332) | 2026.03 |  | ⏳ 待读 |
| 635  | [MaskAdapt: Learning Flexible Motion Adaptation via Mask-Invariant Prior for Physics-Based Characters](https://arxiv.org/abs/2603.29272) | 2026.03 |  | ⏳ 待读 |
| 636  | [Towards Embodied AI with MuscleMimic: Unlocking full-body musculoskeletal motor learning at scale](https://arxiv.org/abs/2603.25544) | 2026.03 | 🌟 | ⏳ 待读 |
| 637  | [Learning to Assist: Physics-Grounded Human-Human Control via Multi-Agent Reinforcement Learning](https://arxiv.org/abs/2603.11346) | 2026.03 |  | ⏳ 待读 |
| 638  | [TeamHOI: Learning a Unified Policy for Cooperative Human-Object Interactions with Any Team Size](https://arxiv.org/abs/2603.07988) | 2026.03 | 🌟 | ⏳ 待读 |
| 639  | [InterReal: A Unified Physics-Based Imitation Framework for Learning Human-Object Interaction Skills](https://arxiv.org/abs/2603.07516) | 2026.03 |  | ⏳ 待读 |
| 640  | [Learning Smooth Time-Varying Linear Policies with an Action Jacobian Penalty](https://arxiv.org/abs/2602.18312) | 2026.02 |  | ⏳ 待读 |
| 641  | [InterAgent: Physics-based Multi-agent Command Execution via Diffusion on Interaction Graphs](https://arxiv.org/abs/2512.07410) | 2025.12 |  | ⏳ 待读 |
| 642  | [FreeMusco: Motion-Free Learning of Latent Control for Morphology-Adaptive Locomotion in Musculoskeletal Characters](https://arxiv.org/abs/2511.14205) | 2025.11 |  | ⏳ 待读 |
| 643  | [Reference Grounded Skill Discovery](https://arxiv.org/abs/2510.06203) | 2025.10 |  | ⏳ 待读 |
| 644  | [Human sensory-musculoskeletal modeling and control of whole-body movements](https://arxiv.org/abs/2506.00071) | 2025.06 |  | ⏳ 待读 |
| 645  | [HIL: Hybrid Imitation Learning of Diverse Parkour Skills from Videos](https://arxiv.org/abs/2505.12619) | 2025.05 |  | ⏳ 待读 |
| 646  | [UniPhys: Unified Planner and Controller with Diffusion for Flexible Physics-Based Character Control](https://arxiv.org/abs/2504.12540) | 2025.04 |  | ⏳ 待读 |
| 647  | [Scalable Motion In-betweening via Diffusion and Physics-Based Character Adaptation](https://arxiv.org/abs/2504.09413) | 2025.04 |  | ⏳ 待读 |
| 648  | [Task Tokens: A Flexible Approach to Adapting Behavior Foundation Models](https://arxiv.org/abs/2503.22886) | 2025.03 |  | ⏳ 待读 |
| 649  | [KINESIS: Motion Imitation for Human Musculoskeletal Locomotion](https://arxiv.org/abs/2503.14637) | 2025.03 | 🌟 | ⏳ 待读 |
| 650  | [Versatile Physics-based Character Control with Hybrid Latent Representation](https://arxiv.org/abs/2503.12814) | 2025.03 |  | ⏳ 待读 |
| 1192  | [Diffuse-CLoC: Guided Diffusion for Physics-based Character Look-ahead Control](https://arxiv.org/abs/2503.11801) | 2025.03 |  | ⏳ 待读 |
| 651  | [NIL: No-data Imitation Learning by Leveraging Pre-trained Video Diffusion Models](https://arxiv.org/abs/2503.10626) | 2025.03 |  | ⏳ 待读 |
| 652  | [ModSkill: Physical Character Skill Modularization](https://arxiv.org/abs/2502.14140) | 2025.02 |  | ⏳ 待读 |
| 653  | [Generating Physically Realistic and Directable Human Motions from Multi-Modal Inputs](https://arxiv.org/abs/2502.05641) | 2025.02 |  | ⏳ 待读 |
| 654  | [Learning Speed-Adaptive Walking Agent Using Imitation Learning with Physics-Informed Simulation](https://arxiv.org/abs/2412.03949) | 2024.12 |  | ⏳ 待读 |
| 655  | [Learning Uniformly Distributed Embedding Clusters of Stylistic Skills for Physically Simulated Characters](https://arxiv.org/abs/2411.06459) | 2024.11 |  | ⏳ 待读 |
| 591  | [SLMP: Spherical Latent Motion Prior for Physics-Based Simulated Humanoid Control](https://arxiv.org/abs/2603.01294) ✅ [笔记](13_Physics-Based_Animation/SLMP__Spherical_Latent_Motion_Prior_for_Physics-Based_Humanoid_Control/SLMP__Spherical_Latent_Motion_Prior_for_Physics-Based_Humanoid_Control.md) | 2026-03-01 |     | ✅ 已总结 |
| 573  | [Lambda-Hold Control: Human-Like Movement Emerges from a Minimal Task Reward in Predictive Musculoskeletal Simulation](https://arxiv.org/abs/2608.17030) ✅ [笔记](13_Physics-Based_Animation/Lambda-Hold_Control__Human-Like_Movement_from_Minimal_Task_Reward/Lambda-Hold_Control__Human-Like_Movement_from_Minimal_Task_Reward.md) | 2026-08-17 | 🌟 | ✅ 已总结 |
| 447  | Spatial relationship preserving character motion adaptation                                                                                      | 3349.17 |     | ⏳ 待读 |
| 448  | [Iterative Closed-Loop Motion Synthesis for Scaling the Capabilities of Humanoid Control](https://arxiv.org/abs/2602.21599) [笔记](13_Physics-Based_Animation/Iterative_Closed-Loop_Motion_Synthesis/Iterative_Closed-Loop_Motion_Synthesis.md) | 2026-05-17 |     | ✅ 完成 |
| 449  | [CRISP: Contact-Guided Real2Sim from Monocular Video with Planar Scene Primitives](https://arxiv.org/abs/2512.14696) [笔记](13_Physics-Based_Animation/CRISP__Contact-Guided_Real2Sim_from_Monocular_Video_with_Planar_Scene_Primit/CRISP__Contact-Guided_Real2Sim_from_Monocular_Video_with_Planar_Scene_Primit.md) | 2026-05-19 |     | ✅ 完成 |
| 450  | [Learning to Control Physically-simulated 3D Characters via Generating and Mimicking 2D Motions](https://arxiv.org/abs/2512.08500) [笔记](13_Physics-Based_Animation/Mimic2DM__Generating_and_Mimicking_2D_Motions_for_3D_Character_Control/Mimic2DM__Generating_and_Mimicking_2D_Motions_for_3D_Character_Control.md) | 2025.12 |     | ✅ 完成 |
| 451  | [PhysHMR: Learning Humanoid Control Policies from Vision for Physically Plausible Human Motion Reconstruction](https://arxiv.org/abs/2510.02566) [笔记](13_Physics-Based_Animation/PhysHMR__Learning_Humanoid_Control_Policies_from_Vision_for_Physical_HMR/PhysHMR__Learning_Humanoid_Control_Policies_from_Vision_for_Physical_HMR.md) | 2026-05-31 |     | ✅ 完成 |
| 452  | [Learning to Ball: Composing Policies for Long-Horizon Basketball Moves](https://arxiv.org/abs/2509.22442) [笔记](13_Physics-Based_Animation/Learning_to_Ball__Composing_Policies_for_Long-Horizon_Basketball_Moves/Learning_to_Ball__Composing_Policies_for_Long-Horizon_Basketball_Moves.md) | 2026-06-11 |     | ✅ 完成 |
| 554  | [RobotDancing: Residual-Action RL Enables Robust Long-Horizon Humanoid Motion Tracking](https://arxiv.org/abs/2509.20717) [笔记](13_Physics-Based_Animation/RobotDancing__Residual-Action_RL_Enables_Robust_Long-Horizon_Motion_Tracking/RobotDancing__Residual-Action_RL_Enables_Robust_Long-Horizon_Motion_Tracking.md) | 2026-07-08 |     | ✅ 完成 |
| 453  | [RobotDancing: Residual-Action RL Enables Robust Long-Horizon Humanoid Motion Tracking](https://arxiv.org/abs/2509.20717)                        | 2025.09 |     | ⏳ 待读 |
| 454  | [SimGenHOI: Physically Realistic Whole-Body Humanoid-Object Interaction via Generative Modeling and RL](https://arxiv.org/abs/2508.14120) [笔记](13_Physics-Based_Animation/SimGenHOI__Physically_Realistic_Whole-Body_Humanoid-Object_Interaction/SimGenHOI__Physically_Realistic_Whole-Body_Humanoid-Object_Interaction.md) | 2025.08 |     | ✅ 完成 |
| 455  | [Humanoid Robot Acrobatics Utilizing Complete Articulated Rigid Body Dynamics](https://arxiv.org/abs/2508.08258) ✅ [笔记](13_Physics-Based_Animation/Humanoid_Robot_Acrobatics_Utilizing_Complete_Articulated_Rigid_Body_Dynamics/Humanoid_Robot_Acrobatics_Utilizing_Complete_Articulated_Rigid_Body_Dynamics.md) | 2025-08 |     | ✅ 已总结 |
| 456  | [RL from Physical Feedback: Aligning Large Motion Models with Humanoid Control](https://arxiv.org/abs/2506.12769) ✅ [笔记](13_Physics-Based_Animation/RLPF__RL_from_Physical_Feedback_Aligning_Large_Motion_Models_with_Humanoid_Control/RLPF__RL_from_Physical_Feedback_Aligning_Large_Motion_Models_with_Humanoid_Control.md) | 2025-06-15 |     | ✅ 已总结 |
| 457  | [AMOR: Adaptive Character Control through Multi-Objective Reinforcement Learning](https://arxiv.org/abs/2505.23708)                              | 2025.05 |     | ⏳ 待读 |
| 458  | [MaskedManipulator: Versatile Whole-Body Control for Loco-Manipulation](https://arxiv.org/abs/2505.19086)                                        | 2025.05 |     | ⏳ 待读 |
| 459  | [Emergent Active Perception and Dexterity of Simulated Humanoids from Visual Reinforcement Learning](https://arxiv.org/abs/2505.12278)           | 2025.05 |     | ⏳ 待读 |
| 460  | [Zero-Shot Whole-Body Humanoid Control via Behavioral Foundation Models](https://arxiv.org/abs/2504.11054)                                       | 2025.04 |     | ⏳ 待读 |
| 461  | [CLoSD: Closing the Loop between Simulation and Diffusion for multi-task character control](https://arxiv.org/abs/2410.03441)                    | 2024.10 |     | ⏳ 待读 |
| 462  | [SkillMimic: Learning Basketball Interaction Skills from Demonstrations](https://arxiv.org/abs/2408.15270)                                       | 2024.08 |     | ⏳ 待读 |
| 463  | [Unified Human-Scene Interaction via Prompted Chain-of-Contacts](https://arxiv.org/abs/2309.07918)                                               | 2023.09 |     | ⏳ 待读 |
| 464  | [Hierarchical Planning and Control for Box Loco-Manipulation](https://arxiv.org/abs/2306.09532)                                                  | 2023.06 |     | ⏳ 待读 |
| 465  | [Perpetual Humanoid Control for Real-time Simulated Avatars](https://arxiv.org/abs/2305.06456)                                                   | 2023.05 |     | ⏳ 待读 |
| 466  | [Hierarchical visuomotor control of humanoids](https://arxiv.org/abs/1811.09656)                                                                 | 2018.11 |     | ⏳ 待读 |
| 467  | [Multi-task Deep Reinforcement Learning with PopArt](https://arxiv.org/abs/1809.04474)                                                           | 2018.09 |     | ⏳ 待读 |
| 468  | [Learning Symmetric and Low-energy Locomotion](https://arxiv.org/abs/1801.08093)                                                                 | 2018.01 |     | ⏳ 待读 |
| 469  | Composite Motion Learning with Task Control                                                                                                      | -       |     | ⏳ 待读 |
| 470  | [InterPrior: Scaling Generative Control for Physics-Based Human-Object Interactions](https://arxiv.org/abs/2602.06035) ✅ [笔记](13_Physics-Based_Animation/InterPrior__Scaling_Generative_Control_for_Physics-Based_Human-Object_Inter/InterPrior__Scaling_Generative_Control_for_Physics-Based_Human-Object_Inter.md) | 2026.02 |  | ✅ 已总结 |
| 471  | [FARM: Frame-Accelerated Augmentation and Residual Mixture-of-Experts for Physics-Based High-Dynamic Humanoid Control](https://arxiv.org/abs/2508.19926) [笔记](13_Physics-Based_Animation/FARM__Frame-Accelerated_Augmentation_and_Residual_MoE_for_High-Dynamic_Humanoid/FARM__Frame-Accelerated_Augmentation_and_Residual_MoE_for_High-Dynamic_Humanoid.md) | 2025.08 |  | ✅ 完成 |
| 472  | [Feature-Based vs. GAN-Based Learning from Demonstrations: When and Why](https://arxiv.org/abs/2507.05906) ✅ [笔记](13_Physics-Based_Animation/Feature-Based_vs_GAN-Based_Learning_from_Demonstrations__When_and_Why/Feature-Based_vs_GAN-Based_Learning_from_Demonstrations__When_and_Why.md) | 2025-07-08 |  | ✅ 已总结 |
| 473  | [InterMimic: Towards Universal Whole-Body Control for Physics-Based Human-Object Interactions](https://arxiv.org/abs/2502.20390) | 2025.02 | 🌟 | ⏳ 待读 |
| 474  | [MaskedMimic: Unified Physics-Based Character Control Through Masked Motion Inpainting](https://arxiv.org/abs/2409.14393) | 2024.09 | 🌟 | ⏳ 待读 |
| 475  | AdaptNet: Policy Adaptation for Physics-Based Character Control | - |  | ⏳ 待读 |
| 528  | [ADD: Physics-Based Motion Imitation with Adversarial Differential Discriminators](https://arxiv.org/abs/2505.04961) | 2025.05 |  | ⏳ 待读 |
| 529  | [TokenHSI: Unified Synthesis of Physical Human-Scene Interactions through Task Tokenization](https://arxiv.org/abs/2503.19901) | 2025.03 | 🌟 | ⏳ 待读 |
| 530  | [PARC: Physics-based Augmentation with Reinforcement Learning for Character Controllers](https://michaelx.io/parc/index.html) | 2025 SIGGRAPH |  | ⏳ 待读 |
| 541  | [Physics-Based Motion Tracking of Contact-Rich Interacting Characters](https://arxiv.org/abs/2604.07984) [笔记](13_Physics-Based_Animation/Physics-Based_Motion_Tracking_of_Contact-Rich_Interacting_Characters/Physics-Based_Motion_Tracking_of_Contact-Rich_Interacting_Characters.md) | 2026-06-12 |     | ✅ 完成 |


### Human Motion Analysis and Synthesis（79篇）


| #   | 论文                                                                                                                                   | 日期      | 🌟  | 状态   |
| --- | ------------------------------------------------------------------------------------------------------------------------------------ | ------- | --- | ---- |
| 1564  | [AnticipSteer: Closed-Loop Anticipatory Steering of Motion Diffusion in Real Crowds](https://arxiv.org/abs/2612.38400) | 2026.12 |   | ⏳ 待读 |
| 1565  | [Embodied Interaction Harness: A Real-Time Runtime for Multimodal Human-Robot Interaction](https://arxiv.org/abs/2612.34237) | 2026.12 |   | ⏳ 待读 |
| 1566  | [Movens-Live: Humanoid Full-Duplex Interaction with Concurrent Speech and Whole-Body Motion](https://arxiv.org/abs/2612.33213) | 2026.12 | 🌟 | ⏳ 待读 |
| 1507  | [MOTIF: A Language-Annotated Motion Capture Dataset with Integrated Fingers](https://arxiv.org/abs/2612.28923) ✅ [笔记](14_Human_Motion/MOTIF__Language-Annotated_Motion_Capture/MOTIF__Language-Annotated_Motion_Capture.md) | 2026-12-17 | 🌟 | ✅ 已总结 |
| 1508  | [Comet: Growing Full-Body Motion from Egocentric Observations](https://arxiv.org/abs/2612.25656) | 2026.12 |   | ⏳ 待读 |
| 1509  | [SpeechForcing: Streaming Co-Speech Motion Generation for Humanoid Robots](https://arxiv.org/abs/2612.21790) | 2026.12 |   | ⏳ 待读 |
| 1510  | [PocketTAKE: Directing Whole-Body Motion in the Palm of Your Hand](https://arxiv.org/abs/2612.20783) | 2026.12 |   | ⏳ 待读 |
| 1511  | [FORM-HOI: A Large-Scale 4D Dataset and Markerless Pipeline for Human-Object Interactions](https://arxiv.org/abs/2612.15683) | 2026.12 |   | ⏳ 待读 |
| 1512  | [The Missing Data for Human-Interactive Physical Intelligence: Wearable-Free Human Real2Sim2Real](https://arxiv.org/abs/2612.14294) | 2026.12 |   | ⏳ 待读 |
| 1513  | [RoCoCo: Role-Controllable Co-Generation of Video and 3D Motion for Two-Person Interactions](https://arxiv.org/abs/2612.02450) | 2026.12 |   | ⏳ 待读 |
| 1514  | [ENACT: Single-Image Human-Scene Interaction Motion from Language via Foundation-Model Orchestration, NeurIPS 2026](https://arxiv.org/abs/2612.02234) | 2026.12 |   | ⏳ 待读 |
| 1515  | [RIVEN: Reaction Intent Vector and Evidence Network for Egocentric Reaction Motion Generation](https://arxiv.org/abs/2612.02003) | 2026.12 |   | ⏳ 待读 |
| 1433  | [MimicPhys: Execution-Aware Video Motion Capture for Humanoids with a Differentiable World Model](https://arxiv.org/abs/2612.12622) | 2026.12 |   | ⏳ 待读 |
| 1397  | [Say It Differently, Move the Same: Trustworthy Motion Generation for Language-Driven Humanoids](https://arxiv.org/abs/2611.39480) ✅ [笔记](14_Human_Motion/STRIDE__Trustworthy_Motion_Generation_for_Language-Driven_Humanoids/STRIDE__Trustworthy_Motion_Generation_for_Language-Driven_Humanoids.md) | 2026.11 |   | ✅ 已总结 |
| 1398  | [InterMo: Streaming Interactive Co-Speech Motion Generation via Speech-Motion Interleaving](https://arxiv.org/abs/2611.38824) | 2026.11 |   | ⏳ 待读 |
| 1399  | [ExecHMR: Transition-Aware Recovery of Robot-Executable Human Motion with Bidirectional Alignment](https://arxiv.org/abs/2611.38651) | 2026.11 |   | ⏳ 待读 |
| 1400  | [GC-Motion: Streaming Text-to-Motion with Granularity-Aware Conditioning and Contact-Guided Decoding](https://arxiv.org/abs/2611.38624) | 2026.11 |   | ⏳ 待读 |
| 1401  | [InterRole: Late-Binding Interaction Evidence for Participant-Grounded Two-Person Motion Understanding](https://arxiv.org/abs/2611.36812) | 2026.11 |   | ⏳ 待读 |
| 1402  | [Timo: Taming Multimodal Diffusion Transformer for Human Motion Generation](https://arxiv.org/abs/2609.30761) | 2026.09 |   | ⏳ 待读 |
| 1318  | [AGLR: Attribute-Guided Latent Refinement for Fine-Grained Humanoid Motion Generation and Editing](https://arxiv.org/abs/2611.34519) | 2026.11 |   | ⏳ 待读 |
| 1319  | [Motion Mamba 2.0: Autoregressive Diffusion Mamba for Long-Horizon Humanoid Control](https://arxiv.org/abs/2611.29897) | 2026.11 | 🌟 | ⏳ 待读 |
| 1281  | [Fast and Accurate Body Estimation in Pixels, World Space and Scenes](https://arxiv.org/abs/2611.25801) [笔记](14_Human_Motion/FAB/FAB.md) | 2026.11 | 🌟 | ✅ 已总结 |
| 1282  | [Inhabitant: An Agent Framework for Long-Horizon Human-Scene Interaction with Spatial Control and Quantitative Feedback](https://arxiv.org/abs/2611.25005) | 2026.11 |  | ⏳ 待读 |
| 1283  | [Eye, Robot: Learning Expressive Gaze Dynamics via a VLM-Guided Transformer-VAE](https://arxiv.org/abs/2610.19635) | 2026.10 |  | ⏳ 待读 |
| 1243  | [CFGComposer: Compositional Audio-Text-to-Motion Generation via Copula Score Correction](https://arxiv.org/abs/2611.15101) | 2026.11 |  | ⏳ 待读 |
| 1244  | [PhysMoDPO: Physically-Plausible Humanoid Motion with Preference Optimization](https://arxiv.org/abs/2603.13228) | 2026.03 |  | ⏳ 待读 |
| 1132  | [TRACE: Typed Reference-Aware Conversational Editing for Humanoid Motion Diffusion](https://arxiv.org/abs/2610.21515) ✅ [笔记](14_Human_Motion/TRACE__Typed_Reference-Aware_Conversational_Editing_for_Humanoid_Motion_Diffusion/TRACE__Typed_Reference-Aware_Conversational_Editing_for_Humanoid_Motion_Diffusion.md) | 2026.10 |  | ✅ 已总结 |
| 1133  | [PartiGen: Part-Aware Representations for Language-Conditioned Humanoid Motion Generation](https://arxiv.org/abs/2610.13373) ✅ [笔记](14_Human_Motion/PartiGen__Part-Aware_Representations_for_Language-Conditioned_Humanoid_Motion_Generation/PartiGen__Part-Aware_Representations_for_Language-Conditioned_Humanoid_Motion_Generation.md) | 2026.10 |  | ✅ 已总结 |
| 596  | [Streaming Multi-Track Timeline Control for 3D Human Motion Generation](https://arxiv.org/abs/2610.03873) ✅ [笔记](14_Human_Motion/TimelineControl__Streaming_Multi-Track_Timeline_Control_for_3D_Human_Motion/TimelineControl__Streaming_Multi-Track_Timeline_Control_for_3D_Human_Motion.md) | 2026.10 |  | ✅ 已总结 |
| 597  | [ReCHOIR: Contact-guided Human Object Interaction Retargeting to Diverse Characters](https://arxiv.org/abs/2609.10982) ✅ [笔记](14_Human_Motion/ReCHOIR__Contact-guided_Human_Object_Interaction_Retargeting_to_Diverse_Characters/ReCHOIR__Contact-guided_Human_Object_Interaction_Retargeting_to_Diverse_Characters.md) | 2026.09 |  | ✅ 已总结 |
| 598  | [RoboGesture: Real-Time Semantic-aligned Co-Speech Gestures Generation for Humanoid Interaction](https://arxiv.org/abs/2608.28693) | 2026.08 |  | ⏳ 待读 |
| 599  | [PAMoR: Parameterized Affective Motion Generation in Real Time for Humanoid Robots](https://arxiv.org/abs/2608.28213) | 2026.08 |  | ⏳ 待读 |
| 600  | [HiPHI: A Large-Scale Benchmark for High-Precision Human Motion and Object-Interaction](https://arxiv.org/abs/2608.16222) | 2026.08 |  | ⏳ 待读 |
| 601  | [GenTrack: Physical Alignment for Robot-Native Motion Generation and Zero-Shot Humanoid Tracking](https://arxiv.org/abs/2608.01410) | 2026.08 |  | ⏳ 待读 |
| 602  | [EgoHTR: Egocentric 4D Demonstrations of Human Terrain Traversal](https://arxiv.org/abs/2607.13472) | 2026.07 |  | ⏳ 待读 |
| 603  | [PhysDrift: Bridging the Embodiment Gap in Humanoid Co-Speech Motion Generation](https://arxiv.org/abs/2606.19935) | 2026.06 |  | ⏳ 待读 |
| 604  | [MotionVLA: Vision-Language-Action Model for Humanoid Motion](https://arxiv.org/abs/2606.15142) | 2026.06 | 🌟 | ⏳ 待读 |
| 605  | [DiscoForcing: A Unified Framework for Real-Time Audio-Driven Character Control with Diffusion Forcing](https://arxiv.org/abs/2605.28491) | 2026.05 |  | ⏳ 待读 |
| 606  | [Real2Sim in HOI: Toward Physically Plausible HOI Reconstruction from Monocular Videos](https://arxiv.org/abs/2605.14462) | 2026.05 |  | ⏳ 待读 |
| 607  | [OmniHumanoid: Streaming Cross-Embodiment Video Generation with Paired-Free Adaptation](https://arxiv.org/abs/2605.12038) | 2026.05 |  | ⏳ 待读 |
| 608  | [MotionBricks: Scalable Real-Time Motions with Modular Latent Generative Model and Smart Primitives](https://arxiv.org/abs/2604.24833) | 2026.04 |  | ⏳ 待读 |
| 609  | [RoSHI: A Versatile Robot-oriented Suit for Human Data In-the-Wild](https://arxiv.org/abs/2604.07331) | 2026.04 |  | ⏳ 待读 |
| 610  | [Ground Reaction Inertial Poser: Physics-based Human Motion Capture from Sparse IMUs and Insole Pressure Sensors](https://arxiv.org/abs/2603.16233) | 2026.03 |  | ⏳ 待读 |
| 611  | [HSImul3R: Physics-in-the-Loop Reconstruction of Simulation-Ready Human-Scene Interactions](https://arxiv.org/abs/2603.15612) | 2026.03 |  | ⏳ 待读 |
| 612  | [Fast SAM 3D Body: Accelerating SAM 3D Body for Real-Time Full-Body Human Mesh Recovery](https://arxiv.org/abs/2603.15603) | 2026.03 |  | ⏳ 待读 |
| 613  | [Robo-Saber: Generating and Simulating Virtual Reality Players](https://arxiv.org/abs/2602.18319) | 2026.02 |  | ⏳ 待读 |
| 614  | [CoMPAS3D: A Dataset and Benchmark for Interactive Motion](https://arxiv.org/abs/2507.19684) | 2025.07 |  | ⏳ 待读 |
| 615  | [CoDA: Coordinated Diffusion Noise Optimization for Whole-Body Manipulation of Articulated Objects](https://arxiv.org/abs/2505.21437) | 2025.05 |  | ⏳ 待读 |
| 616  | [Free-T2M: Robust Text-to-Motion Generation for Humanoid Robots via Frequency-Domain](https://arxiv.org/abs/2501.18232) | 2025.01 |  | ⏳ 待读 |
| 476  | [Learned Motion Matching](https://dl.acm.org/doi/10.1145/3386569.3392440) ✅ [笔记](14_Human_Motion/Learned_Motion_Matching/Learned_Motion_Matching.md)                                                                                                              | SIGGRAPH 2020 |     | ✅ 完成 |
| 477  | [EmbodMocap: In-the-Wild 4D Human-Scene Reconstruction for Embodied Agents](https://arxiv.org/abs/2602.23205) ✅ [笔记](14_Human_Motion/EmbodMocap__In-the-Wild_4D_Human-Scene_Reconstruction_for_Embodied_Agents/EmbodMocap__In-the-Wild_4D_Human-Scene_Reconstruction_for_Embodied_Agents.md) | 2026.02 |     | ✅ 完成 |
| 478  | [WHOLE: World-Grounded Hand-Object Lifted from Egocentric Videos](https://arxiv.org/abs/2602.22209) ✅ [笔记](14_Human_Motion/WHOLE__World-Grounded_Hand-Object_Lifted_from_Egocentric_Videos/WHOLE__World-Grounded_Hand-Object_Lifted_from_Egocentric_Videos.md) | 2026.02 |     | ✅ 完成 |
| 479  | [Diffusion Forcing for Multi-Agent Interaction Sequence Modeling](https://arxiv.org/abs/2512.17900) ✅ [笔记](14_Human_Motion/MAGNet__Diffusion_Forcing_for_Multi-Agent_Interaction_Sequence_Modeling/MAGNet__Diffusion_Forcing_for_Multi-Agent_Interaction_Sequence_Modeling.md) | 2026-06-01 |     | ✅ 完成 |
| 480  | [Control Operators for Interactive Character Animation](https://dl.acm.org/doi/10.1145/3763319) [笔记](14_Human_Motion/Control_Operators_for_Interactive_Character_Animation/Control_Operators_for_Interactive_Character_Animation.md) | 2026-06-12 |     | ✅ 完成 |
| 481  | Implicit Bézier Motion Model for Precise Spatial and Temporal Control                                                                | 2025.12 |     | ⏳ 待读 |
| 482  | [Efficient and Scalable Monocular Human-Object Interaction Motion Reconstruction](https://arxiv.org/abs/2512.00960) ✅ [笔记](14_Human_Motion/Efficient_and_Scalable_Monocular_Human-Object_Interaction_Motion_Reconstruction/Efficient_and_Scalable_Monocular_Human-Object_Interaction_Motion_Reconstruction.md)                  | 2025.12 |     | ✅ 完成 |
| 483  | [Being-M0.5: A Real-Time Controllable Vision-Language-Motion Model](https://arxiv.org/abs/2508.07863)                                | 2025.08 |     | ⏳ 待读 |
| 484  | Go to Zero: Towards Zero-shot Motion Generation with Million-scale Data                                                              | 2025.07 |     | ⏳ 待读 |
| 485  | [GENMO: A GENeralist Model for Human MOtion](https://arxiv.org/abs/2505.01425) ✅ [笔记](14_Human_Motion/GENMO__A_Generalist_Model_for_Human_Motion/GENMO__A_Generalist_Model_for_Human_Motion.md) | 2025.05 |     | ✅ 完成 |
| 486  | [PICO: Reconstructing 3D People In Contact with Objects](https://arxiv.org/abs/2504.17695)                                           | 2025.04 |     | ⏳ 待读 |
| 487  | Climber Force and Motion Estimation from Video                                                                                       | 2025.04 |     | ⏳ 待读 |
| 488  | [FRAME: Floor-aligned Representation for Avatar Motion from Egocentric Video](https://arxiv.org/abs/2503.23094)                      | 2025.03 |     | ⏳ 待读 |
| 489  | [PRIMAL Physically Reactive and Interactive Motor Model for Avatar Learning](https://arxiv.org/abs/2503.17544)                       | 2025.03 |     | ⏳ 待读 |
| 490  | [Scaling Large Motion Models with Million-Level Human Motions](https://arxiv.org/abs/2410.03311)                                     | 2024.10 |     | ⏳ 待读 |
| 491  | [Flexible Motion In-betweening with Diffusion Models](https://arxiv.org/abs/2405.11126)                                              | 2024.05 |     | ⏳ 待读 |
| 492  | [Taming Diffusion Probabilistic Models for Character Control](https://arxiv.org/abs/2404.15121)                                      | 2024.04 |     | ⏳ 待读 |
| 493  | [OmniControl: Control Any Joint at Any Time for Human Motion Generation](https://arxiv.org/abs/2310.08580) ✅ [笔记](14_Human_Motion/OmniControl__Control_Any_Joint_at_Any_Time_for_Human_Motion_Generation/OmniControl__Control_Any_Joint_at_Any_Time_for_Human_Motion_Generation.md) | 2026-07-20 | 🌟 | ✅ 完成 |
| 494  | [TEDi: Temporally-Entangled Diffusion for Long-Term Motion Synthesis](https://arxiv.org/abs/2307.15042)                              | 2023.07 |     | ⏳ 待读 |
| 495  | [Guided Motion Diffusion for Controllable Human Motion Synthesis](https://arxiv.org/abs/2305.12577)                                  | 2023.05 |     | ⏳ 待读 |
| 496  | [PhysDiff: Physics-Guided Human Motion Diffusion Model](https://arxiv.org/abs/2212.02500)                                            | 2022.12 |     | ⏳ 待读 |
| 497  | Generating Diverse and Natural 3D Human Motions From Text                                                                            | -       |     | ⏳ 待读 |
| 498  | [Ψ₀: An Open Foundation Model Towards Universal Humanoid Loco-Manipulation](https://arxiv.org/abs/2603.12263)                        | 2026.03 |     | ⏳ 待读 |
| 499  | [SteadyTray: Learning Object Balancing Tasks in Humanoid Tray Transport via Residual RL](https://arxiv.org/abs/2603.10306)           | 2026.03 |     | ⏳ 待读 |
| 500  | [ZeroWBC: Learning Natural Visuomotor Humanoid Control from Human Egocentric Video](https://arxiv.org/abs/2603.09170)                | 2026.03 |     | ⏳ 待读 |
| 501  | [FAME: Force-Adaptive RL for Expanding the Manipulation Envelope of a Full-Scale Humanoid](https://arxiv.org/abs/2603.08961) ✅ [笔记](04_Loco-Manipulation_and_WBC/FAME__Force-Adaptive_RL_for_Expanding_the_Manipulation_Envelope_of_a_Full-Scale_Humanoid/FAME__Force-Adaptive_RL_for_Expanding_the_Manipulation_Envelope_of_a_Full-Scale_Humanoid.md) | 2026-03-09 | 🌟 | ✅ 已总结 |
| 502  | [Embedding Classical Balance Control Principles in RL for Humanoid Recovery](https://arxiv.org/abs/2603.08619)                       | 2026.03 |     | ⏳ 待读 |
| 503  | [ULTRA: Unified Multimodal Control for Autonomous Humanoid Whole-Body Loco-Manipulation](https://arxiv.org/abs/2603.03279)           | 2026.03 |     | ⏳ 待读 |
| 504  | [OmniXtreme: Breaking the Generality Barrier in High-Dynamic Humanoid Control](https://arxiv.org/abs/2602.23843)                     | 2026.02 |     | ⏳ 待读 |
| 505  | [LessMimic: Long-Horizon Humanoid Interaction with Unified Distance Field Representations](https://arxiv.org/abs/2602.21723)         | 2026.02 |     | ⏳ 待读 |
| 506  | [Learning Humanoid End-Effector Control for Open-Vocabulary Visual Loco-Manipulation](https://arxiv.org/abs/2602.16705)              | 2026.02 |     | ⏳ 待读 |
| 507  | [VIGOR: Visual Goal-In-Context Inference for Unified Humanoid Fall Safety](https://arxiv.org/abs/2602.16511)                         | 2026.02 |     | ⏳ 待读 |
| 508  | [Humanoid Hanoi: Investigating Shared Whole-Body Control for Skill-Based Box Rearrangement](https://arxiv.org/abs/2602.13850)        | 2026.02 |     | ⏳ 待读 |
| 509  | [DynaRetarget: Dynamically-Feasible Retargeting using Sampling-Based Trajectory Optimization](https://arxiv.org/abs/2602.06827)      | 2026.02 |     | ⏳ 待读 |
| 510  | [SoftMimic: Learning Compliant Whole-body Control from Examples](https://arxiv.org/abs/2510.17792)                                   | 2025.10 |     | ⏳ 待读 |
| 511  | [Learning Differentiable Reachability Maps for Optimization-based Humanoid Motion Generation](https://arxiv.org/abs/2508.11275)      | 2025.08 |     | ⏳ 待读 |
| 512  | [BeyondMimic: From Motion Tracking to Versatile Humanoid Control via Guided Diffusion](https://arxiv.org/abs/2508.08241)             | 2025.08 |     | ⏳ 待读 |
| 513  | [KungfuBot: Physics-Based Humanoid Whole-Body Control for Learning Highly-Dynamic Skills](https://arxiv.org/abs/2506.12851)          | 2025.06 |     | ⏳ 待读 |
| 514  | [Whole-body Multi-contact Motion Control for Humanoid Robots Based on Distributed Tactile Sensors](https://arxiv.org/abs/2505.19580) | 2025.05 |     | ⏳ 待读 |
| 515  | [FLAM: Foundation Model-Based Body Stabilization for Humanoid Locomotion and Manipulation](https://arxiv.org/abs/2503.22249)         | 2025.03 |     | ⏳ 待读 |
| 516  | [The Role of Domain Randomization in Training Diffusion Policies for Whole-Body Humanoid Control](https://arxiv.org/abs/2411.01349)  | 2024.11 |     | ⏳ 待读 |
| 517  | [Full-Order Sampling-Based MPC for Torque-Level Locomotion Control via Diffusion-Style Annealing](https://arxiv.org/abs/2409.15610)  | 2024.09 |     | ⏳ 待读 |
| 518  | [Flow Matching Imitation Learning for Multi-Support Manipulation](https://arxiv.org/abs/2407.12381)                                  | 2024.07 |     | ⏳ 待读 |
| 519  | [Predictive Sampling: Real-time Behaviour Synthesis with MuJoCo](https://arxiv.org/abs/2212.00541)                                   | 2022.12 |     | ⏳ 待读 |
| 520  | [Kimodo: Scaling Controllable Human Motion Generation](https://arxiv.org/abs/2603.15546) ✅ [笔记](14_Human_Motion/Kimodo__Scaling_Controllable_Human_Motion_Generation/Kimodo__Scaling_Controllable_Human_Motion_Generation.md) | 2026.03 |  | ✅ 完成 |
| 521  | [HUMOTO: A 4D Dataset of Mocap Human Object Interactions](https://arxiv.org/abs/2504.10414) ✅ [笔记](14_Human_Motion/HUMOTO__A_4D_Dataset_of_Mocap_Human_Object_Interactions/HUMOTO__A_4D_Dataset_of_Mocap_Human_Object_Interactions.md) | 2026-07-09 | 🌟 | ✅ 完成 |
| 522  | [ClimbingCap: Multi-Modal Dataset and Method for Rock Climbing in World Coordinate](https://arxiv.org/abs/2503.21268) | 2025.03 |  | ⏳ 待读 |
| 523  | [Example-based Motion Synthesis via Generative Motion Matching](https://arxiv.org/abs/2306.00378) | 2023.06 |  | ⏳ 待读 |
| 538  | [MANIKIN: Biomechanically Accurate Neural Inverse Kinematics for Human Motion Estimation](https://www.ecva.net/papers/eccv_2024/papers_ECCV/papers/00194.pdf) | ECCV 2024 |  | ⏳ 待读 |
| 563  | [ARDY: Autoregressive Diffusion with Hybrid Representation for Interactive Human Motion Generation](https://arxiv.org/abs/2607.08741) ✅ [笔记](14_Human_Motion/ARDY__Autoregressive_Diffusion_with_Hybrid_Representation_for_Interactive_Human_Motion/ARDY__Autoregressive_Diffusion_with_Hybrid_Representation_for_Interactive_Human_Motion.md) | 2026-07-09 | 🌟 | ✅ 已总结 |
| 566  | [MoGeFlow: Flowing Through Motion Codebook Geometry for Text-to-Motion Generation](https://arxiv.org/abs/2606.11656) ✅ [笔记](14_Human_Motion/MoGeFlow__Flowing_Through_Motion_Codebook_Geometry_for_Text-to-Motion_Generation/MoGeFlow__Flowing_Through_Motion_Codebook_Geometry_for_Text-to-Motion_Generation.md) | 2026-06-25 | 🌟 | ✅ 已总结 |
| 574  | [UniMoFlow: Grounding Instruction-Driven 3D Human Motion Editing in Generation](https://arxiv.org/abs/2608.09143) ✅ [笔记](14_Human_Motion/UniMoFlow__Grounding_Instruction-Driven_3D_Human_Motion_Editing_in_Generation/UniMoFlow__Grounding_Instruction-Driven_3D_Human_Motion_Editing_in_Generation.md) | 2026-08-10 | 🌟 | ✅ 已总结 |
| 580  | [AnchorRoute: Human Motion Synthesis with Interval-Routed Sparse Control](https://arxiv.org/abs/2605.14716) ✅ [笔记](14_Human_Motion/AnchorRoute__Human_Motion_Synthesis_with_Interval-Routed_Sparse_Control/AnchorRoute__Human_Motion_Synthesis_with_Interval-Routed_Sparse_Control.md) | 2026-09-01 |  | ✅ 已总结 |
| 592  | [MoVT: Video-Augmented Motion Tokenizer for Text-to-Motion Generation](https://arxiv.org/abs/2609.14965) ✅ [笔记](14_Human_Motion/MoVT__Video-Augmented_Motion_Tokenizer_for_Text-to-Motion_Generation/MoVT__Video-Augmented_Motion_Tokenizer_for_Text-to-Motion_Generation.md) | 2026-09-14 |  | ✅ 已总结 |


### Archived（自发现，待上游收录）

> 以下论文已在本地读取 / 总结，但经比对截至今日（2026-07-23）**尚未出现在上游 [awesome-humanoid-robot-learning](https://github.com/YanjieZe/awesome-humanoid-robot-learning)** 列表中。待上游收录后，将移回对应分类。

| #   | 论文                                                                                                                                                                                                                                                                                                                                        | 原分类          | 日期        | 🌟  | 状态      |
| --- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------ | --------- | --- | ------- |
| 546  | [HANDOFF: Humanoid Agentic Task-Space Whole-Body Control via Distilled Complementary Teachers](https://arxiv.org/abs/2606.06493) ✅ [笔记](_archived/04_Loco-Manipulation_and_WBC/HANDOFF__Humanoid_Agentic_Task-Space_Whole-Body_Control_via_Distilled_Teachers/HANDOFF__Humanoid_Agentic_Task-Space_Whole-Body_Control_via_Distilled_Teachers.md) | Loco-Manip   | 2026.06    |     | ✅ 已总结 |
| 556  | [Athena-WBC: Capability-Aligned Policy Experts for Long-Tail Humanoid Whole-Body Control](https://arxiv.org/abs/2607.04837) ✅ [笔记](_archived/04_Loco-Manipulation_and_WBC/Athena-WBC__Capability-Aligned_Policy_Experts_for_Long-Tail_Humanoid_Whole-Body_Control/Athena-WBC__Capability-Aligned_Policy_Experts_for_Long-Tail_Humanoid_Whole-Body_Control.md) | Loco-Manip   | 2026-07-10 |     | ✅ 已总结 |
| 557  | [TACT-ful: Multi-Channel Terrain Affordance and Compliance Training for Payload-Robust Perceptive Humanoid Locomotion](https://arxiv.org/abs/2606.20645) ✅ [笔记](_archived/05_Locomotion/TACT-ful__Multi-Channel_Terrain_Affordance_and_Compliance_for_Payload-Robust_Locomotion/TACT-ful__Multi-Channel_Terrain_Affordance_and_Compliance_for_Payload-Robust_Locomotion.md) | Locomotion   | 2026-07-11 | 🌟  | ✅ 已总结 |
| 558  | [CWI: Composite Humanoid Whole-Body Imitation System for Loco-manipulation](https://arxiv.org/abs/2606.27676) ✅ [笔记](_archived/04_Loco-Manipulation_and_WBC/CWI__Composite_Humanoid_Whole-Body_Imitation_System_for_Loco-manipulation/CWI__Composite_Humanoid_Whole-Body_Imitation_System_for_Loco-manipulation.md)                             | Loco-Manip   | 2026.06    |     | ✅ 已总结 |
| 559  | [HumoSlope: Physics-Guided Biomechanical Gait Adaptation for Humanoid Locomotion on Extreme Sloped Terrains](https://arxiv.org/abs/2607.07830) ✅ [笔记](_archived/05_Locomotion/HumoSlope__Physics-Guided_Biomechanical_Gait_Adaptation_on_Extreme_Sloped_Terrains/HumoSlope__Physics-Guided_Biomechanical_Gait_Adaptation_on_Extreme_Sloped_Terrains.md) | Locomotion   | 2026-07-22 |     | ✅ 已总结 |
