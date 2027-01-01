---
layout: paper
title: "AWKN-Mark: A Stage-Level Benchmark for Whole-Body Humanoid Loco-Manipulation with Real-to-Sim Validation"
zhname: "AWKN-Mark：经真机到仿真验证的人形全身移动操作阶段级基准"
category: "Simulation Benchmark"
arxiv: "2612.41209"
original_check: done
original_check_date: 2027-01-01
original_check_scope: "通读 arXiv PDF v1 全 22 页及附录 A–C，对照 HTML v1，核对官方项目、数据卡与 Awaken-HI 公开微调及策略服务源码 e5b351d。基准仿真环境与阶段评测器待发布"
---

# AWKN-Mark: A Stage-Level Benchmark for Whole-Body Humanoid Loco-Manipulation with Real-to-Sim Validation
**AWKN-Mark 用接触、位置和稳定性等物理条件驱动阶段换令与评分，定位全身移动操作策略卡在哪一步，并检验仿真能否保留两种策略的真机排名。**

> 📅 总结日期：2027-01-01

## 📋 基本信息

| 项目 | 内容 |
|---|---|
| **中文标题** | AWKN-Mark：经真机到仿真验证的人形全身移动操作阶段级基准 |
| **作者** | Haoyin Fan、Yifan Zhang、Xu Yang、Zilong Huang、Xianyu Shu、Longtao Zeng、Hao Chen、Mengjun Chao、Boren Jiang、Ke Tang、Yucheng Zhang、Shuiqi Cheng、Jiarong Feng、Kai Wang、Zilong Zhang、Yi Liu、Jian Yin、Tianyuan Wei、Chujie Qin、Jingbo Gong、Qibin Hou、Han Qi、Shengsheng Qian、Li Zhang、Peng Lu、Chao Yu、Daquan Zhou、Liyun Li、Xuanyi Li |
| **发布时间** | 2026-12-24（arXiv v1，UTC） |
| **发表状态** | EngineAI 技术报告，arXiv 机器人学（cs.RO）预印本 |
| **所属模块** | 11 Simulation Benchmark（仿真与基准） |
| **论文** | [arXiv:2612.41209](https://arxiv.org/abs/2612.41209) · [PDF v1](https://arxiv.org/pdf/2612.41209v1) · [HTML v1](https://arxiv.org/html/2612.41209v1) |
| **项目与数据** | [AWKN-Mark 项目页](https://engineai-robotics.github.io/Awaken/awkn-mark/) · [Awaken-Human-Sim 数据卡](https://huggingface.co/datasets/EngineAI-Embodied/Awaken-Human-Sim) |
| **GitHub** | [Awaken-HI 的 AWKN-Mark 微调与策略接口](https://github.com/engineai-robotics/Awaken-HI/tree/e5b351d09b5a60fc832bc628dc6e744ced81f45c/examples/awaken_mark) |

### 原文核验状态

| 来源 | 2027-01-01 核验情况 |
|---|---|
| PDF v1 | 通读 22 页，含正文及附录 A–C。复核图 4–6、表 2–3 与 16、阶段判据和数据过滤口径 |
| HTML v1 | 对照官方 HTML 的正文、公式和附录，以 PDF 表号为准 |
| 项目主页与数据 | 核对任务、评测申请和资源发布入口。LeRobot 数据卡列出 1,615 条训练及 180 条留出轨迹 |
| GitHub 源码 | 克隆并阅读 Awaken-HI `e5b351d` 的微调入口、训练循环、WebSocket 策略服务和客户端。项目页将 AWKN-Mark 仿真环境标为待发布，阶段评测器也尚无公开实现 |

## ❓ 研究问题

在装篮、搬运和上架这类长程任务里，两种策略可能都交不出最终结果，却卡在不同环节。可以用同一套物理判据记录中途成果，并在机器人持续运行时下发下一步指令吗？另一个问题是校准后的仿真能否反映策略在真机上的相对表现。见 [§1](https://arxiv.org/html/2612.41209v1#S1) 和 [§5](https://arxiv.org/html/2612.41209v1#S5)。

## 🔧 核心方法

1. **任务、场景和示范。** 在 43 自由度的 EngineAI T800 Pro 上设置 18 项任务、62 个计分阶段。12 项使用手工场景，6 项使用重建工作区，将可交互物体及碰撞网格与 3D Gaussian Splatting（3DGS）重建对齐。遥操员用 PICO 头显看第一人称双目画面，GMR 将人体动作转成机器人参考姿态，手柄分别控制双手开合。论文记载原始采集 1,800 条，正式训练剔除 5 条异常后使用 1,615 条，并留出 180 条。见 [§3.1–3.2](https://arxiv.org/html/2612.41209v1#S3) 和 [附录 B.1](https://arxiv.org/html/2612.41209v1#A2.SS1)。
2. **执行与换令。** VLA 从第一人称图像、机器人状态、当前指令预测动作块，解码后重采样至 50 Hz，与遥操共用全身跟踪、手腕和手部控制，仿真物理以 500 Hz 更新。评测器每个控制步检查位置、接触、稳定性等条件，有些条件须持续达标。指令改变时保留机器人和场景状态，丢弃未执行动作，用最新观测重新查询策略。先前成果失效时，任务可按规则阻止后续进度、撤销阶段分并允许重试，或直接判失败。见 [§3.2–3.3、图 4 和附录 A](https://arxiv.org/html/2612.41209v1#S3.SS2)。
3. **计分。** 整任务成功率 SR 是完成整项任务的试验占比。单次阶段分 $\mathrm{SS}_i=100\sum _ {j=1}^{K_i} b _ {ij}/K_i$，其中 $K_i$ 为计分阶段数，试验结束时仍有效的阶段记 $b _ {ij}=1$，其余记 $0$。先按任务平均各次试验的 SR 和 SS，再等权汇总任务。按动作类别计算条件完成率时，后续阶段只有在所有前置阶段终止时仍有效才计入分母。见 [式（1）](https://arxiv.org/html/2612.41209v1#S3.E1) 和 [附录 B.3](https://arxiv.org/html/2612.41209v1#A2.SS3)。
4. **真机到仿真校准。** 用 LiDAR、双目图像及物体实测尺寸、质量做场景和相机配准。观测回放固定策略、状态和指令，只替换为渲染图像，比较手腕动作预测。指令回放固定参考命令，分别用真机记录与仿真反馈检查电机目标和跟踪误差。附录 C.2 的抓取回放里，拟合的图像处理使像素 MAE 从 22.78 降到 17.88，但左腕轨迹 RMSE 从 11.32 mm 升到 17.01 mm。作者因此保留线性 ACES 渲染基线，并冻结校准后配置再做独立的跨域评测。见 [§5.1 和附录 C](https://arxiv.org/html/2612.41209v1#S5.SS1)。

### 阶段指导的仿真评测流程

<div class="mermaid">
flowchart TD
    Obs["第一人称图像、机器人状态、当前阶段指令"] --> Policy["预测动作块 → 解码与重采样"]
    Policy --> Step["执行一个 50 Hz 控制步"]
    Step --> Check{"物理判据与阶段有效性"}
    Check -->|"任务终止"| Score["记录整任务成败及终止时有效阶段"]
    Check -->|"指令切换或回退"| Reset["保留物理状态，丢弃剩余动作"]
    Reset --> Obs
    Check -->|"同一指令继续"| Next{"动作块还有剩余？"}
    Next -->|"有"| Step
    Next -->|"动作块用尽"| Obs
</div>

### Awaken-HI 公开训练入口与策略服务

仿真微调入口 `examples/awaken_mark/train.py` 校验训练划分与归一化统计后，交给 `scripts/train.sh` 用 Accelerate 启动训练。训练循环逐批取样本、计算动作头的流匹配损失、反传并更新，步数按实际的优化器更新推进。[微调入口](https://github.com/engineai-robotics/Awaken-HI/blob/e5b351d09b5a60fc832bc628dc6e744ced81f45c/examples/awaken_mark/train.py) · [启动脚本](https://github.com/engineai-robotics/Awaken-HI/blob/e5b351d09b5a60fc832bc628dc6e744ced81f45c/scripts/train.sh#L137) · [训练循环](https://github.com/engineai-robotics/Awaken-HI/blob/e5b351d09b5a60fc832bc628dc6e744ced81f45c/posttrain/train/train.py#L1159)。

公开探针发起一次同步请求，`serve.py` 返回原生 30 Hz 动作块。图 4 的 50 Hz 重采样属于评测执行端。[探针](https://github.com/engineai-robotics/Awaken-HI/blob/e5b351d09b5a60fc832bc628dc6e744ced81f45c/examples/awaken_mark/client.py#L113) · [策略服务](https://github.com/engineai-robotics/Awaken-HI/blob/e5b351d09b5a60fc832bc628dc6e744ced81f45c/examples/awaken_mark/serve.py)。

<div class="mermaid">
sequenceDiagram
    participant C as 公开探针
    participant S as serve.py
    participant P as HumanoidPolicy
    participant M as Qwen3-VL 与 DiT 动作头
    C->>S: 建立 WebSocket 连接
    S-->>C: 返回 v2 元数据，30 Hz，50 步
    C->>S: infer，224×224 左目图像、38 维状态和指令
    S->>P: 校验输入并调用 predict_action
    P->>M: 图像、指令与归一化状态
    M-->>P: 流匹配生成归一化动作
    P-->>S: 反归一化，将根位姿解码为绝对坐标
    S-->>C: inference_result，50×38 动作，手部命令二值化
</div>

## 🧪 实验与结果

**仿真榜单。** 六种方法各做 18 项任务，每项在分布内（ID）和分布外（OOD）各有 20 个匹配起点，共 4,320 次试验。OOD 主要扩大机器人或物体初始位置的采样范围。Awaken-RUA 的逐任务控制器由编码智能体在开发期生成，评测时冻结，也不调用语言模型。它的 ID／OOD 整任务成功率为 **85.00%／59.17%**。Awaken-HI 在五种学习策略中居首 (**60.56%／42.78%**)。见 [表 2](https://arxiv.org/html/2612.41209v1#S4.T2) 和 [附录 B.1](https://arxiv.org/html/2612.41209v1#A2.SS1)。

**阶段诊断。** 同任务、同分布、整任务成功率相同的 **61 对**比较中，有 **48 对**阶段分不同。汇总六种方法符合条件的阶段尝试后，OOD 下放置与释放下降 **23.4 个百分点**，手部调整与抓取下降 **22.0 个百分点**，接近与对齐下降 **1.3 个百分点**。见 [表 3](https://arxiv.org/html/2612.41209v1#S4.T3) 和 [附录 B.3](https://arxiv.org/html/2612.41209v1#A2.SS3)。

**真机与仿真验证。** 用两种策略的真机部署权重，在三项完整任务和上架任务的四段上分别评测，每组每种环境 10 次，共 280 次。按四项任务等权汇总，Awaken-HI 的仿真／真机均值为 **85.00%／91.88%**，GR00T N1.7 为 **27.50%／51.88%**。两者在四项任务上的顺序一致，8 对成绩的 Pearson 相关为 **0.902**。物体分拣中，GR00T N1.7 的仿真结果只有 **1/10**，真机为 **6/10**。上架分数取四段各自的成功率均值，代表从四个起点出发的表现。见 [图 6](https://arxiv.org/html/2612.41209v1#S5.F6) 与 [附录 C.5](https://arxiv.org/html/2612.41209v1#A3.SS5)。

### 🧮 具体实例：装篮搬运的阶段得分

这项任务有 **4** 个计分阶段：装苹果、装罐、搬篮、在台面放稳。装罐时苹果须留在篮内。搬篮前，双手还得把满篮抬高至少 **4 cm** 并保持 **0.10 s**，满足这个门槛才进入搬运环节。搬运判据之一是将篮筐竖直搬到离台面 **0.85 m** 以内并持续 **0.15 s**。放稳后，台面须支撑篮筐，且两件物体在篮内稳定 **0.40 s**。达成抬篮门槛只影响后续是否可通过，阶段总数仍是 **4**。

图 5(b) 中，两种方法各做 **20** 次 ID 试验，整项成功次数均为 **0**。WB-WAM 有 **11** 次拿到装苹果这一阶段的分，后续阶段记分均为 **0**，平均阶段分为 $100\times11/(20\times4)=13.75$。GR00T N1.7 装苹果拿分 **9** 次，装罐拿分 **3** 次，搬运和放稳均为 **0**，平均阶段分为 $100\times(9+3)/(20\times4)=15.00$。要选改进点，前者可先检查装罐，后者可从拿到第二阶段分的 **3** 条试验入手，回看抬篮和携篮。见 [图 5](https://arxiv.org/html/2612.41209v1#S4.F5) 和 [附录 A](https://arxiv.org/html/2612.41209v1#A1)。

## ⚠️ 局限与阅读骨架

- 当前指令由阶段评测器提供。排行榜主要检验接到明确子任务指令后的连续执行，自主任务分解和换步决策仍待评测。
- OOD 主要扰动起始位置，对新物体、新场景和不同机器人本体的泛化仍待验证。
- 真机对照只有两种策略和四项任务，同一策略每项都领先。对接近水平的策略或跨任务排名反转，当前数据不足以检验仿真的区分度。
- 阅读顺序可从 [图 4 与式（1）](https://arxiv.org/html/2612.41209v1#S3.SS3) 开始，再结合 [图 5](https://arxiv.org/html/2612.41209v1#S4.F5) 与 [附录 A](https://arxiv.org/html/2612.41209v1#A1) 理解阶段分，最后读 [图 6 与附录 C.5](https://arxiv.org/html/2612.41209v1#A3.SS5) 的跨域对照和汇总权重。
