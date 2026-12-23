---
layout: paper
title: "PMM: Physicalizing the Motion Manifold through Supervised Tracking"
zhname: "PMM：基于监督跟踪的运动流形物理化"
category: "物理动画"
arxiv: "2612.26671"
original_check: done
original_check_date: 2026-12-23
original_check_scope: "通读 arXiv PDF v1 全 20 页并对照官方 HTML，核对项目页及公开的平地交互式行走训练和离线推理实现"
---

# PMM: Physicalizing the Motion Manifold through Supervised Tracking
**PMM 让跟踪策略在可微世界模型中执行生成动作，再把执行偏差传回动作生成器，使生成动作更容易跟踪，并降低联合训练系统的摔倒率。**

> 📅 总结日期：2026-12-23

## 📋 基本信息

| 项目 | 内容 |
| --- | --- |
| **中文标题** | PMM：基于监督跟踪的运动流形物理化 |
| **作者** | Mingyi Shi、Taku Komura（香港大学） |
| **发布时间** | 2026-12-16（arXiv v1） |
| **发表状态** | arXiv 预印本，主分类 Graphics（cs.GR），交叉分类 Robotics（cs.RO） |
| **所属模块** | 13 Physics-Based Animation（物理动画） |
| **论文** | [arXiv:2612.26671](https://arxiv.org/abs/2612.26671) · [PDF v1](https://arxiv.org/pdf/2612.26671v1) · [HTML v1](https://arxiv.org/html/2612.26671v1) |
| **项目主页** | [PMM 项目页](https://physicalizing.github.io/) |
| **开源代码** | [physicalizing/PMM](https://github.com/physicalizing/PMM) |

### 原文核验状态

| 来源 | 2026-12-23 核验结果 |
| --- | --- |
| PDF v1 | 通读全 20 页，核对训练循环、式 (6)–(13)、图 2、4、5 与表 2–7。 |
| HTML v1 | 与 PDF 对照核验方法、评测协议、数值和局限。 |
| 项目主页 | 核对作者、论文入口、代码发布说明及各任务示例。 |
| GitHub 源码 | 核对平地交互式行走的训练入口、生成器往返目标、跟踪及 CPU 推理调用链。其余任务已有网页演示与演示权重，完整训练代码待发布。 [核验版本](https://github.com/physicalizing/PMM/tree/62a369dd5bb4d253a7c7b30037c587d3e7689ec7) |

正文引用的独立补充材料未在 arXiv v1 源包或项目主页找到。近端映射部分依据正文命题和图 5。 [arXiv 源包](https://arxiv.org/src/2612.26671v1) · [论文 §5](https://arxiv.org/html/2612.26671v1#S5)

## ❓ 研究问题

运动学生成器能把单帧姿态做得像动捕，但整段动作可能要求支撑脚滑动，或要求地面在一步之内给出足以让角色停下的冲量。常见的先生成再跟踪流程把这种偏差留给执行端。PMM 研究如何让执行结果参与生成器训练，使生成器和跟踪策略都从同一次动作中学到东西。 [论文 §1、§3](https://arxiv.org/html/2612.26671v1#S3)

## 🔧 核心方法

1. **让物理执行可以反向传播。** MuJoCo Warp 并行采集状态、动作与下一状态，用回放缓冲区内的多步序列训练世界模型 $W$。跟踪策略 $\pi$ 在 60 Hz 下读角色状态历史和未来 10 条参考帧，给出独立关节的 PD 设定值。训练时固定 $W$ 的参数，展开 32 个预测步，用折扣模仿回报、可微生存权重和价值估计更新 $\pi$。 [论文 §4.1–4.2、式 (6)](https://arxiv.org/html/2612.26671v1#S4.SS2)
2. **让两边练习部署时会遇到的输入。** 平地生成器以 30 fps 的 10 帧历史和轨迹、朝向条件为输入，经 4 步 DDPM 生成未来 45 帧。生成器约四分之一的训练窗口使用仿真角色已经执行的历史，并把动捕未来平滑接到对应起点。从第 10,000 次迭代起，一部分仿真角色改为跟踪生成计划，把新的状态分布带回 $W$ 和 $\pi$。粗糙地形实验沿用闭环，生成器改用预训练 PFNN。 [论文 §4.3–4.5](https://arxiv.org/html/2612.26671v1#S4.SS3)
3. **把往返执行偏差传给生成器。** 把动作交给由 $\pi$ 和 $W$ 组成的解码器，再把执行状态转回运动学表示，就完成了一次往返。给定起始状态和解码器，往返后基本保持原样的动作组成论文所称的物理运动流形。训练生成器时固定 $\pi$ 和 $W$ 的参数，从同一个状态分别执行生成动作 $\hat x$ 和对齐后的动捕未来 $x^{\ast}$。记往返偏差为 $\hat e(x)$，平地训练的惩罚是 $\max(0,\hat e(\hat x)-\hat e(x^{\ast}))$。梯度一头把计划拉向已执行的动作，另一头穿过策略与世界模型，利用生存权重反馈怎样修改计划可减少摔倒。往返分支展开 20 个控制步（约 0.33 秒），扩散采样只对最后一个去噪步求导。原始姿态损失仍约束动作贴近数据。其他任务还可加入保真项，用动捕未来给执行结果打分。 [论文 §3、§4.4、式 (7)–(11)](https://arxiv.org/html/2612.26671v1#S4.SS4)

<div class="mermaid">
flowchart TD
    mocap["动捕动作与任务条件"] --> sim["MuJoCo Warp 并行采样"]
    sim --> replay["经验回放"]
    replay --> world["拟合世界模型 W"]
    world --> policy["在 W 中优化跟踪策略 π"]
    policy -->|PD 关节目标| sim
    replay --> history["采样仿真历史"]
    history --> gen["运动生成器 G"]
    mocap -->|条件与姿态监督| gen
    gen -->|部署式采样使用生成计划| sim
    gen -->|生成参考动作| decoder["固定 π 和 W 后展开执行"]
    decoder -->|往返梯度| gen
</div>

### 源码运行时序

平地训练入口 `train.py` 的 `Trainer.run()` 先执行 `collect()`。达到更新配额后，依次调用 `update_wm()`、`update_policy()` 与 `update_g()`。`g_objective2()` 从同一状态分别计算两路往返回报，当生成动作的回报低于动捕时，才把差值计入往返损失。 [训练循环](https://github.com/physicalizing/PMM/blob/62a369dd5bb4d253a7c7b30037c587d3e7689ec7/train.py#L903-L924) · [生成器更新](https://github.com/physicalizing/PMM/blob/62a369dd5bb4d253a7c7b30037c587d3e7689ec7/train.py#L806-L875)

下图对应官方 `inference/run.py --mode wm` 路径。运行时每 0.1 秒从上一次执行留下的历史重新规划，世界模型逐控制步预测状态增量。 [输入与导出](https://github.com/physicalizing/PMM/blob/62a369dd5bb4d253a7c7b30037c587d3e7689ec7/inference/run.py) · [调度](https://github.com/physicalizing/PMM/blob/62a369dd5bb4d253a7c7b30037c587d3e7689ec7/inference/pmm_infer/session.py#L102-L141) · [跟踪与状态更新](https://github.com/physicalizing/PMM/blob/62a369dd5bb4d253a7c7b30037c587d3e7689ec7/inference/pmm_infer/core.py#L342-L437)

<div class="mermaid">
sequenceDiagram
    participant Run as run.py
    participant S as Session
    participant C as LocoLoop
    participant NN as ONNX Runtime
    loop 每个 60 Hz 控制步
        Run->>S: tick（当前指令和轨迹条件）
        opt 每 6 个控制步重新规划
            S->>C: plan（轨迹条件）
            C->>NN: G（历史、轨迹、噪声）
            NN-->>C: 生成动作
            Note over C: 拼接动作并转成 60 Hz 参考
        end
        S->>C: step（块内步号）
        C->>NN: π（观测历史和前视参考）
        NN-->>C: 动作
        C->>NN: W（状态特征、PD 设定值、摩擦）
        NN-->>C: 状态增量
        Note over C: 更新状态，每两步写入生成器历史
        S-->>Run: 返回指令和重规划标记
    end
    Note over Run: 保存逐帧状态并导出 NPZ、BVH
</div>

## 📊 实验与核心贡献

平地交互行走使用 LAFAN1 的 12 段移动动作（约 43 分钟），粗糙地形使用重定向到 Geno 的 PFNN 数据。论文把生成器单独输出的动作与完整系统在 MuJoCo 中的执行分开评测。单独评测中，残余力是重力与允许的接触力无法解释的动量变化所需的力，以体重百分比报告。摔倒测试另用只见过动捕的独立跟踪策略。 [论文 §6.1](https://arxiv.org/html/2612.26671v1#S6.SS1)

| 评测 | 对照 | PMM |
| --- | --- | --- |
| 平地完整系统，三条基准路线，首次摔倒前计分 | 先生成再跟踪 0.132 次/分钟，冻结生成器 0.082 次/分钟 | **0.009 次/分钟**，路径误差从先生成再跟踪的 25.4 cm 降至 19.3 cm，触地时脚滑速度从 29 增至 35 cm/s |
| 粗糙地形完整系统，测试集地图，摔倒后重置 | 先生成再跟踪 1.59 次/分钟，冻结生成器 1.38 次/分钟 | **0.61 次/分钟**，其余三组地图也均低于这两项对照 |
| 平地生成器单独输出，按原文表 3 评测 | 直接生成的残余力为体重的 12.0%，路径误差 6.8 cm | **10.4% 体重**，路径误差 7.9 cm |

交叉配对显示，粗糙地形的两种分开训练跟踪器都更容易执行 PMM 生成器的输出。平地快速转向路线的单种子实验则更依赖配对：联合训练的跟踪器改接直接生成器时，64 个角色里至少 60 个摔倒。论文还用关键帧补间、语音手势、音乐舞蹈和肌骨游泳验证框架可接入不同生成器和角色。 [表 2](https://arxiv.org/html/2612.26671v1#S6.T2) · [表 3](https://arxiv.org/html/2612.26671v1#S6.T3) · [表 5](https://arxiv.org/html/2612.26671v1#S6.T5) · [论文 §7.1](https://arxiv.org/html/2612.26671v1#S7.SS1)

## 🧮 具体实例：一维质点的加速度上限

用论文图 5(a) 的质点算例。假设一个上下文只有一个动捕未来，驱动器的加速度上限为 1，可执行范围为 $-1\le A\le 1$。先选可执行的 $A=0.6$，精确的往返执行可以原样返回它，余量取 $\eta=1$ 或 $0.5$ 都保留 $0.6$。再给出 $A=1.8$。论文设定的 $\eta=1$ 把这条未来自身的往返误差作为容许值，所以按推论 2，生成值仍为 $1.8$。改用 $\eta=0.5$，依据图注的容许集边界，本笔记算得 $1+ (1.8-1)/\sqrt{2}\approx 1.566$，向驱动上限移了约 $0.234$，仍超过 $1$。余量缩小了违背上限的程度，但保留了一部分偏差。图 5(b) 让同一上下文有 4 条未来，其中 2 条可执行，这时即使用 $\eta=1$，其余两类的生成加速度也会向内移，因为同一上下文还包含往返偏差很小的训练样本。这里的 $1.566$ 是代入图注公式的理论值。 [论文 §5.2、图 5](https://arxiv.org/html/2612.26671v1#S5.F5)

## ⚠️ 局限与结论

- 往返的参考是当前跟踪器能够执行的动作。策略能力小于角色上限时，生成器可能连角色本可完成的动作也收敛得更保守。正文的近端映射结论针对固定解码器和理想化损失，联合训练的收敛仍是开放问题。 [论文 §5](https://arxiv.org/html/2612.26671v1#S5)
- 精确关键帧约束依然难满足。PMM 在 MuJoCo 中补间直至目标帧时，根位置误差为 6.11 cm，原始动捕经同一个解码器执行也有 5.38 cm。地面角色接触实验覆盖平地和静态地形，动态抓取与真机迁移留待后续工作。 [表 7、§7.2](https://arxiv.org/html/2612.26671v1#S7.SS2)
- 世界模型可在笔记本 CPU 上实时推进角色，但模型精度影响物理指标。平地完整系统的残余力在世界模型中为体重的 0.60%，在 MuJoCo 中为 0.08%。 [表 2](https://arxiv.org/html/2612.26671v1#S6.T2) · [表 6](https://arxiv.org/html/2612.26671v1#S6.T6)
