---
layout: paper
title: "ReTone: Online Joint Impedance Adaptation for Any Frozen Humanoid Motion Tracker"
zhname: "ReTone：面向冻结人形机器人运动跟踪器的在线关节阻抗自适应"
category: "Sim-to-Real"
arxiv: "2612.38709"
original_check: done
original_check_date: 2026-12-31
original_check_scope: "通读 arXiv PDF v2 全 43 页（含补充材料 S1–S7），对照官方 HTML、项目主页，静态核查公开部署代码"
---

# ReTone: Online Joint Impedance Adaptation for Any Frozen Humanoid Motion Tracker
**ReTone 在冻结的运动跟踪器和关节驱动器之间加入适配器，用动量残差调节期望阻抗，再用带记忆的网络生成适应负载、电机变弱和指令延迟的关节增益及前馈力矩。**

> 📅 总结日期：2026-12-31

## 📋 基本信息

| 项目 | 内容 |
| --- | --- |
| 中文标题 | ReTone：面向冻结人形机器人运动跟踪器的在线关节阻抗自适应 |
| 作者 | Junyu Shi、Yong Sun、Yuyang Xu、Zhiyuan Zhang、Qiang Nie |
| 机构 | 香港科技大学（广州）、纽约大学 |
| 发布时间 | 2026-12-23（arXiv v1） |
| 发表状态 | arXiv 预印本（cs.RO），2026-12-29 修订为 v2 |
| 所属模块 | 10 Sim-to-Real |
| 论文 | [arXiv:2612.38709](https://arxiv.org/abs/2612.38709) · [PDF v2](https://arxiv.org/pdf/2612.38709v2) · [官方 HTML v2](https://arxiv.org/html/2612.38709v2) |
| 项目主页 | [ReTone 项目页](https://sorenshi.github.io/retone-project-page/) |
| 公开源码与权重 | [SorenShi/retone](https://github.com/SorenShi/retone) · [作者发布的模型与参考动作](https://huggingface.co/SorenShi/ReTone/tree/main/deploy/v1.0.0) |

### 原文核验状态（2026-12-31）

- **PDF v2** 通读 43 页，含补充材料 S1–S7。复核式 1–10、图 1–7、表 I–II 和 S4、S5、S18。下文图号以 PDF 为准。
- **官方 HTML v2** 对照第 II–VI 节的推导、训练流程和实验表格，以及补充材料的延迟校准与真机测量协议。
- **论文与项目主页** 核对 arXiv 的首发和修订日期、作者项目页的部署展示。项目页沿用 v1 题名，本文采用 v2 题名。
- **GitHub 源码** 克隆并静态核查提交 [4ed7ae0](https://github.com/SorenShi/retone/tree/4ed7ae07c0a1fbe3d842f159288f3fee2abf225f) 的 CLI、试验循环、适配器推理和后端。仓库包含推理及教师标签辅助代码，完整训练循环与遥操作代码仍列在发布计划中。

## ❓ 研究问题

冻结的运动跟踪器通常沿用训练时的 PD 增益。负载增加时，较高刚度可以减小关节偏差。驱动指令延迟增大时，较高刚度却可能加剧振荡。电机变弱或驱动增益被调低时，机器人实际得到的刚度又会低于发出的指令。论文问的是，同一个跟踪器能否靠伺服层的实时调节处理这些相反的要求，以及动作恢复后怎样保留仍有用的补偿。

## 🔧 核心方法

### 先决定要多少刚度，再换算成驱动器指令

跟踪器每 20 ms 生成关节目标 $q^\star$。驱动器保持这一包指令，在更快的内环里用最新的关节位置和速度计算 PD 力矩。设 $K_0$ 为标称刚度，$\rho$ 为执行器强度系数，$k_s$ 为已安装刚度增益的比例，$\kappa$ 为适配器发出的刚度倍数。在线性未饱和区，关节获得的等效刚度是 $k_e=\rho k_s\kappa K_0$。零指令延迟且力矩和增益在界内时，式 2 给出期望倍数 $\kappa_v$ 对应的精确补偿 $\kappa=\kappa_v/(\rho k_s)$，并给出阻尼比与寄生力矩的补偿项。一个 50 Hz 的保持式目标偏移或力矩残差只改变周期内的力矩偏置，位置误差和速度对应的两个反馈斜率保持原值。

单关节延迟模型给出随总延迟平方反比降低的刚度上限。作者从中取函数形状，再用各跟踪器在 0 ms 和 40 ms 的训练场景标定曲线。这个上限约束关节应获得的**期望刚度**。同时遇到弱电机和延迟时，教师先定刚度上限和阻尼比下限，再按执行器强度和驱动增益换算指令，最后施加指令幅值限制。

### 用动量残差选期望阻抗，用递归网络做补偿

1. **基础阻抗层（tone layer）。** 广义动量观测器比较标称动力学和驱动器的力矩遥测，估计无法解释的广义力。对残差平滑后，取按力矩上限归一化的绝对值中最大的 4 项平均，再与过去 8 秒的第 20 百分位基线比。残差相对基线升高时，门控提高期望刚度与阻尼比。基线随持续受力上升后，这部分增幅会衰减。论文用进化策略与 PPO 拟合基础增益和门控幅度。
2. **仿真教师与 DAgger。** 教师读取仿真中的真实硬件参数，以式 8–9 给期望增益施加延迟约束，再给出补偿后的增益和前馈力矩标签。冻结基础阻抗层和标称前向模型后，学生逐步接手仿真控制，教师继续为学生走到的状态打标签。40 轮、每轮 192 个回合，共 7,680 个回合。
3. **部署时的补偿网络。** 论文的网络每关节读 41 个特征（其中 16 个与已发指令相关），并读 15 个全局特征。它用逐关节的 64 维 GRU 保存状态，再用跨关节注意力汇集线索。上一周期的命令与力矩、动量残差和标称模型的一步预测误差，可在姿态恢复后继续提供硬件偏差的证据。网络预测两类增益修正和前馈力矩，输出受幅值与变化速率限制，增益还经低通滤波。驱动指令中的比例、微分增益分别乘 $\kappa$ 和 $\sqrt{\kappa}\,\eta$，其中 $\eta$ 是阻尼比倍数。

### 论文方法流程图（PDF 图 2、式 7–10）

实线展开一个在线控制周期，虚线表示仿真中生成的监督信号。

<div class="mermaid">
flowchart TD
    Motion["参考动作"] --> Tracker["冻结跟踪器"]
    Sensors["本体观测与驱动力矩遥测"] -->|本体观测| Tracker
    Sensors --> Tone["动量残差门控选期望阻抗"]
    Sensors --> Features["命令与响应特征，含上一周期指令"]
    Tracker -->|关节目标| Features
    Tone --> Student["GRU 与注意力补偿网络"]
    Features --> Student
    Student -->|限幅、平滑后的增益与前馈力矩| Servo["快速关节伺服"]
    Tracker -->|关节目标| Servo
    Servo --> Next["下一周期的本体观测与力矩遥测"]
    Tone -.-> Teacher["仿真教师先限期望刚度再补偿"]
    Hardware["仿真硬件参数与延迟"] -.-> Teacher
    Teacher -.->|DAgger 标签| Student
</div>

### 公开部署源码时序

入口 [retone-deploy run](https://github.com/SorenShi/retone/blob/4ed7ae07c0a1fbe3d842f159288f3fee2abf225f/retone_deploy/cli.py#L204) 通过 [Deployment.run](https://github.com/SorenShi/retone/blob/4ed7ae07c0a1fbe3d842f159288f3fee2abf225f/retone_deploy/deployment.py#L251) 构造试验。下面是试验的 50 Hz 主循环。<code>Impedance.step</code> 调用 <code>ReflexController.step</code>，再把适配器的倍数和力矩换算成后端使用的关节命令。公开部署包里的 SuperMimic* 使用 CuboiLeo 的独立复现权重，论文仿真使用作者自行训练的跟踪器。 [试验循环](https://github.com/SorenShi/retone/blob/4ed7ae07c0a1fbe3d842f159288f3fee2abf225f/retone_deploy/runner.py#L555) · [增益换算](https://github.com/SorenShi/retone/blob/4ed7ae07c0a1fbe3d842f159288f3fee2abf225f/retone_deploy/impedance.py#L268) · [网络推理](https://github.com/SorenShi/retone/blob/4ed7ae07c0a1fbe3d842f159288f3fee2abf225f/vendor/tone/reflex.py#L230) · [模型清单](https://github.com/SorenShi/retone/blob/4ed7ae07c0a1fbe3d842f159288f3fee2abf225f/docs/ASSETS.md)

<div class="mermaid">
sequenceDiagram
    participant B as 机器人后端
    participant R as TrialRunner
    participant T as 冻结跟踪器
    participant A as ReTone
    loop 50 Hz 试验循环
        R->>B: read_frame
        B-->>R: 编码器、IMU 与力矩
        R->>R: 更新状态估计
        R->>T: act 读取当前观测
        T-->>R: 关节目标
        R->>A: step 读取观测与关节目标
        A->>A: 更新特征与循环状态
        A-->>R: 比例增益、微分增益、前馈力矩
        R->>R: 检查并组装关节指令
        R->>B: write 发送目标及适配后的增益与力矩
    end
</div>

## 📊 实验与主要贡献

**BodyShift 仿真。** MuJoCo 中的 29 关节 G1 运行 SONIC、ScaleBFM、HoloMotion、HGPT 和 SuperMimic*。每个跟踪器评估 15,238 个配对场景（9,808 个硬件变化、4,150 个外扰、1,280 个组合），每场景用 3 个共享种子。成功指走完 12 秒、600 个控制步且未触发跟踪器终止条件。表中的关节 jerk 是终止前的平均绝对三阶角度差分除以步长的三次方。固定增益基线由作者在测试集比较四套表后挑出。

| 方法（五个跟踪器的均值，表 I–II） | 成功率 | 关节 jerk（rad/s³） |
| --- | ---: | ---: |
| 原始增益 | 56.9% | 756 |
| 调优固定增益 | 71.2% | 1,237 |
| ResMimic（作者的 50 Hz 重实现） | 58.0% | 800 |
| TAM（作者的 50 Hz 重实现） | 69.7% | 868 |
| ReTone | 79.6% | 676 |

- **同一适配器应对两种方向相反的变化。** 在 428 个延迟场景中，ReTone 比调优固定增益高 24.7–62.5 个百分点。仅有重力负载、硬件仍为标称时，基础阻抗层贡献了大部分改善，补偿网络再提高 0.6–2.5 个百分点。背包与腿部变弱同时发生时，补偿网络带来的增量为 7.2–34.5 个百分点（第 V-B 节）。
- **跟踪恢复后仍需保留补偿。** 在 SONIC 的 2,200 场景消融子集上，逐步重置 GRU 状态使成功率下降 7.7 个百分点，移除 16 个命令相关特征使其下降 5.8 个百分点（PDF 图 6）。另一组运行中，腿部强度在动作中降至 40%，ReTone 的膝关节指令刚度在误差恢复后保持较高，16 次中 9 次完成 12 秒，原始增益和仅基础阻抗层两组各 16 次均摔倒（PDF 图 5）。
- **真机可行性。** G1 的配对深蹲将右腿强度在软件中设为 40%。原始增益在 2.68 秒摔倒，ReTone 完成该动作，共同时间窗里的峰值骨盆倾角误差由 41.55° 降到 12.95°。X2 的两段配对舞蹈同时带 5 kg 背包和 60% 腿部增益，ReTone 两次完成，对照一次摔倒、一次被操作员停止（PDF 图 1、7 与表 S18）。这些结果来自作者选出的单次试验。

## 🧮 具体实例

用附录 S2-C 和表 S4 的 ScaleBFM 算例核对上限放在哪一层。取额外指令延迟 30 ms、执行器强度 $\rho=0.4$、安装增益比例 $k_s=1$，并假设期望刚度达到了上限。该跟踪器在 0 ms 和 40 ms 的校准端点分别是 2.00 和 1.00，解得 $L_0\approx96.6$ ms。式 9 给出的 30 ms 刚度上限倍数约为 $2.00[96.6/(96.6+30)]^2\approx1.164$（表中显示 1.16）。

1. 先把期望刚度限制在约 $1.164K_0$，再按强度换算，指令倍数约为 $1.164/0.4\approx2.91$，低于命令上限 3。未饱和时关节获得约 $0.4\times2.91K_0\approx1.16K_0$。
2. 如果把这个延迟上限直接设在已换算的指令上，指令只剩约 1.164，关节获得约 $0.4\times1.164K_0\approx0.47K_0$。同一个 30 ms 上限放在不同环节，最终刚度相差约 2.5 倍。这是由论文校准参数推得的单关节算例。

## ⚠️ 局限与阅读顺序

- 每个适配器需要为特定的冻结跟踪器和机器人本体单独训练。部署要求驱动器支持在线下发增益及回传力矩，并受电机实际力矩上限约束。
- 延迟上限来自单关节模型与仿真标定。全身耦合及接触情况下的稳定性仍依赖实测。真机的执行器变弱是对健康电机的命令和力矩遥测做软件缩放，电机保留真实的力矩容量。
- 建议先看第 II 节和图 2，分清期望刚度、指令刚度、实际获得的刚度。再看表 I–II 与附录 S3-E，核对成功率的终止定义。最后看图 5–7 和附录 S6-D，区分仿真消融、真机配对结果与各自的统计口径。
