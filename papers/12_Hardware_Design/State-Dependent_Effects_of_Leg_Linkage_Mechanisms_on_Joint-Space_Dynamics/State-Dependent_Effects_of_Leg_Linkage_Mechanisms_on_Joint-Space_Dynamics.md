---
layout: paper
title: "State-Dependent Effects of Leg Linkage Mechanisms on Joint-Space Dynamics in Humanoid Robots"
zhname: "腿部连杆机构对人形机器人关节空间动力学的状态相关影响"
category: "硬件设计"
arxiv: "2612.03166"
original_check: done
original_check_date: 2026-12-09
original_check_scope: "arXiv abs/HTML v1 与 PDF v1（全 8 页：I–VII 节、附录、式 1–30、表 I–III、图 1–5）交叉核验；原文及网络检索均未发现公开项目主页或开源代码仓库，未运行真机或仿真复现"
---

# State-Dependent Effects of Leg Linkage Mechanisms on Joint-Space Dynamics in Humanoid Robots
**显式推导人形机器人腿部连杆机构在关节空间中的状态相关反射惯量、速度耦合力矩与映射摩擦模型，并在 85 kg 人形机器人 RHP Kaleido7 的仿真与悬空真机系统辨识中证明：常规串联关节近似仅在小幅度慢速运动下够用，而在大行程、高动态运动下显式连杆建模可将深蹲关节角预测 RMSE 降低约 32%。**

> 📅 总结日期：2026-12-09
>
> 🏷️ 板块：12 Hardware Design · 腿部连杆机构 · 关节空间动力学 · Sim-to-Real 系统辨识
>
> 🔁 独立模块轮转：11_Simulation_Benchmark → **12_Hardware_Design** → 13_Physics-Based_Animation

## 📋 基本信息

