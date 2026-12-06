---
layout: paper
title: "HumanoidPose: Monocular 3D Pose Estimation for Humanoid Robots"
zhname: "HumanoidPose：面向人形机器人的单目三维位姿估计"
category: "状态估计"
arxiv: "2611.27181"
original_check: done
original_check_date: 2026-12-06
original_check_scope: "arXiv abs/HTML v2（正文 1–6 节、附录 A–K、式 1–26、表 1–28、图 1–6 图注）与官方 PDF v2（全 29 页，含 ICLR 2027 投稿注、图 3–4 与正文表格编号核对）交叉核验；核查论文全文及 GitHub 搜索，未发现公开项目主页或官方源码/数据集仓库"
---

# HumanoidPose: Monocular 3D Pose Estimation for Humanoid Robots
**针对单目人形机器人三维位姿估计（HRPE）缺乏基准与机器人原生建模的问题，提出涵盖 13 种本体的 Humanoids 基准（732K 原始合成帧 + 56.4K 真实 2D 帧 + Roban 真机 3D 序列）与 HumanoidPose 框架，通过关键点条件化关节查询、解耦根位姿分支及前向运动学接地有界残差精修，在合成与零样本真机 2D/3D 评测中显著超越现有 HPE/RPE 基线。**

> 📅 总结日期：2026-12-06
>
> 🏷️ 板块：09 State Estimation · 单目三维位姿估计 · 人形机器人基准 · 运动学接地
>
> 🔁 独立模块轮转：08_Navigation → **09_State_Estimation** → 10_Sim-to-Real

>
> **同名论文区分提示**：本文（`arXiv:2611.27181`，厦门大学 / 奇瑞 NEXTAI / 上海科大，2026-11）与仓库已收录的 ETH Zürich 同期工作 [Vision as Proprioception: Estimating Humanoid Robot Pose from Video](../Vision_as_Proprioception__Estimating_Humanoid_Robot_Pose_from_Video/Vision_as_Proprioception__Estimating_Humanoid_Robot_Pose_from_Video.html)（`arXiv:2610.25288`，昵称亦为 HumanoidPose）为**两篇独立论文**。前者侧重发布 13 本体 `Humanoids` 基准并按本体分别训练“关键点条件关节查询 + 前向运动学接地有界残差精修”网络；后者则通过 MJCF 27 维关节描述实现单模型跨本体解码。

## 📋 基本信息

