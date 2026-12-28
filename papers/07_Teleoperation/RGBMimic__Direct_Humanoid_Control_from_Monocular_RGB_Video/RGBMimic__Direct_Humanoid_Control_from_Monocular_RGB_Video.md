---
layout: paper
title: "RGBMimic: Direct Humanoid Control from Monocular RGB Video"
zhname: "RGBMimic：基于单目 RGB 视频的人形机器人直接控制"
category: "Teleoperation"
arxiv: "2612.37182"
original_check: done
original_check_date: 2026-12-28
original_check_scope: "通读 arXiv PDF v1 全 8 页，对照官方 HTML 的图 1–5、式 (1)–(10) 与表 1–2，核查作者主页和公开代码入口"
---

# RGBMimic: Direct Humanoid Control from Monocular RGB Video
**RGBMimic 将单目视频直接映射为人形机器人的运动指令，训练时用可微世界模型展开 20 步闭环，把抬脚和落地误差回传到更早的控制指令。**

> 📅 总结日期：2026-12-28

## 📋 基本信息

| 项目 | 内容 |
| --- | --- |
| **中文标题** | RGBMimic：基于单目 RGB 视频的人形机器人直接控制 |
| **作者** | Zejian Kang（浙江大学、西湖大学）、Xiangbo Wang、Xiangru Huang（均为西湖大学） |
| **发布时间** | 2026-12-22（arXiv v1） |
| **发表状态** | arXiv 预印本（cs.AI） |
| **所属模块** | 07 遥操作（Teleoperation） |
| **论文** | [arXiv:2612.37182](https://arxiv.org/abs/2612.37182) · [PDF v1](https://arxiv.org/pdf/2612.37182v1) · [HTML v1](https://arxiv.org/html/2612.37182v1) |

### 原文核验状态

| 来源 | 2026-12-28 核验结果 |
| --- | --- |
| PDF v1 | 通读全 8 页，复核图 1–5、式 (1)–(10)、表 1–2 与参考文献。PDF 页脚署 2026-12-23，首次公开日期采用 arXiv v1 提交记录。 |
| HTML v1 | 对照第 3 节的指令解码、可微执行、教师搜索、预览截断，以及第 4 节的评测口径。 |
| 论文／项目主页 | arXiv 论文主页与作者资料已核对，未发现独立项目站。 [Xiangbo Wang 主页](https://raconiy.github.io/index.html) · [Xiangru Huang 校方主页](https://www.westlake.edu.cn/faculty/xiangru-huang.html) |
| GitHub 源码 | 查阅论文及作者公开仓库，并按论文名称检索 GitHub，未发现 RGBMimic 的训练或推理实现。 |

## ❓ 研究问题

舞者交叉换步时，机器人即使收到视觉上准确的目标姿态，也可能因重心还压在即将抬起的脚上而缩短步幅、错过节拍或跌倒。论文研究短预览下怎样直接生成电机控制所需的指令，以及怎样利用后续抬脚和落地时的实际运动误差来学习此前的重心转移。 [第 1 节与图 1](https://arxiv.org/html/2612.37182v1#S1)

## 🔧 核心方法

1. **把 15 Hz 视频特征转换为 50 Hz 控制。** 冻结的 InstantHMR 提取外观、二维关键点和人体参数，融合归一化姿态、帧间差分与检测掩码。单向 GRU 每帧更新一次，预测头读取当前帧至未来 3 帧（最多预看 200 ms），缺失帧复用最后一帧。输出按控制时刻在帧间的相位变化，形成 32 维运动码。固定解码器结合主运动码、仅看到当前帧的备用码和最近 10 次本体观测，输出 G1 的 29 维关节动作。 [第 3.1 节、式 (1)–(2)](https://arxiv.org/html/2612.37182v1#S3.SS1)
2. **从能执行的教师轨迹启动。** 离线教师看完整视频，根据保守腿部码与整段视频提案的差构造 8 个下肢候选，使用同一上身码和控制器，在标准与轻微扰动两种初始姿态下各执行一次。评分同时考虑最差姿态裕量、支撑／位移／姿态误差与增益偏好。选中的候选再回放一次，记录状态、本体历史和关节动作。学生同时拟合混合后的运动码、100 ms 内的码变化，以及在教师本体历史上解码出的动作。 [第 3.3 节、式 (6)–(8)](https://arxiv.org/html/2612.37182v1#S3.SS3)
3. **用预测的本体反馈展开 20 步。** 从教师记录的初态、观测历史和环境参数出发，固定的 SuperMimic 解码器 $D$ 产生动作，冻结的可微世界模型 $F_\psi$ 预测下一状态，再由 $U$ 从预测状态等信息更新本体历史供下一步使用。将这 0.4 秒的预测与同步动捕重定向得到的 G1 目标比较，损失覆盖关节与连杆误差、骨盆水平位移、支撑脚滑动、双踝有符号高度差和姿态稳定性，并保留蒸馏损失。后续时刻的损失穿过整个闭环，更新视频策略的参数。 [第 3.2 节、式 (3)–(5)](https://arxiv.org/html/2612.37182v1#S3.SS2)

   $$
   \begin{aligned}
   a_i&=D(c_i,p_i,o_i),\\
   s_{i+1}&=F_\psi(s_i,a_i,\xi),\\
   o_{i+1}&=U(o_i,s_{i+1},a_i,\xi).
   \end{aligned}
   $$

4. **训练预览缩短时的控制。** 在第 18–60 帧中随机选取末帧，以保存的常规预览策略和离线教师共同监督，并提高剩余预览不足三帧时的动作匹配权重。另一个小网络从当前运动码与本体观测估计未来九个控制节拍内的倾斜和下沉风险，用风险将主码和备用码向中性命令插值。预测下沉且双膝已屈曲时执行额外伸腿修正。 [第 3.4 节、式 (9)](https://arxiv.org/html/2612.37182v1#S3.SS4)

图中 G1 执行使用真实本体反馈。教师回放、可微展开和执行损失用于训练。虚线标出蒸馏监督和损失回传。 [论文图 2](https://arxiv.org/html/2612.37182v1#S3.F2)

<div class="mermaid">
flowchart TD
    stream["单目 RGB 流<br/>15 Hz 视觉特征"] --> policy["流式视频策略<br/>至多预看 3 帧"]
    full["完整视频"] --> teacher["离线教师<br/>仿真筛选 8 个候选"]
    teacher -. 蒸馏 .-> policy
    policy -->|32 维主运动码| decoder["固定解码器<br/>融合备用码与本体历史"]
    decoder -->|29 维动作| robot["G1 执行 · 50 Hz"]
    robot -->|本体反馈| decoder
    decoder -->|训练动作| world["冻结的可微世界模型<br/>20 步展开"]
    teacher -->|回放初态| world
    world -->|预测本体反馈| decoder
    world --> loss["执行损失<br/>姿态、抬脚、滑动等"]
    target["同步动捕<br/>重定向至 G1"] --> loss
    loss -. 经世界模型和解码器回传 .-> policy
</div>

## 📊 实验与核心贡献

**缓存特征仿真。** 从 AIST++ 取同一机位的 4 秒片段，训练／验证为 841／70 段，测试为 10 位留出舞者的 451 段。论文用 Roto 重定向动捕标签，用 MuJoCo Warp 评测。九个外部方法使用相同标签重新适配 G1，以共同初态、环境、解码器和源时间戳评测，预训练、时序上下文和计算量各异。表 1 对每段统一计分到最早违反姿态阈值的时刻，另在所有方法均完成的 415 段上验证了流式方法的优势。 [第 4.1–4.2 节](https://arxiv.org/html/2612.37182v1#S4.SS1) · [表 1](https://arxiv.org/html/2612.37182v1#S4.T1) · [Roto](https://github.com/qiayuanl/roto/tree/1f715f3) · [MuJoCo Warp](https://github.com/google-deepmind/mujoco_warp)

| 指标 | RGBMimic（预看 3 帧） | 该指标最优外部基线 |
| --- | ---: | ---: |
| 关节角 MAE | **0.1673 rad** | 0.1873 rad（FlowHMR + GRPO） |
| 局部连杆 FK 误差 | **7.12 cm** | 8.11 cm（BeyondRetarget Base） |
| 支撑期踝水平速度 | **7.71 cm/s** | 8.55 cm/s（BeyondRetarget Base） |
| 抬脚高度 MAE | **9.60 cm** | 18.37 cm（PoseMamba-L） |
| 抬脚命中率 | **81.8%** | 51.5%（PoseMamba-L） |

**匹配消融。** 从同一检查点再训练 10 轮，仅加入 20 步闭环执行梯度，就把流式策略的局部 FK 误差从 8.03 cm 降至 7.32 cm。将接口换成目标姿态轨迹后，世界模型监督也使其从 8.04 cm 降至 7.37 cm。另一项对照固定训练设置并关闭候选搜索，用完整视频教师的原始提案代替编码后的姿态目标做蒸馏，抬脚 MAE 由 16.32 cm 降至 9.73 cm。 [第 4.3 节](https://arxiv.org/html/2612.37182v1#S4.SS3) · [第 4.4 节](https://arxiv.org/html/2612.37182v1#S4.SS4)

**原始 RGB 流与真机。** 451 段视频按采集速度分别在单 GPU 上回放，关节 MAE 为 0.1726 rad，抬脚 MAE 为 9.81 cm。采用 200 ms 预览和 120 ms 缓冲，平均输出 49.01 条指令/秒。图像到首个动作的中位数为 333.19 ms，P99 为 2052.48 ms。真机 G1 使用完整视频展示了交替摆臂。 [第 4.5 节](https://arxiv.org/html/2612.37182v1#S4.SS5) · [表 2](https://arxiv.org/html/2612.37182v1#S4.T2) · [图 5](https://arxiv.org/html/2612.37182v1#S4.F5)

## 🧮 计算实例：同一时刻比较抬脚

按第 4.1 节，先从重定向后的目标轨迹找抬脚事件。一侧脚踝比另一侧至少高 5 cm，持续至少 5 个控制节拍，且峰值达到 10 cm。假设目标左踝在事件峰值比右踝高 25 cm，就在该时刻取机器人同侧的踝间高差。若实测只高 4 cm，误差为 21 cm，未命中。若实测高 16 cm，误差为 9 cm，且达到 5 cm 的命中门槛。即使机器人随后抬得更高，式 (10) 仍取目标峰值时刻的数据。

更严格的判据还要求机器人自己的峰值与目标相差至多 100 ms，且目标峰值时刻的高度误差至多为目标的 25%。例中的 9 cm 大于 6.25 cm，因此第二次能命中宽松标准，却无法通过严格判据。回到论文实测，在 1111 次事件中，流式策略的表 1 命中率为 81.8%，而第 4.2 节的严格判据只匹配到 406 次。两种数字分别说明脚有没有抬起来，以及高度和节拍是否都跟上。 [式 (10)](https://arxiv.org/html/2612.37182v1#S4.SS1) · [第 4.2 节](https://arxiv.org/html/2612.37182v1#S4.SS2)

## ⚠️ 局限与阅读路线

- 留出测试按舞者划分，测试的 57 个音乐标识都在训练集中出现。单机位舞蹈仿真和相同设置下的消融支持本文的跟踪结论，跨机位和陌生音乐的表现仍待验证。 [第 4.1 节](https://arxiv.org/html/2612.37182v1#S4.SS1)
- 真机结果是完整视频输入的摆臂演示。短预览下的真机移重、落脚、延迟及跌倒率仍待量化。论文将感知和执行延迟对真机移重的影响列为后续工作。 [第 4.5 节与结论](https://arxiv.org/html/2612.37182v1#S4.SS5)
- 先看图 2 的两条反馈路径，再读式 (3)–(5) 理解后续误差怎样影响早期指令，最后对照式 (10) 与表 2 读懂抬脚命中率和图像到动作的延迟。可配合仓库的 [SuperMimic 笔记](../../04_Loco-Manipulation_and_WBC/SuperMimic__Scaling_Humanoid_Whole-Body_Control_with_One_Differentiable_World_Model/SuperMimic__Scaling_Humanoid_Whole-Body_Control_with_One_Differentiable_World_Model.html) 理解所复用的世界模型和解码器。