| 项目 | 内容 |
|---|---|
| **中文标题** | 腿部连杆机构对人形机器人关节空间动力学的状态相关影响 |
| **英文标题** | State-Dependent Effects of Leg Linkage Mechanisms on Joint-Space Dynamics in Humanoid Robots |
| **作者** | Kenya Mori¹、Shoichi Matsuda¹、Taiki Ishigaki¹、Mehdi Benallegue²、Marwan Hamze¹、Soh Yukizaki³、Eiichi Yoshida¹ |
| **机构** | ¹ Tokyo University of Science · ² CNRS–AIST (JRL), AIST · ³ Kawasaki Heavy Industries, Ltd. |
| **发布时间** | 2026-12-02（arXiv v1） |
| **发表/版权说明** | 预印本首页标注 `© 2026 IEEE`（尚未标注具体会议卷期） |
| **论文** | [arXiv 摘要](https://arxiv.org/abs/2612.03166) · [HTML v1](https://arxiv.org/html/2612.03166v1) · [PDF v1（8 页）](https://arxiv.org/pdf/2612.03166) |
| **项目主页** | 未在原文及检索中发现独立官方项目主页 |
| **开源源码** | 未在原文及检索中发现公开代码仓库；故不绘制源码运行时序图 |
| **原文核验** | **done（2026-12-09）**：已核对 arXiv 摘要页、通读官方 HTML v1 与 PDF v1 全 8 页（I–VII 节、附录、式 1–30、表 I–III、图 1–5）；确认无公开源码与项目主页，未运行仿真或真机实验 |

## 🎯 一句话总结

为了降低腿部远端惯量，现代人形机器人普遍在髋、膝、踝采用并联或交叉连杆机构，但仿真器（如 Unitree G1 / Booster T1 常用配置）往往直接用独立旋转关节做**串联近似**。本文从能量平衡出发，把连杆几何映射、电机/连杆反射惯量、几何诱导速度相关项与映射摩擦统一写进关节空间动力学模型（无需在物理引擎里显式搭建闭环约束），并在 **RHP Kaleido7（85 kg，32 DoF）** 上通过 MuJoCo 仿真与真机系统辨识证明：**连杆效应随运动幅度与加速度剧烈放大——高动态工况下被忽略的反射惯量变化与速度项可达低激励工况的 4.66–6.12 倍，而大行程深蹲时完整连杆模型 $\mathcal{M} _ 3$ 相比串联近似 $\mathcal{M} _ 1$ 可将关节角 RMSE 从 0.034 rad 降至 0.023 rad（降幅约 32%）**。

## ❓ 研究问题

1. **串联近似隐藏了状态相关的传动特性**：很多真机底层控制器把连杆解算封装在固件内，而仿真模型又直接用独立旋转关节替代连杆。虽然简化了 URDF/MJCF 建模并降低了计算开销，却忽略了随关节构型 $q _ j$ 变化的力矩传递比与有效刚度/阻尼，可能放大 Sim-to-Real 差距（Sec. I–II）。
2. **闭环显式建模代价高，且尚不清楚何时「必须建模」**：虽然可以在 MJX 或 Isaac Lab 中直接建出完整闭环连杆，但建模工作量大、仿真变慢；更关键的是，**到底在什么运动范围与速度条件下，串联近似或常值雅可比近似会失效**，此前缺乏系统量化（Sec. I–II）。
3. **缺关节力矩传感器下的真机验证**：RHP Kaleido7 未配备关节力矩传感器，如何通过低增益悬空激励与分布外（out-of-range）动作验证，将连杆动力学效应与接触载荷摩擦分离并做公平对比（Sec. V）？

## 🔧 核心方法

### 1. 广义坐标分解与统一关节空间动力学（Sec. III-A–C）

论文将传动链拆为三组等维广义坐标：**关节坐标** $q _ j$、**连杆输入坐标**（如推杆长度 $L _ {\text{Rod}}$）$q _ r$、**执行器坐标**（电机转角）$q _ a$，通过两级几何映射串联：

$$q _ r = f _ 1(q _ j), \quad q _ a = f _ 2(q _ r), \quad J _ 1 := \frac{\partial q _ r}{\partial q _ j}, \quad J _ 2 := \frac{\partial q _ a}{\partial q _ r}, \quad J := J _ 2 J _ 1$$

忽略传动弹性储能后，由电机端、连杆输入端与关节端的功率平衡（Eq. 7），得到紧凑的**关节空间等效动力学**（Eq. 12）：

$$\tau _ j = J^T \tau _ a - M _ {\text{eq}}(q _ j)\ddot{q} _ j - h _ {\text{eq}}(q _ j, \dot{q} _ j) - \tau _ {f,\text{eq}}(q _ j, \dot{q} _ j)$$

其中包含四个随状态变化的核心项（Eq. 9–11）：
- **状态相关力矩传递**：$J^T \tau _ a$；
- **等效反射惯量矩阵**：$M _ {\text{eq}}(q _ j) := J^T I _ a J + J _ 1^T I _ r J _ 1$；
- **几何诱导速度相关项**（源于 $\dot{J} = \dot{J} _ 2 J _ 1 + J _ 2 \dot{J} _ 1$）：$h _ {\text{eq}}(q _ j, \dot{q} _ j) := (J^T I _ a \dot{J} + J _ 1^T I _ r \dot{J} _ 1)\dot{q} _ j$；
- **等效关节摩擦**：$\tau _ {f,\text{eq}}(q _ j, \dot{q} _ j) := J^T \tau _ {f,a}(J\dot{q} _ j) + J _ 1^T \tau _ {f,r}(J _ 1\dot{q} _ j) + \tau _ {f,j}(\dot{q} _ j)$。

### 2. 三种不同近似层级的对比模型（Sec. III-D & Table I）

| 模型 | 力矩传递 $J^T \tau _ a$ | 反射惯量 $M _ {\text{eq}}(q _ j)\ddot{q} _ j$ | 速度相关项 $h _ {\text{eq}}(q _ j,\dot{q} _ j)$ | 摩擦项 $\tau _ {f,\text{eq}}$ | 辨识参数（每关节） |
|---|---|---|---|---|---|
| **$\mathcal{M} _ 1$（串联近似）** | 关节级 PD $\tau _ {\text{PD}j}$ | 常值对角阵 $I _ {\text{const}}\ddot{q} _ j$ | 忽略 | 仅关节侧 $\tau _ {f,j}(\dot{q} _ j)$ | 3 个（$K _ p, K _ d, F _ c$） |
| **$\mathcal{M} _ 2$（仅状态相关力矩映射）** | 推杆级 PD 经 $J _ 1^T$ 映射 | 常值对角阵 $I _ {\text{const}}\ddot{q} _ j$ | 忽略 | 仅关节侧 $\tau _ {f,j}(\dot{q} _ j)$ | 2 个（$D, F _ c$；增益固定为真机推杆增益） |
| **$\mathcal{M} _ 3$（完整连杆动力学）** | 推杆级 PD 经 $J _ 1^T$ 映射 | 状态相关 $M _ {\text{eq}}(q _ j)\ddot{q} _ j$（MuJoCo 逐帧更新 armature） | 保留 $h _ {\text{eq}}$（MuJoCo 用状态相关关节阻尼表示） | 推杆侧 + 关节侧映射摩擦 | 5 个（$D _ r, F _ {c,r}, D, F _ c, I _ r$ 对应元素） |

### 3. RHP Kaleido7 下肢两类连杆机构特化（Sec. IV & Appendix）

RHP7（约 85 kg，32 DoF）每条腿除髋偏航（crotch yaw）外，其余 5 个关节均由「电机 + 同步带 + 滚珠丝杠 + 推杆」线性执行器驱动：
- **髋/踝 Roll-Pitch 耦合闭链连杆**（Fig. 2b）：左右两根线性推杆 $q _ r = [L _ {\text{Rod},L}, L _ {\text{Rod},R}]^T$ 协同驱动双轴转动，同向运动产生 Pitch、反向运动产生 Roll。给定常值丝杠导程比 $G _ {\text{RP}}$ 与对称推杆惯量阵 $I _ r$，附录式（28–30）证明 $M _ {\text{eq}}$ 与 $h _ {\text{eq}}$ 的矩阵项自然退化为对角阵，即 Roll 与 Pitch 的反射惯量与速度耦合实现解耦。
- **膝 Pitch 交叉连杆**（Fig. 2d）：双电机共驱一根滚珠丝杠，经交叉四杆机构转换。单自由度标量形式下，前向运动学由圆交点 $C(\cdot)$ 几何求解（Eq. 14a–d），$J _ 1 = 1 / J _ {\text{knee}}$、$J _ 2 = G _ {\text{knee}}$，得到：
  $$M _ {\text{eq}}(q _ j) = \frac{1}{J _ {\text{knee}}^2}\left(I _ {\text{mot,knee}}G _ {\text{knee}}^2 + I _ r\right), \quad h _ {\text{eq}}(q _ j, \dot{q} _ j) = -\frac{\dot{J} _ {\text{knee}}}{J _ {\text{knee}}^3}\left(I _ {\text{mot,knee}}G _ {\text{knee}}^2 + I _ r\right)\dot{q} _ j$$

### 方法流程图（依据论文 Sec. III–V 与 Fig. 1–2）

<div class="mermaid">
flowchart TD
    A["RHP7 下肢连杆几何与线性执行器<br/>（髋/踝耦合并联 + 膝交叉连杆）"] --> B["两级几何映射<br/>q_r = f_1(q_j), q_a = f_2(q_r) → J = J_2 J_1"]
    B --> C["能量平衡推导关节空间动力学<br/>M_eq(q_j), h_eq(q_j, dq_j), tau_f_eq"]
    C --> D["构建三层级仿真对比模型<br/>M1 串联近似 / M2 仅力矩映射 / M3 完整连杆"]
    D --> E["MuJoCo 10 kHz 仿真评估<br/>深蹲加速度 1.0→10.0 rad/s^2（膝屈曲 7.2°→71.6°）"]
    D --> F["RHP7 悬空真机 500 Hz 低增益实验<br/>Optuna TPE (1000 trials) 辨识 0.1–0.5 Hz 扫频深蹲"]
    F --> G["分布外泛化验证<br/>方波踝运动 / 68.0° 大幅度深蹲 / 大范围迈步"]
</div>

## 📊 实验与主要结论

### 1. 仿真量化：高速大行程下连杆诱导力矩不可忽略（Sec. V-A, VI-A, Table III）

在 MuJoCo（10 kHz 物理步、500 Hz 控制）中令机器人跟踪 1 s 周期深蹲轨迹，加速度幅值由 $1.0\text{ rad/s}^2$ 增至 $10.0\text{ rad/s}^2$（膝关节屈曲范围由 $7.2^\circ$ 增至 $71.6^\circ$），比较状态相关雅可比与时间平均常值雅可比的差异 $\Delta \tau _ {\text{reflected}} = \tau _ {\text{reflected}}^{\text{state}} - \tau _ {\text{reflected}}^{\text{const}}$ 及 $\tau _ {\text{vel}}$（低激励 $3 \le t < 8\text{ s}$ → 高激励 $8 \le t \le 13\text{ s}$）：

| 关节 | $\Delta \tau _ {\text{reflected}}$ RMS [Nm] | 占总力矩比例 [%] | $\tau _ {\text{vel}}$ RMS [Nm] | 占总力矩比例 [%] |
|---|---|---|---|---|
| **髋俯仰（Crotch Pitch）** | 0.074 → 0.399 | 0.626 → 2.249 | 0.035 → 0.213 | 0.295 → 1.199 |
| **膝俯仰（Knee Pitch）** | **0.864 → 4.160** | **1.457 → 4.258** | **0.515 → 2.404** | **0.869 → 2.461** |
| **踝俯仰（Ankle Pitch）** | 0.129 → 0.630 | 1.300 → 3.470 | 0.060 → 0.284 | 0.608 → 1.563 |

- 三个关节在高激励下的连杆诱导力矩 RMS 均为低激励的 **4.66–6.12 倍**，占关节总力矩 **1.20%–4.26%**；且 $\Delta\tau _ {\text{reflected}}$ 的尖峰集中在运动极值与加速度反向处。

### 2. 真机系统辨识与分布外验证（Sec. V-B, VI-B, Fig. 4–5）

在悬空 RHP7 上采用**站立增益 1/10 的低推杆增益**（放大动力学误差敏感度：$K _ {p,r} = 1.082\times 10^5\text{ N/m}$［髋/踝］、$1.127\times 10^5\text{ N/m}$［膝］）采集 10 s 扫频（0.1–0.5 Hz，最大屈膝 $24.0^\circ$）进行 Optuna TPE（1,000 次试验）辨识，并在三条未见轨迹上测试三关节综合角度 RMSE：

- **辨识范围附近（方波踝运动）**：三模型 RMSE 相近，$\mathcal{M} _ 2$ 略高于 $\mathcal{M} _ 1$，说明**在接近辨识工况的小幅运动中，串联近似配合辨识已基本够用，仅加力矩映射未必更优**。
- **大幅度深蹲（最大屈膝 $68.0^\circ$，约为辨识幅度的 3 倍）**：$\mathcal{M} _ 1 = 0.034\text{ rad} \rightarrow \mathcal{M} _ 2 = 0.030\text{ rad} \rightarrow \mathcal{M} _ 3 = 0.023\text{ rad}$（**$\mathcal{M} _ 3$ 较 $\mathcal{M} _ 1$ 误差降低约 32%**）。从 Fig. 5 踝关节垂向高度曲线可见，$\mathcal{M} _ 1$ 的误差在深屈膝极值处急剧增大。
- **大范围迈步（垂向 0.31 m、水平 0.2 m，10 s）**：所有模型误差均有所上升，但 **$\mathcal{M} _ 3$ 依然取得最低 RMSE**。

## 🧮 具体实例：为什么大行程下串联近似误差会骤增？

以论文表 III 中效应最显著的**膝俯仰关节（Knee Pitch）**与**深蹲验证实验**（Fig. 4）为例，直接按原文数据算一笔账：

1. **低激励 vs 高激励的非线性放大**：在仿真深蹲中，当膝关节屈曲范围从 $7.2^\circ$（低激励）扩大到 $71.6^\circ$（高激励，约 10 倍角度行程）时：
   - 反射惯量偏差 $\Delta\tau _ {\text{reflected}}$ RMS 从 **0.864 Nm** 跃升至 **4.160 Nm**（放大 **4.81 倍**），占总关节力矩比从 **1.457%** 升至 **4.258%**；
   - 速度相关力矩 $\tau _ {\text{vel}}$ RMS 从 **0.515 Nm** 跃升至 **2.404 Nm**（放大 **4.67 倍**），占总力矩比从 **0.869%** 升至 **2.461%**。
   - 从式（20）可见根源：膝关节等效反射惯量与传动雅可比平方成反比 $M _ {\text{eq}}(q _ j) \propto 1/J _ {\text{knee}}^2$，而速度项 $h _ {\text{eq}} \propto -\dot{J} _ {\text{knee}} / J _ {\text{knee}}^3$。当深蹲接近屈膝极值、$J _ {\text{knee}}$ 偏离均值且加速度反向时，常值惯量近似会直接丢掉超过 4 Nm 的动态力矩。
2. **真机预测误差的拆解**：在 $68.0^\circ$ 深蹲（约为 $24.0^\circ$ 辨识轨迹幅度的 **2.83 倍**）中，三模型跨关节角度 RMSE 依次为：
   - $\mathcal{M} _ 1$（串联近似）：**0.034 rad**（约 $1.95^\circ$）
   - $\mathcal{M} _ 2$（仅加入 $J _ 1^T$ 力矩映射）：**0.030 rad**（下降 **0.004 rad**，约 **11.8%**）
   - $\mathcal{M} _ 3$（再补齐 $M _ {\text{eq}}(q _ j)$、$h _ {\text{eq}}$ 与映射摩擦）：**0.023 rad**（较 $\mathcal{M} _ 1$ 累计下降 **0.011 rad**，即论文报告的约 **32%** 降幅）。
   这说明在超出辨识构型域的大行程动作中，**只改力矩映射（$\mathcal{M} _ 2$）只解决了一小部分问题，反射惯量随构型变化与速度/摩擦映射项贡献了更主要的精度提升**。

## ⚠️ 局限与阅读骨架

- **研究问题**：人形腿部连杆引起的状态相关动力学变化在何种工况下显著？不建闭环约束能否用解析关节空间模型复现真机响应？
- **核心方法**：能量平衡推导统一关节空间模型（$J^T \tau _ a, M _ {\text{eq}}, h _ {\text{eq}}, \tau _ {f,\text{eq}}$），特化至 RHP7 髋/踝并联与膝交叉连杆，并在 MuJoCo 中逐帧更新 armature 与状态相关阻尼。
- **实验结果**：高激励下连杆项放大 4.66–6.12 倍（最高占力矩 4.26%）；深蹲分布外验证中 $\mathcal{M} _ 3$ 较 $\mathcal{M} _ 1$ 将 RMSE 从 0.034 rad 降至 0.023 rad（约 -32%）。
- **主要局限**：
  1. **无地面接触与无载荷验证**：真机实验全程在悬空状态下进行，未评估脚底着地冲击与高负载依赖摩擦（load-dependent friction）耦合时的表现。
  2. **无真机 RL 策略迁移验证**：尚未直接对比 $\mathcal{M} _ 1$ 与 $\mathcal{M} _ 3$ 训练出的强化学习策略在真机上的 Sim-to-Real 迁移成功率。
  3. **忽略传动弹性**：推导假设连杆与同步带/丝杠刚性无弹性储能，对柔性/准弹性传动机构不直接适用。

## 📚 来源与核验边界

- 一手资料：[arXiv 摘要](https://arxiv.org/abs/2612.03166)、[官方 HTML v1](https://arxiv.org/html/2612.03166v1) 与 [官方 PDF v1（8 页）](https://arxiv.org/pdf/2612.03166) 已于 **2026-12-09** 通读并交叉核验（I–VII 节、附录、式 1–30、表 I–III、图 1–5）。
- 项目主页与代码：原文及网络检索均未见独立官方项目主页或公开代码仓库；因此**不绘制源码运行时序图**，亦不声称完成代码审计或仿真/真机复现。
