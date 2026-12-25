---
layout: paper
title: "ReSoccer: Learning Generalized Humanoid Soccer Skills via Human-in-the-Loop Recursive Improvement"
zhname: "ReSoccer：人在环递归改进的人形机器人通用足球技能学习"
category: "全身控制"
arxiv: "2612.28589"
original_check: done
original_check_date: 2026-12-25
original_check_scope: "通读 arXiv PDF v1 全 9 页，对照官方 HTML 的公式、算法与实验，核对项目主页及其 GitHub 仓库的发布范围"
---

# ReSoccer: Learning Generalized Humanoid Soccer Skills via Human-in-the-Loop Recursive Improvement
**ReSoccer 让编码智能体逐轮调整训练方案，在新环境中重采旧策略的轨迹并混合在线经验训练全身策略，从一条踢球参考动作和通用先验出发学习踢球、带球和停球。**

> 📅 总结日期：2026-12-25

## 📋 基本信息

| 项目 | 内容 |
| --- | --- |
| **中文标题** | ReSoccer：人在环递归改进的人形机器人通用足球技能学习 |
| **作者** | Xiefeng Wu、Shu Zhang、Gengyou Liu、Yilan Lv、Qixiang Han、Zhiyang Han、Xinchen Ma、Yisong Ding、Zhenhao Ma、Mingyu Hu（武汉大学，Mingyu Hu 为通讯作者） |
| **发布时间** | 2026-12-17（arXiv v1） |
| **发表状态** | arXiv 预印本，Artificial Intelligence（cs.AI） |
| **所属模块** | 04 运动操作与全身控制（Loco-Manipulation and WBC） |
| **论文** | [arXiv:2612.28589](https://arxiv.org/abs/2612.28589) · [PDF v1](https://arxiv.org/pdf/2612.28589v1) · [HTML v1](https://arxiv.org/html/2612.28589v1) |
| **项目主页** | [ReSoccer 项目页](https://rsi-humanoid-soccer.github.io/rsi_humanoid_soccer/) |
| **项目网页仓库** | [GitHub](https://github.com/rsi-humanoid-soccer/rsi_humanoid_soccer)，训练代码与配置暂未开源 |

### 原文核验状态

| 来源 | 2026-12-25 核验结果 |
| --- | --- |
| PDF v1 | 通读全 9 页，核对第 I–VI 节、式 (1)–(2)、算法 1、表 I–III 和图 1–4。 |
| HTML v1 | 对照公式、版本继承流程和实验指标。 |
| 项目主页 | 核对方法、真机演示入口和资源发布状态，项目资源区的补充附录待发布。 [资源区](https://rsi-humanoid-soccer.github.io/rsi_humanoid_soccer/#resources) |
| GitHub 源码 | 核对项目页所指仓库的文件树，公开内容为主页、展示脚本和媒体。ReSoccer 的训练、评测和部署实现暂未开源，下方流程图依据论文算法 1。 [核验版本](https://github.com/rsi-humanoid-soccer/rsi_humanoid_soccer/tree/4ae9023fd13a8c00d1c42c89a688c95b41bfd190) |

## ❓ 研究问题

人形机器人既要改变球的运动，又要在接触中保持平衡。球的初始方位、距离或速度一变，训练任务、奖励和随机化往往要跟着改。ReSoccer 研究怎样在每次改动后继续利用早期策略的经验，以及怎样用统一的成功判据衡量从窄范围到通用技能的进展。 [论文 §I–III](https://arxiv.org/html/2612.28589v1#S1)

## 🔧 核心方法

1. **固定评测，逐版本设计训练。** 每条链预先锁定评测初始分布、动力学和成功判据，跌倒即失败。第 $k$ 版可改变训练分布、奖励、域随机化、求解器和专家集合。编码智能体读取上一版的评测、训练曲线、确定性回放反馈与经验库，提出改动。K1 流程中有人工参与的改动须双方同意，一些版本只有人工启动。 [论文 §III–IV-A](https://arxiv.org/html/2612.28589v1#S3)
2. **在新环境中重采旧策略。** 行走策略、脚本专家、旧版本及失败分支都可以加入专家集合。各专家在当前版本的 MDP 中采集约 $10^6$ 条转移，连同 $2\times10^5$ 条随机动作转移形成离线池。这样采到的观测、动力学和奖励对应当前训练定义。新策略与价值网络从新权重初始化，带探索噪声的在线轨迹写入另一个池。 [论文 §IV-B、算法 1](https://arxiv.org/html/2612.28589v1#S4.SS2)
3. **在每个批次里混合离线与在线样本。** 离线样本通常占 $\beta=1/4$，D2 版占 $1/5$。每个 critic 拟合同一个 $n$ 步目标，bootstrap 使用目标 critic 集成的最小值。$d_t$ 表示窗口内是否已终止，actor 最大化当前 critic 集成的最小 $Q$。K1 的端到端训练并行运行 1,024 个仿真环境，策略以 50 Hz 输出 20 个身体关节的位置偏移。 [论文式 (2)、§V-A](https://arxiv.org/html/2612.28589v1#S4.SS2)

$$
y_t = \sum_{i=0}^{n-1}\gamma^i r_k(s_{t+i}, a_{t+i}) + (1-d_t)\gamma^n\min_j\bar{Q}_j\bigl(s_{t+n}, \pi_\theta(s_{t+n})\bigr).
$$

4. **把结果写回经验库。** 用最近 2,000 步平均训练回报选交接检查点，再用固定评测器给它打分。智能体按情景、改动、结果、判定、证据与适用范围记录经验，也保留被反驳的尝试。下一版用关键词检索记录，并可调用已训练的检查点重新采样。 [论文算法 1、§IV-C](https://arxiv.org/html/2612.28589v1#S4.SS3)

<div class="mermaid">
flowchart TD
    design["智能体设计当前版本<br/>分布、奖励、随机化与求解器"] --> collect["在当前 MDP 重采专家与旧策略<br/>加入随机动作转移"]
    priors["行走策略、脚本专家、旧版检查点"] --> collect
    design --> online["新权重策略探索<br/>收集在线轨迹"]
    collect --> train["离线与在线样本混合<br/>更新 actor 和 critic 集成"]
    online --> train
    train -->|更新策略后继续采样| online
    train --> best["训练回报最高的检查点"]
    best --> eval["固定评测器<br/>按预设范围与判据给分"]
    best -.-> feedback["部分 K1 版本<br/>人工查看回放并反馈"]
    eval --> review["判断是否结束<br/>记录版本结果与证据"]
    feedback --> review
    review -->|继续迭代| library["检索与更新经验库<br/>保留策略供下一版重采"]
    library --> design
</div>

## 📊 实验与核心贡献

| 固定评测（Booster K1 仿真） | 最终版成功率（表 I） | 主路径 / 整棵树训练 GPU 小时 |
| --- | ---: | ---: |
| 踢球，球在 ±80°、0.5–1.5 m 内，足部触球后沿目标推进至少 1 m，方向误差至多 60° | 98.1% | 5.07 / 59.34 |
| 带球，固定方向 / 中途换向 | 98.0% / 77.3% | 16.15 / 124.45 |
| 停球，末秒球速低于 0.2 m/s，球位于机器人 0.6 m 以内且相对朝向在 ±60° 内 | 84.8% | 10.12 / 61.17 |

表中的主路径成本只计训练，低层策略训练、数据采集和评测另计。各链结束后以同一评测规则扩大回合数重跑，踢球、固定方向带球、换向带球和停球分别为 98.0%、96.9%、78.8% 和 84.3%。 [论文表 I、图 3](https://arxiv.org/html/2612.28589v1#S5.T1)

- **数据继承消融。** 同一终版设计只用在线数据时，踢球与停球各用 3 个种子，成功率均为 0%，回合全部跌倒。带球的等步数实验中，继承 D1 与 D4 的换向成功率为 81.5%，无继承数据时为 18.9%。D4 对照中，保留原环境奖励的旧轨迹与重采轨迹表现接近。 [论文 §V-D–E、表 II](https://arxiv.org/html/2612.28589v1#S5.T2)
- **相同先验，不同训练入口。** Unitree G1 踢球实验中，同一个冻结行走策略提供给 Q 学习与三种 PPO 基线。Q 学习以轨迹继承先验，平均 0.93 GPU 小时达到 90% 成功，PPO 的残差或行为克隆方案需 1.65–2.18 GPU 小时。这组计时包括数据采集或克隆预训练，反映达到同一阈值所用的时间。 [论文 §V-F、图 2](https://arxiv.org/html/2612.28589v1#S5.SS6)
- **经验库迁移。** 新的 200 Hz K1 带球任务中，各主要对照都拿到相同求解器和速度策略。无经验库的两次计划消耗 12.1–13.2 GPU 小时，读取 G1 与 K1 两类经验的两次计划消耗 4.1–5.0 GPU 小时。仅读 G1 经验组的换向成功率为 96.1%，与无库的第二次计划相同。G1 跨本体试验给经验库组同时提供求解器，两者的贡献在该组耦合。 [论文 §V-G–H、表 III](https://arxiv.org/html/2612.28589v1#S5.T3)
- **真机踢球。** 在 −60° 至 −20°、0.5–1.2 m 的子范围内，每个策略各做 10 次。论文较早版本的踢球策略与厂家默认策略均成功 10 次，含接近球的用时分别为 1.04 s 与 2.24 s。带球提供了真机演示。 [论文 §V-I、图 3(c)](https://arxiv.org/html/2612.28589v1#S5.SS9)

## 🧮 计算实例

假设一批有 1,000 条转移。按论文常用的 $\beta=1/4$，先从专家池取 250 条，再从当前策略的在线回放取 750 条。如果按 D2 的 $\beta=1/5$，两池分别提供 200 条和 800 条。这里的批量大小只为演算，两个比例取自论文。它们决定训练时有多少样本来自已经跑过的旧策略。 [论文 §IV-B](https://arxiv.org/html/2612.28589v1#S4.SS2)

再从混合批次里取一条两步样本，设 $n=2$、$\gamma=0.9$，两步奖励为 1.0 和 0.5，三个目标 critic 在第 2 步末的估值为 3.0、2.0、1.5。若两步后仍可继续，目标为 $1.0+0.9\times0.5+0.9^2\times1.5=2.665$。若刚好在第 2 步终止，仍保留两步已收到的奖励，$d_t=1$ 将后续估值项归零，目标降到 1.45。无论这条样本出自带球专家池还是在线回放，critic 都用式 (2) 拟合。这里的奖励、折扣和估值均为示例。 [论文式 (2)](https://arxiv.org/html/2612.28589v1#S4.SS2)

## ⚠️ 局限与结论

最直接的证据来自同设计的数据继承消融。主路径的多数版本只训练了一个种子，探索过的分支使实际训练量高出不少。经验库迁移降低了部分训练的 GPU 小时，但各组的语言模型 token 用量仍受计划差异影响。真机证据主要来自小范围踢球和带球演示，停球的成功率来自仿真。 [论文 §V–VI](https://arxiv.org/html/2612.28589v1#S6)

沿图 1 和算法 1 先读清上一版策略怎样进入下一版的离线池，再用表 II 判断继承数据的作用，最后用图 3 区分仿真覆盖范围与真机试验范围。 [图 1](https://arxiv.org/html/2612.28589v1#S1.F1) · [表 II](https://arxiv.org/html/2612.28589v1#S5.T2) · [图 3](https://arxiv.org/html/2612.28589v1#S5.F3)
