---
layout: paper
title: "MoViC: Real-Time Humanoid Whole-Body Control from Monocular Video Streams"
zhname: "MoViC：基于单目视频流的实时人形机器人全身控制"
category: "遥操作"
arxiv: "2611.19998"
original_check: done
original_check_date: 2026-12-04
original_check_scope: "arXiv abs/HTML v1（I–V 节、式 1–17、表 I–V、图 1–10）与 PDF v1（全 16 页）交叉核验，并目视核对图 2 与图 8 数值；核对项目页 movicproject.github.io（Code 标注 coming soon）及 GitHub movicproject，确认源码尚未释出"
---

# MoViC: Real-Time Humanoid Whole-Body Control from Monocular Video Streams
**将实时单目 RGB 人体三维重建与 10 Hz→50 Hz 潜空间动力学外推（SEG）接入频域特征 $\theta$ 条件化的单阶段 Transformer 行为基础模型，无需穿戴设备与逐视频重训即可实现高动态舞蹈跟踪与双臂/单臂零样本遥操作。**

> 📅 总结日期：2026-12-04
>
> 🏷️ 板块：07 Teleoperation · 视觉遥操作 · 单目视频重建 · 频域运动表征 · 行为基础模型
>
> 🔁 独立模块轮转：06_Manipulation → **07_Teleoperation** → 08_Navigation

## 📋 基本信息

