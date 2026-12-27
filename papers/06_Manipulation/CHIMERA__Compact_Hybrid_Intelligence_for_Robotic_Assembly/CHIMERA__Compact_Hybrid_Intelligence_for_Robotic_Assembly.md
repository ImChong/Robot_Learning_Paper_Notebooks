---
layout: paper
title: "CHIMERA: Compact Hybrid Intelligence for Precise Long-Horizon Robotic Assembly"
zhname: "CHIMERA：面向长程精密机器人装配的紧凑混合智能"
category: "Manipulation"
arxiv: "2612.24612"
original_check: done
original_check_date: 2026-12-27
original_check_scope: "通读 arXiv PDF v1 全 7 页，对照官方 HTML 的图 1–5、式 (1)–(8) 与表 I–IV，核验作者发表页及相关公开仓库"
---

# CHIMERA: Compact Hybrid Intelligence for Precise Long-Horizon Robotic Assembly
**CHIMERA 用视觉语言模型衔接几何规划与学习策略，从人工语言纠错中学习单轴动作补偿，再用模型压缩把整套人形桌腿装配流程部署到一张 GPU。**

> 📅 总结日期：2026-12-27

## 📋 基本信息

| 项目 | 内容 |
| --- | --- |
| **中文标题** | CHIMERA：面向长程精密机器人装配的紧凑混合智能 |
| **作者** | Kei Suzuki、Alexander Schperberg、Jing Liu、Toshiaki Koike-Akino（前两位共同一作） |
| **发布时间** | 2026-12-15（arXiv v1） |
| **发表状态** | arXiv 预印本（cs.RO），真机实验受 IROS 2026 人形机器人家具装配挑战启发 |
| **所属模块** | 06 灵巧操作（Manipulation） |
| **论文** | [arXiv:2612.24612](https://arxiv.org/abs/2612.24612) · [PDF v1](https://arxiv.org/pdf/2612.24612v1) · [HTML v1](https://arxiv.org/html/2612.24612v1) |
| **论文主页** | [作者发表页与演示](https://alexs28.github.io/publications/) · [MERL 发表目录](https://www.merl.com/publications/?tags=name%3Ajiliu) · [IROS 挑战主页](https://humanoid-ikea-assembly-challenge.github.io/) |

### 原文核验状态

| 来源 | 2026-12-27 核验结果 |
| --- | --- |
| PDF v1 | 通读全 7 页，核对正文 I–V、图 1–5、公式及实验表。 |
| HTML v1 | 对照子任务调度、残差监督和压缩的式 (1)–(8)，逐项复核表 I–IV。 |
| 论文／项目主页 | 核对作者发表页的论文和装配演示条目、MERL 的预印本记录与 IROS 挑战页。未找到独立 CHIMERA 项目站。 |
| GitHub 源码 | 暂无公开的 CHIMERA 训练、推理或压缩实现。已查阅论文和作者发表页，并核对作者网站仓库中的演示素材。 [仓库核验版本](https://github.com/AlexS28/AlexS28.github.io/tree/edf3aecf32b642f5b92e567110cc25e9d7711bdb) |

## ❓ 研究问题

把一条桌腿拧进桌面需要连续做到粗对齐、插入、毫米级螺纹啮合以及反复换握。不同步骤对几何精度与接触动作的要求不同，且耗时会随试次变化。论文考察三件事：如何让不同控制器接续执行，如何从失败轨迹获得人难以遥操作示范的微小修正，以及如何在一张 GPU 上同时容纳多个模型。 [论文 §I](https://arxiv.org/html/2612.24612v1#S1) · [总览图 2](https://arxiv.org/html/2612.24612v1#S1.F2)

## 🔧 核心方法

1. **为子任务选择控制器，用视觉判定何时切换。** G1 用 MPC 走到桌边。抓取与粗对齐利用 SAM3 掩码和双目深度估计桌腿中心轴，再以逆运动学和 RRTConnect 规划。扩散策略执行精对齐与插入，随后调整握姿，螺纹啮合、拧紧和翻桌交给 $\pi _ {0.5}$ 视觉语言动作策略。Qwen3-VL-8B-Instruct 根据当前图像、机器人状态、子任务提示词和完成参考图判断是否进入下一步。 [论文 §III-A](https://arxiv.org/html/2612.24612v1#S3.SS1) · [技能切换图 5](https://arxiv.org/html/2612.24612v1#S3.F5)
2. **从语言纠错学习单轴残差。** 训练时，人工描述失败原因和期望修正。论文用 LLM 结合执行日志、正运动学和串轴代价生成监督目标，每个残差 MLP 对应某条手臂的一个平移或旋转轴。串轴代价用雅可比把候选修正映射到任务空间，再惩罚目标轴外的分量。螺纹啮合残差的训练数据只有 1 条成功轨迹和 9 条失败轨迹。运行时高层规划器设置各残差的权重 $g _ {k,t}\in[0,1]$，将它们叠加到基础动作 $\mathbf b_t$。 [论文 §III-B、式 (1)–(4)](https://arxiv.org/html/2612.24612v1#S3.SS2)

$$
\mathbf a_t=\mathbf b_t+\sum_{k=1}^{K}g_{k,t}\,\Delta \mathbf a_{k,t}.
$$

3. **在显存预算内压缩模型。** AutoEinSort 对权重张量折叠并做可逆的耦合重排，使低秩近似更有效，再分解并打包成混合精度因子。逐层编码的全局选择受实际字节数约束，预算包含置换、缩放等元数据。失真用校准损失梯度平方估计的经验 Fisher 对角项加权，优先保护敏感权重。CUDA/Triton 内核直接读取打包因子推理。 [论文 §III-C、式 (5)–(8)](https://arxiv.org/html/2612.24612v1#S3.SS3) · [压缩流程图 3](https://arxiv.org/html/2612.24612v1#S3.F3)

下图把图 2 的调度、式 (1) 的动作合成和图 5 的技能切换连成闭环。人工纠错与残差拟合在执行前完成。 [系统图 2](https://arxiv.org/html/2612.24612v1#S1.F2) · [技能切换图 5](https://arxiv.org/html/2612.24612v1#S3.F5)

<div class="mermaid">
flowchart TD
    obs["当前图像与机器人状态<br/>子任务提示词与完成参考图"] --> planner["Qwen3-VL 判定子任务是否完成"]
    planner --> stage["保持当前子任务或切换到下一步"]
    stage --> skill["基础动作<br/>MPC 行走、几何抓取、扩散插入或 VLA 旋拧与翻桌"]
    stage --> gate["高层规划器设置残差权重"]
    log["人工语言纠错与执行日志"] --> targets["离线生成单轴监督目标<br/>结合正运动学与串轴代价"]
    targets --> mlp["分别训练残差 MLP"]
    mlp -.-> residual["按权重组合残差"]
    gate --> residual
    skill --> action["基础动作加上加权残差"]
    residual --> action
    action --> apply["G1 执行并更新观测"]
    apply --> obs
</div>

## 📊 实验与核心贡献

Unitree G1 在未改装的 IKEA 桌上进行实机评测，无额外力传感器。各任务、各方法分别试验 30 次，表中耗时只统计成功试次。长程试验从伸手抓单根桌腿开始，到拧紧这根腿后翻正桌面结束。 [论文 §II-A](https://arxiv.org/html/2612.24612v1#S2.SS1) · [论文 §IV、表 III](https://arxiv.org/html/2612.24612v1#S4.T3)

| 真机任务 | $\pi _ {0.5}$ 基线成功率 | CHIMERA 成功率 | CHIMERA 平均耗时 |
| --- | ---: | ---: | ---: |
| 抓取与粗对齐 | 83.3% | 100% | 10.3 s |
| 插入 | 0% | 93.3% | 15.1 s |
| 螺纹啮合 | 0% | 93.3% | 7.23 s |
| 拧紧 | 53.3% | 96.7% | 84.7 s |
| 翻桌 | 36.7% | 90.0% | 28.5 s |
| 长程装配 | 0% | 80.0%（24/30） | 230.2 s |

- **单卡部署。** 在 RTX 5090（32 GB）上，Qwen 显存从 18.00 降为 9.00 GiB，完成判定准确率为 100%。$\pi _ {0.5}$ 从 7.48 降为 6.77 GiB，拧紧成功率为 96.7%。压缩给感知与残差模块腾出了显存。 [论文表 IV](https://arxiv.org/html/2612.24612v1#S4.T4)
- **压缩策略对照。** 在单独的 LIBERO 实验中，表 I 对 $\pi _ {0.5}$ 报告相同压缩档位（40%）下，单看权重误差的分配得到 0.00% 成功率，加入激活的分配得到 1.25%，Fisher 分配得到 81.50%。表 II 的打包内核测得 INT4/INT8 在 1 和 128 token 时分别为 4.47 倍和 2.61 倍的投影加速。 [论文表 I](https://arxiv.org/html/2612.24612v1#S3.T1) · [表 II](https://arxiv.org/html/2612.24612v1#S3.T2)

## 🧮 计算实例

用桌腿啮合时的一次横向修正解释式 (3)。假定把关节修正乘以当前雅可比，在任务空间得到 $x$ 方向移动 3 mm、$y$ 方向偏移 1 mm，其他 4 个分量都是 0。横移残差负责 $x$ 轴，串轴代价会先去掉 3 mm 的目标分量，只留下 1 mm 的偏移，因此该候选在这两个平移维度的代价是 $1^2=1\,\mathrm{mm}^2$。同样的 3 mm 横移若在 $y$ 方向保持为 0，代价为 0。这个例子把两种候选的主轴效果固定为相同值，说明监督目标为何更偏向只修正指定轴的候选。

再把动作换成任务空间的局部近似来看式 (1)。假设横移和下压残差分别建议沿各自的轴移动 3 mm 和 2 mm，规划器给它们的权重是 0.5 和 1，则名义动作上叠加的位移分别为 1.5 mm 和 2 mm。进入换握后把下压权重设为 0，即可在下一步去掉下压贡献。这里的数值与门控选择用于手算，论文图 5 展示了旋拧和换握阶段使用的不同残差。 [式 (1)–(3)](https://arxiv.org/html/2612.24612v1#S3.SS2) · [图 5](https://arxiv.org/html/2612.24612v1#S3.F5)

## ⚠️ 局限与结论

- **真机证据限于单平台与单类装配。** 长程试验只涉及 G1 处理一根桌腿。技能选择依赖先期测试，完成检查需要按子任务给出提示和参考图。表 III 比较的是整套系统与基础 VLA，未报告逐项移除调度、残差的长程成功率，无法据此分出各部件各自的贡献。 [论文 §III-A](https://arxiv.org/html/2612.24612v1#S3.SS1) · [论文 §IV–V](https://arxiv.org/html/2612.24612v1#S4)
- **阅读顺序。** 先用图 5 找到插入、啮合与换握之间的控制器分界，再用式 (1)–(3) 理解离线纠错怎样进入实时控制，最后对照表 III、IV 分别看装配表现和部署成本。 [图 5](https://arxiv.org/html/2612.24612v1#S3.F5) · [表 III](https://arxiv.org/html/2612.24612v1#S4.T3) · [表 IV](https://arxiv.org/html/2612.24612v1#S4.T4)