| 项目 | 内容 |
|---|---|
| **中文标题** | HumanoidPose：面向人形机器人的单目三维位姿估计 |
| **英文标题** | HumanoidPose: Monocular 3D Pose Estimation for Humanoid Robots |
| **作者** | Jinlin Gan\*、Mingzhe Li\*、Junsheng Zhang、Zhibo Zhou、Jiahan Geng、Yuhua Luo、Changwang Zhang、Chenglu Wen、Lan Xu、Siqi Shen†、Cheng Wang |
| **机构** | 厦门大学（Xiamen University）、奇瑞 NEXTAI 研究院（Chery NEXTAI Research Institute）、上海科技大学（ShanghaiTech University） |
| **发布时间** | 2026-11-20（arXiv v1），2026-11-24（arXiv v2） |
| **收录说明** | Submitted to ICLR 2027（预印本页眉标注） |
| **论文** | [arXiv](https://arxiv.org/abs/2611.27181) · [PDF v2（29 页）](https://arxiv.org/pdf/2611.27181) · [HTML v2](https://arxiv.org/html/2611.27181v2) |
| **项目主页** | 未发现公开项目主页（截至 2026-12-06，arXiv 页面与论文全文均未提供项目主页链接） |
| **代码** | 暂未开源（论文摘要声明 “The dataset and code will be publicly released”；截至 2026-12-06 检索 GitHub 未核实到本文官方仓库——注：`eth-siplab/HumanoidPose` 为 ETH Zürich 同期论文 `arXiv:2610.25288` 仓库，故本文不绘制源码运行时序图） |
| **原文核验** | **done（2026-12-06）**：已核对 arXiv 摘要页、通读官方 HTML v2 全文（1–6 节、附录 A–K、式 1–26、表 1–28、图 1–6 图注）并与官方 PDF v2（全 29 页，含图 3–4 框图与正文中 HTML 表 2/3、表 5/6 交叉引用校正）交叉核验；同步检索公开项目页与 GitHub 仓库（均暂未公开）；未复现实验 |

## ❓ 研究问题

从外部单目 RGB 图像/视频恢复人形机器人全身 3D 姿态与相机相对根位姿，即**人形机器人位姿估计（HRPE）**，处于传统机器人位姿估计（RPE）与人体位姿估计（HPE）的交叉地带，但现有两类范式均无法直接胜任（Sec. 1–2）：

1. **RPE 面向固定基座或非人形机械臂**：传统 RPE 方法（如 RoboPose、HoRoPose、RoboPEPP）主要针对桌面机械臂等约束系统设计，难以应对浮动基座（floating-base）人形机器人在大范围空间位移、尺度变化以及高自由度全身自遮挡下的状态恢复。
2. **HPE 存在人形与人体拓扑/先验失配**：直接套用基于 SMPL(-X) 的人体网格恢复（如 HMR2、GVHMR、WHAM）再经动作重定向（GMR）映射到机器人，会受到人体骨骼比例与运动先验误导——尤其在 Unitree G1 等体型显著异于成年人类的平台上误差急剧放大。
3. **跨本体、带真值关节状态与 3D 监督的基准缺失**：如 Table 1 所示，已有数据集要么缺少 RGB（PHUMA、BONES-SEED），要么缺少机器人关节状态与 3D 监督（DHRP、HumanoidRobotPose），要么缺少机器人原生关节角与 2D 关键点接口（HHMotion），制约了 HRPE 的系统性研究与公平评测。

## 🔧 核心方法

### 1. Humanoids 基准与 Canonical-18 统一接口（Sec. 3、Appendices C–E）

作者构建了覆盖 **13 种人形机器人本体**（共 7,848 段片段、872,020 帧、约 8.1 小时，640×480、30 fps）的 `Humanoids` 基准，并以 **Canonical-18** 语义关键点（1 Pelvis、2 Torso、3 Neck、4 Head、5–10 双侧肩/肘/腕、11–14 左髋/膝/踝/足、15–18 右髋/膝/踝/足，定义在身体部位语义中心而非原始 URDF 原点，Appendix E）作为跨本体视觉中间接口：

- **原始 12 本体合成 3D 集（6,885 片段 / 732,181 帧）**：取 AMASS（BMLrub 3,432 / CMU 2,227 / HDM05 1,226）共 3,706 条源动作经 GMR 重定向至 12 台人形（19–31 DoF：UnitreeH1、TienKung、BerkeleyHumanoidLite、BoosterK1、StanfordToddy、BoosterT1、FourierN1、EngineAI\_PM01、PNDAdamLite、KuavoS45、G1、FourierGR3），在 **Isaac Sim**（6 类场景，4,751 片段 / 502,816 帧）与 **MuJoCo**（`fixed_orbit`/`weak_follow`，2,134 片段 / 229,365 帧）回放渲染。按源动作严格隔离划分 Train（5,400）/ Val（652）/ Test（833），经 PBHC（1,199 片段）或 v3 支撑段中位高度回退（5,688 片段，支撑间隙 P95 从 8.89 cm 降至 3.47 cm，0 穿地）并剔除 2 例跳变片段（Table 22–23）。合成数据 FK 对齐均值误差 `2.83×10^-5` mm、重投影均值 `3.40×10^-4` px（Table 2）。
- **真实世界 2D 评测集 `Humanoids-Real`（365 片段 / 56,437 帧）**：覆盖相同 12 本体，由合成预训练检测器与关键点模型初始化后在 CVAT 中人工逐帧校正，IK 重投影均值误差 `4.29` px（P95 `15.10` px），时序一致率 `97.45%`（Table 3）。
- **第 13 本体 `Roban` 真机 3D 扩展（Sec. 3.1–3.2、Appendix D.4–D.5）**：包含 574 段合成片段（60,232 帧，450/55/69 划分）与 **24 段真实遥操作 RGB 序列（23,170 帧）**——由 Roban SDK 记录 23 自由度编码器关节角（静态 RMS 噪声 `0.25°`），并通过躯干前/后/左/右四块 AprilTag 标定估计相机相对根位姿（多标签位置一致性 1–3 cm，标签中位重投影误差 `0.24` px）。

### 2. 问题形式化与冻结人类先验视觉前端（Sec. 4.1–4.2、Appendix G.1）

对第 $r$ 类人形本体，给定运动学模型 $\mathcal{M} _ r = (\operatorname{FK} _ r, q _ {\min}, q _ {\max})$（$\operatorname{FK} _ r:\mathbb{R}^{D _ r}\to\mathbb{R}^{18\times 3}$）与单目 RGB 窗口 $I _ {1:T}$（以 4 FPS 采样的 16 帧窗口），预测目标时刻关节构型 $q\in[q _ {\min},q _ {\max}]$ 与相机相对根位姿 $(R,t)\in\mathrm{SO}(3)\times\mathbb{R}^3$：

$$(q,R,t)=\mathcal{F} _ {\theta _ r}(I _ {1:T};\mathcal{M} _ r)$$

模型采用**统一架构、按本体分别训练权重**（Sec. 4.1）。前端全部冻结：
1. **目标检测与裁剪**：检测器输出边界框 $b$，裁剪 $256\times 256$ 目标中心图像消除大范围平移与尺度变化；
2. **2D 姿态前端**：合成集预适配的 2D 关键点估计器（默认 Sapiens2，亦验证 ViTPose-H）预测 Canonical-18 坐标 $\hat{x}\in\mathbb{R}^{18\times 2}$ 与置信度 $c\in\mathbb{R}^{18}$；
3. **时空视觉编码器**：冻结的 V-JEPA ViT-B（86.8 M 参数，patch 16，tubelet 2，768 维，12 层；亦验证 DINOv2）输出 8 个 tubelet、每帧 $16\times 16$ 空间 token $z$。

### 3. 解耦的机器人原生初始化分支（Sec. 4.3、Eq. 2、Appendix G.1）

关节角依赖局部肢体细节，而全局根位姿依赖整体朝向、框位置与内参尺度，因此分两路初始化：

$$q _ 0=f _ q(z,\hat{x};r),\qquad R _ 0=f _ R(z,\hat{x},b;r),\qquad t _ 0=f _ t(z,\hat{x},b;r)$$

- **关节角分支（~3.1 M 可训练参数）**：将 18 个关键点坐标与置信度经 MLP（$3\to 256$）编码并加至 18 个可学习查询 $Q(\hat{x})$，通过单层 8 头交叉注意力 $h=\operatorname{CrossAttn}(Q(\hat{x}), z)$ 与 FFN（$256\to 512\to 256$）从局部空间 token 提取运动学特征并解码为本体原生关节角 $q _ 0$。
- **根位姿分支（旋转 ~0.6 M + 平移 ~0.7 M 参数）**：融合目标 tubelet 的空间均值池化 token（768 维）、Canonical-18 嵌入、归一化边界框与归一化相机内参，分别由 MLP 预测 6D 根旋转 $R _ 0$ 及三维平移（经裁剪到全图的解析反变换还原相机坐标平移 $t _ 0$）。

### 4. 前向运动学接地与前馈有界残差精修（Sec. 4.4、Appendix F.1–F.4、G.1–G.2）

为使初步预测严格服从特定本体的连杆长度与投影几何，模型显式计算初始三维结构、相机坐标变换与图像重投影残差（Eq. 4–8）：

$$X _ 0=\operatorname{FK} _ r(q _ 0),\quad X _ {0,j}^C=R _ 0 X _ {0,j}+t _ 0,\quad \hat{x} _ 0=\Pi _ K(X _ 0^C),\quad e _ {\mathrm{reproj}}=\hat{x}-\hat{x} _ 0$$

拼接特征 $\phi=[q _ 0, R _ 0, t _ 0, (\hat{x},c), \hat{x} _ 0, e _ {\mathrm{reproj}}, t _ {\mathrm{direct}}-t _ 0]$ 送入末层零初始化的三层 MLP（~0.17 M 参数），输出**有界残差更新**（Eq. 9–10，其中 $\alpha _ q = 0.1(q _ {\max}-q _ {\min})$，$\alpha _ R = 10^\circ$，$\alpha _ t = 0.2\text{ m}$）：

$$\Delta q=\alpha _ q\tanh(g _ q),\quad \Delta R=\operatorname{Exp}([\alpha _ R\tanh(g _ R)] _ \times),\quad \Delta t=\alpha _ t\tanh(g _ t)$$

$$q=\operatorname{clip}(q _ 0+\Delta q,q _ {\min},q _ {\max}),\quad R=\Delta R\,R _ 0,\quad t=t _ 0+\Delta t$$

整个精修阶段在推理时为**单次前馈更新**（Appendix F.4），无需测试时迭代优化或 IK 求解。

### 5. 多空间联合监督与两阶段训练（Sec. 4.5、Eq. 3 & 11–18、Appendix G.2）

在关节、笛卡尔、相机与图像四重空间联合监督（Eq. 3 / 11）：

$$\mathcal{L}=\lambda _ q\mathcal{L} _ q+\lambda _ {\mathrm{FK}}\mathcal{L} _ {\mathrm{FK}}+\lambda _ R\mathcal{L} _ R+\lambda _ t\mathcal{L} _ t+\lambda _ {\mathrm{cam}}\mathcal{L} _ {\mathrm{cam}}+\lambda _ {\mathrm{repr}}\mathcal{L} _ {\mathrm{repr}}+\lambda _ \Delta\mathcal{L} _ \Delta$$

其中 $\mathcal{L} _ q$（按关节限位范围加权的 Smooth-L1）与 $\mathcal{L} _ t$ 为平滑 $\ell _ 1$ 损失，$\mathcal{L} _ R$ 为 $\mathrm{SO}(3)$ 测地线损失，$\mathcal{L} _ {\mathrm{FK}}=\|\operatorname{FK} _ r(q)-\operatorname{FK} _ r(q^{\ast})\| _ 1$，$\mathcal{L} _ {\mathrm{cam}}$ 约束相机系连杆对齐，$\mathcal{L} _ {\mathrm{repr}}$ 约束重投影一致，$\mathcal{L} _ \Delta=\|\Delta q\| _ 2^2$ 正则残差幅度。训练分两阶段（共 15 epochs/阶段，单本体单张 RTX 4090 约 2–3 小时）：先训关节头（$\mathcal{L} _ q+0.1\mathcal{L} _ {\mathrm{FK}}$）与根位姿头，再缓存冻结特征训练精修器（$\mathcal{L} _ q+0.1\mathcal{L} _ {\mathrm{FK}}+10^{-3}\|\Delta q\| _ 2^2+0.5\mathcal{L} _ R+0.5\mathcal{L} _ t+0.1\mathcal{L} _ {\mathrm{cam}}+0.1\mathcal{L} _ {\mathrm{repr}}$）。

### 方法流程图（依据论文 Sec. 4.2–4.4、Fig. 4 与 Appendix F）

<div class="mermaid">
flowchart TD
    I["单目 RGB 窗口 I_1:T（16 帧, 4 FPS）"] --> DET["冻结检测器：目标框 b 与 256×256 裁剪"]
    DET --> KP["冻结 2D 姿态器（Sapiens2）：Canonical-18 坐标 x_hat 与置信度 c"]
    DET --> VJEPA["冻结 V-JEPA ViT-B（86.8M）：8 个 tubelet 时空视觉 token z"]

    KP --> QRY["关键点条件查询 Q(x_hat)（18×256d）"]
    VJEPA --> CA["Cross-Attention + FFN 解码"]
    QRY --> CA
    CA --> Q0["初始关节角 q_0"]

    VJEPA --> POOL["空间均值池化 token（768d）"]
    POOL --> ROOT["根旋转 MLP（6D R_0）与平移 MLP + 解析裁剪提升（t_0）"]
    KP --> ROOT
    DET --> ROOT
    ROOT --> RT0["初始根位姿 (R_0, t_0)"]

    Q0 --> FK["本体前向运动学 X_0 = FK_r(q_0)"]
    RT0 --> PROJ["相机变换与图像重投影 x_hat_0 = Pi_K(R_0 X_0 + t_0)"]
    FK --> PROJ
    PROJ --> RES["重投影残差 e_reproj = x_hat - x_hat_0 与特征拼接 phi"]
    KP --> RES
    Q0 --> RES
    RT0 --> RES

    RES --> REF["前馈三层 MLP 有界残差（alpha_q, alpha_R=10°, alpha_t=0.2m）+ 限位裁剪"]
    REF --> OUT["最终输出 (q, R, t)"]
</div>

## 📊 实验与主要贡献

全部评测在严格**无真实图像微调（zero-shot sim-to-real）**与统一检测框/裁剪/正向运动学/评测器协议下进行（Sec. 5、Appendix J，其中 `⋆` 表示保留原推理流程并适配人形输出训练）。

### 1. Humanoids-3D 合成基准（12 本体宏平均，Table 4）

| 类别 | 方法 | MPJAE (°) $\downarrow$ | MPJPE (mm) $\downarrow$ | PA-MPJPE (mm) $\downarrow$ | G-MPJPE (mm) $\downarrow$ | PCK@0.3 (%) $\uparrow$ |
|---|---|---:|---:|---:|---:|---:|
| HPE | HMR2 + GMR | 29.503 | 150.772 | 115.508 | 2909.486 | 65.04 |
| HPE | GVHMR + GMR | 28.471 | 140.666 | 113.203 | 2598.000 | 70.78 |
| HPE | WHAM + GMR | 32.754 | 189.039 | 163.659 | 2980.960 | 62.24 |
| HPE | HMR2⋆ | 13.634 | 75.574 | 67.632 | 320.149 | 84.74 |
| HPE | GVHMR⋆ | 13.522 | 75.606 | 68.011 | 331.569 | 84.81 |
| HPE | WHAM⋆ | 16.902 | 100.052 | 91.797 | 803.063 | 77.88 |
| RPE | RoboPEPP⋆ | 15.771 | 89.200 | 80.230 | 2501.417 | 80.81 |
| RPE | HoRoPose⋆ | 22.949 | 145.910 | 135.039 | 1346.556 | 69.72 |
| RPE | RoboPose⋆ | 16.139 | 91.173 | 81.125 | 540.262 | 80.45 |
| **HRPE** | **HumanoidPose (Ours)** | **12.430** | **59.954** | **52.171** | **183.218** | **89.75** |

### 2. 零样本真机 3D（Roban 24 序列）与真机 2D 评测（Table 5 & Table 6）

| 类别 | 方法 | Roban 3D MPJAE $\downarrow$ | Roban 3D MPJPE $\downarrow$ | Roban 3D G-MPJPE $\downarrow$ | Roban 3D PCK@0.3 $\uparrow$ | Humanoids-Real PCK@0.1 $\uparrow$ | DHRP-H1 PCK@0.1 $\uparrow$ |
|---|---|---:|---:|---:|---:|---:|---:|
| HPE | GVHMR + GMR | 24.30 | 55.17 | 245.00 | 89.89 | 53.27 | 62.06 |
| HPE | HMR2⋆ | 18.22 | 56.56 | 535.34 | 85.85 | 15.94 | 15.73 |
| HPE | GVHMR⋆ | 20.77 | 75.12 | 624.80 | 83.65 | 22.97 | 60.69 |
| HPE | WHAM⋆ | 17.06 | 62.50 | 733.23 | 84.70 | 7.49 | 2.06 |
| RPE | RoboPEPP⋆ | 14.87 | 55.91 | 3004.89 | 86.47 | 23.44 | 8.40 |
| RPE | HoRoPose⋆ | 19.93 | 103.03 | 854.85 | 76.40 | 28.72 | 17.48 |
| RPE | RoboPose⋆ | 16.33 | 52.74 | 625.46 | 89.28 | 20.64 | 14.73 |
| **HRPE** | **HumanoidPose (Ours)** | **13.65** | **42.82** | **199.83** | **92.13** | **61.97** | **74.20** |

- **真机 3D 零样本迁移（Table 5、Appendix D.4）**：仅在 450 段合成 Roban 片段训练，真机 24 段序列零样本达到 `13.65°` MPJAE、`42.82` mm MPJPE、`42.17` mm PA-MPJPE、`199.83` mm G-MPJPE 与 `92.13%` PCK@0.3，五项指标全部最优（合成测试集为 `13.00°` / `49.20` mm / `135.33` mm / `91.10%`，Table 24）。
- **真机 2D 零样本迁移（Table 6、Appendix K）**：在 Humanoids-Real 达 2D MPJPE `71.49` px、NME `0.1180`、PCK@0.1 `61.97%`（高于最强基线 `GVHMR+GMR` 的 `53.27%`）；在外部 `DHRP-H1` 基准达 PCK@0.1 `74.20%`（对比 `GVHMR+GMR` `62.06%`、`GVHMR⋆` `60.69%`）。

### 3. 消融实验与前端鲁棒性（Table 7、Table 8、Table 9）

- **关键组件消融（Table 7）**：去掉机器人原生关节角建模（`w/o Robot Artic.`）导致退化最大（MPJPE `59.954 → 72.237` mm，MPJAE `12.430° → 14.668°`）；去掉解耦根位姿分支（`w/o Decoup. Root`）主要冲击相机空间全局定位（G-MPJPE `183.218 → 213.423` mm）；去掉运动学接地与残差精修（`w/o Kinematic Grounding & Refinement`）使 MPJPE 退化至 `64.705` mm、G-MPJPE 至 `194.082` mm。
- **结构与前端对照（Table 8–9）**：普通回归器即使加入 FK 与预测 2D 关键点（`63.761` mm）仍劣于无精修的关节查询模型（`60.260` mm）；去掉检测框裁剪引导（`w/o Humanoid Detection Guided`）使 G-MPJPE 飙升至 `475.152` mm。替换前端为 `DINOv2+ViTPose-H` 可进一步将根相对 MPJPE 降至 `55.245` mm（MPJAE `11.444°`、PCK@0.3 `91.05%`），而 `V-JEPA` 在相机全局定位 G-MPJPE 上更稳（`180.049–183.218` mm vs `197.274–199.485` mm）。

## 🧮 具体实例：状态维度、接地残差上界与数据集/训练规模核对

以下均依据论文附录 G.1–G.2、Table 4–6 与 Table 18–20 的真实参数与数据做的可复算核对：

1. **精修模块输入维度与冻结/可训练参数占比（Appendix G.1）**：
   - 精修 MLP 输入向量 $\phi=[q _ 0, R _ 0, t _ 0, (\hat{x},c), \hat{x} _ 0, e _ {\mathrm{reproj}}, t _ {\mathrm{direct}}-t _ 0]$ 的总维度公式为 $d _ {\mathrm{in}} = d _ q + 6 + 3 + 3\cdot 18 + 2\cdot 18 + 2\cdot 18 + 3 = d _ q + 138$：
     - 对 **UnitreeH1**（$d _ q = 19$）：$d _ {\mathrm{in}} = 19 + 138 = \mathbf{157}$；
     - 对 **Roban**（$d _ q = 23$）：$d _ {\mathrm{in}} = 23 + 138 = \mathbf{161}$；
     - 对 **Unitree G1**（$d _ q = 29$）：$d _ {\mathrm{in}} = 29 + 138 = \mathbf{167}$；
     - 对 **FourierGR3**（$d _ q = 31$）：$d _ {\mathrm{in}} = 31 + 138 = \mathbf{169}$。
   - 视觉编码器 V-JEPA ViT-B 冻结参数量为 `86.8 M`，而可训练各头参数量合计约为 `3.1 + 0.6 + 0.7 + 0.17 = 4.57 M`，可训练参数仅占总参数量（`91.37 M`）的约 **5.00%**。
2. **有界残差精修物理上界算例（Appendix G.2）**：
   - 精修器输出经 $\tanh(\cdot)$ 限幅，设定 $\alpha _ q = 0.1(q _ {\max}-q _ {\min})$、$\alpha _ R = 10^\circ$、$\alpha _ t = 0.2\text{ m}$。以某典型关节运动范围 $[-2.5, 2.5]\text{ rad}$（全跨度 $5.0\text{ rad}$）为例，单步前馈允许的最大关节角修正严格不超过 $\pm 0.1 \times 5.0 = \pm 0.5\text{ rad}$（约 **$\pm 28.65^\circ$**），同时经 $\operatorname{clip}(\cdot, q _ {\min}, q _ {\max})$ 保证零越界；根旋转修正幅度不超过 **$10^\circ$**、相机平移修正每轴不超过 **$0.2\text{ m}$**，从而避免极端误差下出现解剖学畸变姿态。
3. **数据集构成与单本体训练窗口计数（Table 18–20、Appendix G.2）**：
   - 12 本体原始合成集共 `4,751`（Isaac Sim）`+ 2,134`（MuJoCo）`= 6,885` 段、`502,816 + 229,365 = 732,181` 帧；叠加 `Humanoids-Real`（`365` 段 / `56,437` 帧）、`Roban` 合成（`574` 段 / `60,232` 帧）及 `Roban` 真机 3D（`24` 段 / `23,170` 帧），总计 `6,885 + 365 + 574 + 24 = 7,848` 段片段、**872,020 帧**。
   - 以 **Unitree G1** 为例，从 `334` 段训练片段中按 4 FPS 提取 `2,629` 个 16 帧训练窗口，每个窗口含 `8` 个 tubelet 监督目标，共提供 `2,629 × 8 = 21,032` 个窗口–tubelet 监督样本；全 12 本体在 `3,655` 段渲染训练片段上共构成 `28,387` 个训练窗口（单本体约 `1,683–2,867` 个窗口）。
4. **核心指标对比降幅（Table 4–6）**：
   - **Humanoids-3D**：相机全局误差 `G-MPJPE` 从 `2598.000` mm（`GVHMR+GMR`）与 `320.149` mm（`HMR2⋆`）降至 `183.218` mm（较最强适应基线 `HMR2⋆` 再降 **42.8%**），根相对 `MPJPE` 从 `75.574` mm 降至 `59.954` mm（降幅 **20.7%**）。
   - **Roban 真机 3D（零样本）**：`MPJPE` 由最强基线 `RoboPose⋆` 的 `52.74` mm 降至 `42.82` mm（降幅 **18.8%**），`G-MPJPE` 由 `GVHMR+GMR` 的 `245.00` mm 降至 `199.83` mm（降幅 **18.4%**）。
   - **DHRP-H1 真机 2D（零样本）**：`PCK@0.1` 从 `GVHMR+GMR` 的 `62.06%` 提升至 `74.20%`（提升 **+12.14 个百分点**）。

## ⚠️ 局限与阅读骨架

结合论文正文与附录 H（Limitations），当前工作存在以下主要边界：

1. **按本体独立训练权重，暂不支持未见形态零样本迁移**：12+1 个本体共享同一网络架构，但各自基于专属 `RobotSpec` 独立训练模型参数（每个本体约需 RTX 4090 上 2–3 小时）；如何用单一模型跨未见人形形态泛化仍留待后续研究。
2. **真机 3D 评测仅限一台物理平台**：带精确关节状态与 AprilTag 根位姿的真机 3D 序列仅在 `Roban`（24 序列，AprilTag 标定仍存在 `1–3 cm` 一致性误差）上采集；其余 12 种本体的真机评测仅能基于人工标注 2D 关键点及固定假设内参（$f _ x=f _ y=\max(W,H)$）完成。
3. **单机器人假设与合成遮挡缺失**：当前假设画面中仅存在单个待估计人形机器人，未建模多机器人交互、人机协作接触场景，且合成训练集未引入额外合成遮挡物（Table 21）。
4. **开源状态待后续落地**：截至 2026-12-06，论文承诺公开的数据集与源码尚未在公开仓库放出，源码实现细节与下游策略闭环效果有待发布后进一步核验。