| 项目 | 内容 |
|---|---|
| **中文标题** | MoViC：基于单目视频流的实时人形机器人全身控制 |
| **英文标题** | MoViC: Real-Time Humanoid Whole-Body Control from Monocular Video Streams |
| **作者** | Yimin Han\*、Jiahui Zhang\*、Wanyue Li\*、Zeren Luo、Yeke Chen、Liu Zhao、Peizhuo Li、Xiaoyu Ji、Shihao Dong、Xuechao Chen、Zhangguo Yu、Annan Tang、Peng Lu†（\* 共同第一作者；† 通讯作者） |
| **机构** | The University of Hong Kong（香港大学）、National University of Singapore（新加坡国立大学）、Beijing Institute of Technology（北京理工大学）、EngineAI（众擎机器人） |
| **发布时间** | 2026-11-15（arXiv v1） |
| **论文** | [arXiv](https://arxiv.org/abs/2611.19998) · [PDF v1（16 页）](https://arxiv.org/pdf/2611.19998) · [HTML v1](https://arxiv.org/html/2611.19998v1) |
| **项目主页** | [movicproject.github.io](https://movicproject.github.io/)（含系统概览、真机舞蹈与遥操作视频及 [YouTube 演示](https://www.youtube.com/watch?v=BrCNflBi-qM)） |
| **代码** | 暂未开源（截至 2026-12-04，官方项目页标注 `Code (coming soon)` 且无仓库链接，核查 `github.com/movicproject` 无公开代码仓库，故不绘制源码运行时序图） |
| **原文核验** | **done（2026-12-04）**：核对 arXiv abs 提交记录，通读官方 HTML v1（I–V 节、式 1–17、表 I–V、图 1–10）并与 PDF v1（全 16 页，含图 2 与图 8 目视数值）交叉核验，同步核查项目主页与 GitHub 账号；未运行或复现实验 |

## ❓ 研究问题

用无穿戴的单目 RGB 视频驱动全尺寸人形机器人做实时全身控制，同时面临三类瓶颈（Sec. I、Sec. II）：

1. **穿戴与离线限制**：传统全身遥操作依赖昂贵且非便携的动捕系统（MoCap）或需逐人标定、久戴易诱发视觉晕动症（VIMS）的 VR 头显（HMD）；而现有视频驱动全身控制方法大多仅离线重构轨迹，或在线仅追踪稀疏头部/手部目标、甚至仍依赖 MoCap 补充根速度。
2. **单目重建质量与高频控制错配**：单帧鲁棒全身三维网格重建模型（如 SAM 3D Body）仅能以约 **10 Hz** 推理，远低于人形机器人 **50 Hz** 的策略控制频率；牺牲重建质量在遮挡与大动态下容易崩坏，而直接让控制环等待低频视觉更新则会带来明显滞后。
3. **高动态与强泛化的输入架构权衡**：通用运动跟踪策略往往通过显式堆叠多帧未来参考姿态（例如未来 10 帧）提供时序上下文，显著拉高策略输入维数与网络参数规模，同时把海量运动库视作无结构样本集合，未能利用局部分段周期与频域结构来辅助泛化。

## 🔧 核心方法

### 1. 运动库构建与并行可微运动重定向（Sec. III-A，式 1）

汇总 AMASS、LAFAN1、Motion-X++、OMOMO 与自采运动数据，统一转换至公共人体表征后重采样，并通过 GPU 并行前向运动学与自动微分将运动批量重定向至 24-DoF **EngineAI PM01** 人形机器人（式 1）：

$$\min _ {\mathbf{q},\mathbf{T},s,\{s _ {ij}\}}\;\lambda _ {\mathrm{g}}\sum _ {t,i}\|\mathbf{p} _ {i,t}-s\mathbf{y} _ {i,t}\| _ {2}^{2}+\lambda _ {\mathrm{l}}\sum _ {t,(i,j)\in\mathcal{E}}\|s _ {ij}\Delta\mathbf{p} _ {ij,t}-s\Delta\mathbf{y} _ {ij,t}\| _ {2}^{2}+\lambda _ {\mathrm{r}}\sum _ {t,k\in\mathcal{K}}d _ {\mathrm{SO}(3)}^{2}\!\left(\mathbf{R} _ {k,t},\mathbf{R}^{\mathrm{h}} _ {k,t}\right)+\mathcal{R}$$

其中联合优化根位姿 $\mathbf{T}$、关节角 $\mathbf{q}$ 与全局/连杆对缩放因子 $s,\{s _ {ij}\}$，分别约束关键点全局位置（$\lambda _ {\mathrm{g}}$）、连通关节对局部相对矢量（$\lambda _ {\mathrm{l}}$）、指定连杆 $\mathrm{SO}(3)$ 旋转对齐（$\lambda _ {\mathrm{r}}$）及关节限位/速度与时间平滑正则 $\mathcal{R}$（通过有效帧掩码剔除补齐帧）。

### 2. 双目标频域运动编码器（Sec. III-C2，式 6–11，表 II）

对 30 Hz 参考序列上的每帧 57 维状态 $\mathbf{s}_n\in\mathbb{R}^{57}$（基座线速度与角速度、投影重力、24 关节位置与速度），构造长度 $H=31$（约 1 s）的尾随窗 $\mathbf{S}_n=[\mathbf{s} _ {n-H+1},\ldots,\mathbf{s}_n]\in\mathbb{R}^{57\times 31}$，经 3 层宽度 `[768, 768, 768]`、核长 31、same padding 的 1D 卷积（BN + ELU，式 6）压至 $c=64$ 个潜通道 $\mathbf{Z}_n\in\mathbb{R}^{64\times 31}$。再对每通道做可微实数 FFT 估计频率 $f _ {n,k}$、幅值 $\alpha _ {n,k}$、偏置 $b _ {n,k}$，并用线性头加 $\operatorname{atan2}$ 估计相位 $\phi _ {n,k}$，按式（7）正弦重构并解码回 $\widehat{\mathbf{S}}_n$：

$$\widehat{z} _ {n,k}(\tau)=\alpha _ {n,k}\sin\!\left(2\pi(f _ {n,k}\tau+\phi _ {n,k})\right)+b _ {n,k}$$

MoViC 为同一编码器—解码器结构设计了**两种互补训练目标（式 8a–8b）**：

- **局部重建编码器（$\mathcal{L} _ {\mathrm{local}}$，式 8b，$M=1$）**：仅重建当前窗本身，允许 $(\mathbf{f}_n,\boldsymbol{\alpha}_n,\mathbf{b}_n)$ 随舞蹈等非周期或风格切换动作逐窗变化。训练后冻结参数，输出 320 维无跳变周期参数向量（式 9）：

$$\widetilde{\boldsymbol{\theta}}^{\mathrm{tail}} _ {n}=\big[\mathbf{f} _ {n};\boldsymbol{\alpha} _ {n};\mathbf{b} _ {n};\sin(2\pi\boldsymbol{\phi} _ {n});\cos(2\pi\boldsymbol{\phi} _ {n})\big]\in\mathbb{R}^{320}$$

  取前瞻偏移 $\delta=+10$（30 Hz 下约 0.333 s，覆盖 $[n_t-20,n_t+10]$），作为策略的频率域目标窗 $\mathbf{G}_t=\widetilde{\boldsymbol{\theta}}^{(+10)} _ {n_t}\in\mathbb{R}^{320}$（式 10–11）。
- **周期潜空间动力学外推器（$\mathcal{L} _ {\mathrm{periodic}}$，式 8a，$M=15$）**：固定当前窗的 $(\mathbf{f}_n,\boldsymbol{\alpha}_n,\mathbf{b}_n)$，仅按 $\boldsymbol{\phi}_n+i\,\mathbf{f}_n\Delta t$ 推进相位并解码未来 $M-1$ 步窗口，用于在部署期从低频视觉估计生成 50 Hz 中间参考。

### 3. 实时单目视频处理与异步外推模块 SEG（Sec. III-C1、III-C3，式 12）

- **10 Hz 单帧三维人体重建与 GMR 重定向**：单槽图像缓冲保存最新带时间戳的 1080p@30fps 帧（水平固定安装，重力矢量在相机系固定为 $(0,1,0)$，内参由 MoGe-2 估算）。TensorRT **YOLO11-pose** 检测人体框（仅当画面中**恰好存在 1 人**且置信度 $>0.75$ 时继续）→ **SAM 3D Body**（DINOv3 骨干 + 相机射线条件 + MHR 头，跳过手部解码）输出 $18439\times 3$ 网格与根平移/全局朝向并经 IK 精修 → 通过预计算重心坐标映射到 SMPL，提取 1500 个中心化顶点（$\mathbb{R}^{4500}$）经轻量 MLP 回归 6D 全局朝向、63D 身体姿态（21 关节轴角）与 10D 体型参数 → SMPL 正向运动学得到 24 关节（可选滑动窗平滑 MLP）后，由 **GMR** 实时重定向至 EngineAI PM01。
- **异步 10 Hz→50 Hz 潜空间外推与测量锚定（式 12）**：每次接受视觉更新即刷新长度为 $H$ 的滚动缓存并编码潜参数；在两次视觉更新之间，外推器以 50 Hz 推进相位并解码 $\mathbf{d} _ {t+i}$，但只将**增量**叠加到最新测量状态 $\mathbf{x}_t$ 上（式 12）：

$$\hat{\mathbf{x}} _ {t+i}=\mathbf{x} _ {t}+\big(\mathbf{d} _ {t+i}-\mathbf{d} _ {t}\big),\qquad i=1,\dots,k$$

  由此抵消当前帧与预测帧共享的重建系统偏置；同时依据近期缓存上的多步预测误差进行一致性校验，超阈值更新会被拒收并继续从上一次已接受状态外推。

### 4. Transformer Actor 与单阶段非对称 PPO（Sec. III-B、III-D，式 2–5、13–16，表 I）

- **紧凑型 5-Token Transformer Actor（1182 维，式 13–15）**：将 10 帧本体感知历史 $\mathbf{o} _ {t-9:t}\in\mathbb{R}^{810}$（每帧 81 维：24 关节角/角速度、上步动作、航向系根角速度与 6D 切向-法向姿态）、单帧显式下一步参考 $\mathbf{r}^{\mathrm{next}} _ t\in\mathbb{R}^{52}$ 与拆成两块的 $\theta$ 目标窗 $\mathbf{G} _ {t,1},\mathbf{G} _ {t,2}$（合计 320 维）分别经独立 $\operatorname{MLP} _ p,\operatorname{MLP} _ r$ 与共享 $\operatorname{MLP} _ \theta$ 映射至 $D=768$，拼上可学习查询向量 $\mathbf{q} _ {\mathrm{qry}}\in\mathbb{R}^{768}$ 组成序列 $\mathbf{X} _ t=[\mathbf{u}^q,\mathbf{u}^{\mathrm{prop}} _ t,\mathbf{u}^{\mathrm{ref}} _ t,\mathbf{u}^{\theta} _ {t,1},\mathbf{u}^{\theta} _ {t,2}]$。加入 4 类 token 类型嵌入与正弦位置编码后，送入 4 层 post-LN 全双向自注意力 Transformer Encoder（6 头×128、FFN 1024、ReLU、无 dropout），取查询位输出经 LayerNorm 与 3 层宽度 1024 ELU MLP + $\tanh$ 动作头输出 24 维关节位置 PD 目标。
- **单阶段非对称 PPO（式 3、5、16，表 I）**：训练期冻结参考运动编码器（式 16 施以 $\operatorname{sg}[\mathbf{G}_t]$），无需教师—学生蒸馏或 MoE；特权 Critic（4 层×1024 ELU MLP）接收 10 帧 459 维特权状态与 10 帧未来参考（不接收 $\theta$）。奖励由躯干位置/朝向（权重 0.5/0.5）及 12 个跟踪连杆的位置/朝向/线速度/角速度（权重均为 1.0）组成跟踪项 $r^{\mathrm{track}}$，叠加动作变化率（$-0.3$）、关节超限（$-1.0$）与非允许连杆（除双足与双前臂共 4 个连杆外受力 $>1\,\mathrm{N}$）接触惩罚（$-0.1$）构成正则项 $r^{\mathrm{reg}}$；配合按完成率与误差动态调权的自适应采样，在 4×A100 上以 $\epsilon=0.1,\gamma=0.99,\lambda=0.95$ 从零完成训练。

### 方法流程图（依据论文 Fig. 2 与 Sec. III）

<div class="mermaid">
flowchart TD
    D1["人类动作库 AMASS / LAFAN1 / Motion-X++ / OMOMO / 自采"] --> D2["式 1 并行可微运动重定向至 24-DoF PM01"]
    D2 --> E1["冻结局部重建编码器 L_local M=1 提取 320D theta(+10)"]
    D2 --> T1["单步显式目标 r_next (52D) + 本体感知历史 (810D)"]
    E1 --> T2["5-Token Transformer Actor（4 层 Encoder + 查询位输出 24D PD 目标）"]
    T1 --> T2
    C1["训练期虚线分支：10 帧 459D 特权状态 + 10 帧未来参考"] --> C2["特权 Critic MLP + 单阶段 PPO（式 16 sg 阻断编码器梯度）"]
    C2 -.->|更新策略权重| T2

    V1["部署期：固定水平单目 RGB（1080p@30fps + 单槽最新帧）"] --> V2["YOLO11-pose 单人检测 + SAM 3D Body MHR 转 SMPL（~10 Hz）"]
    V2 --> V3["GMR 实时重定向 + FLD 周期潜动力学外推 L_periodic M=15"]
    V3 --> V4["式 12 测量锚定增量更新 + 误差门控拒收异常帧（输出 50 Hz）"]
    V4 -->|替换训练参考输入| T2
    T2 --> R1["EngineAI PM01 真机 50 Hz 闭环执行（舞蹈跟踪 / 双臂与单臂遥操作）"]
</div>

## 📊 实验与主要贡献

全部结果摘自论文表 III–V、图 4、图 8 与第 IV 节真机实验：

- **10 Hz→50 Hz 潜空间动力学外推显著优于线性外推（表 III）**：在视觉更新间隔外推中，FLD 的关节位置 RMSE 为 **0.0655 rad**、速度 RMSE 为 **1.2372 rad/s**；线性外推对应误差高达 **0.7561 rad** 与 **8.6816 rad/s**。
- **$\theta$ 目标窗在更高成功率下大幅压缩输入维数（表 IV）**：保持 10 帧 810D 本体历史不变，对比四种参考配置：
  - `1 future frame`（$\mathbb{R}^{862}$）：MPJPE **0.47 rad**、MPJVE **4.80 rad/s**、成功率 **90%**；
  - `10 future frames`（$\mathbb{R}^{1330}$）：MPJPE **0.28 rad**、MPJVE **4.55 rad/s**、成功率 **95%**；
  - `θ with 10 frames`（$\mathbb{R}^{1650}$）：MPJPE **0.28 rad**、MPJVE **4.45 rad/s**、成功率 **99%**；
  - `θ with 1 frame`（$\mathbb{R}^{1182}$，MoViC）：MPJPE **0.25 rad**、MPJVE **4.30 rad/s**、成功率 **99%**——相对 10 帧显式预览将输入维数降低 **11.1%**、相对 `θ with 10 frames` 降低 **28.4%**，且位置/速度误差最低。
- **实时单目重建 SEG 对比（表 V）**：在 EMDB-1（17 段序列、13.5 分钟有效帧）上以 50 Hz 输出评测，SEG 五项指标全部最优：MPJPE **117.54 mm**（GVHMR+GMR 123.45 / HybrIK+GMR 189）、PA-MPJPE **68.76 mm**（75.15 / 122.76）、PVE **130.5 mm**（135.3 / 225）、3D PCK@150mm **60.14%**（58.14% / 47.92%）、AUC **45.49%**（38.82% / 27.15%）。在高动态舞蹈 Bencaogangmu（1400 帧 @ 50 Hz）上，SEG 四项最优：MPJPE **123.625 mm**、PA-MPJPE **96 mm**、PVE **114.5 mm**、3D PCK **53.19%**（AUC **31.46%** 仅微低于 GVHMR+GMR 的 **31.81%**）。
- **未见舞蹈视频跟踪横评（Sec. IV-D2、图 7–8，MuJoCo / PM01）**：所有对比策略均在同一参考库与 PM01 本体下复现训练（TWIST 接入 SEG 重建），图 8 在未见《本草纲目》视频上的定量误差全由 MoViC 领先：
  - `MPJPE`（23 关节）：MoViC **0.0995 rad** < SONIC **0.1054 rad** < OmniH2O **0.1104 rad** < TWIST **0.1255 rad**；
  - `MPJVE`：MoViC **0.6946 rad/s** < SONIC **0.7094 rad/s** < OmniH2O **0.8467 rad/s** < TWIST **0.8949 rad/s**；
  - `MPKPE`（14 关键点）：MoViC **45.28 mm** < SONIC **47.62 mm** < OmniH2O **52.16 mm** < TWIST **53.61 mm**。
- **频域隐空间语义结构与真机部署（Sec. III-C2、IV-A、IV-E，图 4、图 9–10）**：
  - 将 192D 无相位特征 $[\mathbf{f}_n;\boldsymbol{\alpha}_n;\mathbf{b}_n]$ 在 3 s 窗（步长 1 s）平均并用 50D PCA 降维后，按 clip 分组 5 折交叉验证 $k$-NN（$k=15$）单窗准确率达 **0.91**、clip 多数投票达 **0.94**（随机水平约 0.42；作者注明预处理在全集拟合，属转导式类别区分分析）。
  - 单台 RTX 5090 + Logitech BRIO（1920×1080@30fps）实机驱动 **EngineAI PM01**，同一策略无需任务重训即可完成《本草纲目》等高动态舞蹈（含单脚支撑抬腿）以及两项非周期接触遥操作：（a）双臂夹持竖立纸箱、抬升倾斜、转身并侧放于侧桌；（b）**139 s** 连续会话中单手穿钩提袋手柄、迈步搬运至桌面并无拖拽抽出（图像追踪袋体位移 $\le 1$ 像素），在未观测物体与接触力的情况下依靠本体感知稳定负载。

## 🧮 具体实例：输入维数拆解、表 IV 核验与 10 Hz→50 Hz 外推收益

以下均基于论文式（4）、式（13）、表 III–IV 与图 8 汇报的原数字做可复算拆解（非新增实验）：

1. **Actor 输入维数与嵌入层参数节省（式 4、13 + 表 IV）**：
   - 本体感知单帧 `81` 维由 `24`（关节位置）+ `24`（关节速度）+ `24`（上步动作）+ `3`（根角速度）+ `6`（6D 朝向）构成，10 帧历史占 `10 × 81 = 810` 维；单步显式参考占 `52` 维（10 帧显式预览为 `10 × 52 = 520` 维）；$\theta$ 目标窗占 `5 × 64 = 320` 维。
   - 表 IV 四种输入总维数逐一对应：`810 + 52 = 862`（`1 future frame`）、`810 + 520 = 1330`（`10 future frames`）、`810 + 520 + 320 = 1650`（`θ with 10 frames`）、`810 + 52 + 320 = 1182`（`θ with 1 frame`）。
   - 相对 `10 future frames`，MoViC 总输入维数减少 `(1330 - 1182) / 1330 ≈ 11.13%`（论文取 `11.1%`）；相对 `θ with 10 frames` 减少 `(1650 - 1182) / 1650 ≈ 28.36%`（论文取 `28.4%`），且显式参考流由 10 帧缩为 1 帧共省去 `9 × 52 = 468` 维输入，当参考嵌入 MLP 首层宽度为 $d$ 时直接减少 `468d` 个权重。
   - **表文数值一致性注记**：按表 IV 原值，MoViC 相对 `10 future frames` 将 MPJPE 从 `0.28` 降至 `0.25 rad`（降幅 `0.03 / 0.28 ≈ 10.71%`）、MPJVE 从 `4.55` 降至 `4.30 rad/s`（降幅 `0.25 / 4.55 ≈ 5.49%`），与正文 10.7% / 5.5% 一致；不过表中成功率由 `95%` 升至 `99%` 实为 **+4 个百分点**（正文该句写成“2 percentage points”），且正文前句提及“five variants”而表 IV 实列 4 组，属于原文行文小笔误，阅读时以表 IV 实列值为准。
2. **10 Hz→50 Hz 外推步频与 RMSE 降幅（Sec. III-C3、表 III）**：
   - 控制步长 `1 / 50 = 0.02 s = 20 ms`，约 10 Hz 视觉帧间隔 `1 / 10 = 0.10 s = 100 ms`，即每两次视觉更新之间需要由外推模块提供约 `50 / 10 = 5` 个控制周期的参考流。
   - 相对线性外推，采用式（8a）训练的 FLD 潜空间动力学外推将位置 RMSE 从 `0.7561` 降至 `0.0655 rad`（相对减少 `(0.7561 - 0.0655) / 0.7561 ≈ 91.34%`），速度 RMSE 从 `8.6816` 降至 `1.2372 rad/s`（相对减少 **85.75%**）。
3. **未见舞蹈跟踪对比增益（图 8）**：
   - 对比图 8 中次优视觉跟踪基线 SONIC，MoViC 将 MPJPE 从 `0.1054` 降至 `0.0995 rad`（降低 `5.60%`）、MPJVE 从 `0.7094` 降至 `0.6946 rad/s`（降低 `2.09%`）、MPKPE 从 `47.62` 降至 `45.28 mm`（降低 `4.91%`）；相对 OmniH2O 的 `52.16 mm`，MPKPE 绝对减少 `6.88 mm`（约 `13.19%`）。

## ⚠️ 局限与阅读骨架

- **阅读骨架**：问题（穿戴负担、10 Hz/50 Hz 异步错配、堆叠未来参考帧输入膨胀）→ 方法（式 1 并行可微重定向 + 式 8a/8b 双目标频域编码器 + SEG 异步 10→50 Hz 测量锚定外推 + 5-Token Transformer Actor 与单阶段非对称 PPO）→ 实验（表 III 外推对比、表 IV $\theta$ 消融、表 V EMDB/舞蹈重建对比、图 8 未见舞蹈误差对比、图 9–10 PM01 真机舞蹈与双/单臂遥操作）→ 局限与展望。
- **主要局限与边界**：
  1. **相机与人数约束**：部署默认采用水平固定外置单目摄像头且由 YOLO11-pose 限定**单人场景**（仅恰检测到 1 人且置信度 $>0.75$ 时推理），尚未支持搭载于机器人头部的移动第一视角（egocentric）相机；
  2. **缺少手部解码与物体/触觉感知**：在线重建省略手部网格，且重建模块与 WBC 策略均不观测被操作物体与接触力，单目深度线索有限，精细操作仍需人类操作者依托视觉反馈微调、依靠本体感知被动稳住负载；
  3. **长期遮挡与突变动作外推风险**：Sec. V 明确指出潜空间相位推进无法保证在长时间遮挡或动作剧烈突变下的预测精度，且基于历史缓冲预测误差的拒收机制仅校验与已学运动模型的一致性，不能捕捉全部错误视觉估计；
  4. **可复现性与表文小瑕疵**：截至 2026-12-04 项目页仅标注 `Code (coming soon)`、官方代码尚未公开，本笔记未绘制源码运行时序图且未运行代码复现；此外原文第 IV-C 节文字表述（“five variants”“2 percentage points”）与表 IV 实列行存在轻微笔误，Sec. IV-D1 正文提及 Accel 指标而表 V 未另列该列。
