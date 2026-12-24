---
layout: paper
title: "MOTIF: A Language-Annotated Motion Capture Dataset with Integrated Fingers"
zhname: "MOTIF：含手指动作的语言标注运动捕捉数据集"
category: "Human Motion"
arxiv: "2612.28923"
original_check: done
original_check_date: 2026-12-24
original_check_scope: "通读 arXiv PDF v1 全 9 页，对照官方 HTML 正文，核对项目页及公开的旋转修复、重定向、文本生成与仿真跟踪代码"
---

# MOTIF: A Language-Annotated Motion Capture Dataset with Integrated Fingers
**MOTIF 同步采集全身与手指动作，用跨片段的旋转先验修复动捕跳变，并用 T 姿态续接与两阶段语言标注为机器人动作跟踪和文本生成提供数据。**

> 📅 总结日期：2026-12-24

## 📋 基本信息

| 项目 | 内容 |
| --- | --- |
| **中文标题** | MOTIF：含手指动作的语言标注运动捕捉数据集 |
| **作者** | Jooyoung Bae、Kyung-Rok Rho、Chaeyoung Lee、Seong-Woo Kim（首尔大学、韩国信息通信产业振兴院） |
| **发布时间** | 2026-12-17（arXiv v1） |
| **发表状态** | arXiv 预印本，Robotics（cs.RO） |
| **所属模块** | 14 Human Motion（人体动作分析与生成） |
| **论文** | [arXiv:2612.28923](https://arxiv.org/abs/2612.28923) · [PDF v1](https://arxiv.org/pdf/2612.28923v1) · [HTML v1](https://arxiv.org/html/2612.28923v1) |
| **项目主页与数据** | [SNU MOTIF 项目页](https://motifdataset.github.io/) · [数据申请与下载](https://motifdataset.github.io/snu-aril-motif-download/)（CC BY-NC 4.0） |
| **GitHub 源码** | [kyungrokrho/motif_dataset](https://github.com/kyungrokrho/motif_dataset) |

### 原文核验状态

| 来源 | 2026-12-24 核验结果 |
| --- | --- |
| PDF v1 | 通读全 9 页，含第 1–6 节、式 (1)–(8)、图 1–6、表 1–9 及参考文献。 |
| HTML v1 | 对照核对方法与评测正文。HTML 未呈现的表 3–9 按 PDF 核对。 |
| 项目主页 | 核对作者、论文、代码与数据申请入口。下载完整数据需要申请，本次未下载。 |
| GitHub 源码 | 核对 BVH 转换与修复、G1 重定向、标注、T2M-GPT 训练与生成、SuperMimic 训练入口和仿真评测循环。此次为源码核查，未重训或重跑论文基准。 [核验版本](https://github.com/kyungrokrho/motif_dataset/tree/a8bce6ba6cbd4f6f6d2c7ef5952a253af35e2d65) |

## ❓ 研究问题

相同的手臂轨迹可以对应不同的手势，只有动作类别的标签也很难检索出指定的手形。MOTIF 要把全身、手指与文字对到同一段光学动捕，再解决传给机器人时容易丢失的关节旋转与腕部朝向。 [论文 §1–2](https://arxiv.org/html/2612.28923v1#S1)

## 🔧 核心方法

1. **采集并分段。** 40 台 Vicon 相机同步采全身和手指，先导出 60 Hz BVH，再转换成 30 Hz 中性 SMPL-X。原始动捕有 **7,620 段、65.7 小时**，其中 7,017 段有手指运动。作者从中截出 **25,992 个 2–10 秒的标注片段、共 51.8 小时**，同一次录制的片段划入同一训练、验证或测试集合。 [论文 §3、表 2](https://arxiv.org/html/2612.28923v1#S3)
2. **用其他片段判断旋转跳变的哪一侧可信。** 对局部关节旋转计算相邻帧的 $\mathrm{SO}(3)$ 测地角。出现至少 $90^\circ$ 的跳变才检查该轨迹，再在至少 $60^\circ$ 处切段。切点两侧各取一个窗口内总距离最小的旋转作为代表，在其他片段中统计同一关节落在其 $20^\circ$ 邻域的采样比例。可信侧的比例至少达到另一侧的 2 倍、相差至少 0.5 个百分点，用作参考时比例还须达到 2%。论文要求至少一个切点支持切后的那一侧，才处理该片段。修复时用同一个旋转 $\bar R_T\bar R_U^\top$ 左乘整段，把低支持段的代表朝向对到可信段，同时保留段内相对旋转，边界最多用 5 帧 SLERP 平滑。 [论文 §4.1、式 (1)–(4)](https://arxiv.org/html/2612.28923v1#S4.SS1)
3. **让 G1 的首帧从邻近姿态求解。** GMR 的两轮阻尼微分 IK 都对齐映射连杆的朝向，位置项第一轮只包含手脚，第二轮扩到所有映射连杆。MOTIF 先插入 10 个从 T 姿态渐进到真实首帧的虚拟目标，固定根平移，对根朝向和关节轴角参数做插值。每次求解沿用上一步的解，后续帧增加靠近上一解的姿态软代价。论文另以五条腕到指尖的向量拟合每只 Inspire 手，约束关节限位与耦合并惩罚相邻帧跳变，最后将手指结果接到已求好的腕部。 [论文 §4.2、式 (5)–(8)](https://arxiv.org/html/2612.28923v1#S4.SS2)
4. **先观察动作阶段，再写三种描述。** 观察阶段读取最多 14 个时刻的全身图、手掌视角特写及俯视骨盆轨迹，再结合测量值与录制元数据给动作分阶段，记录左右手的手形。描述阶段接收这些文字记录、测量值和元数据，输出简短指令、带情境或手形的细述、只陈述所见的描述。规则检查左右手、长度及误抄录制名称等问题，失败时带着被拒结果重试。 [论文 §4.3、图 4](https://arxiv.org/html/2612.28923v1#S4.SS3)

<div class="mermaid">
flowchart TD
    capture["光学动捕 · 60 Hz BVH"] --> smplx["骨架转换 · 30 Hz SMPL-X"]
    smplx --> repair["按跨片段旋转先验修复跳变"]
    repair --> body["T 姿态续接 + GMR<br/>求解 G1 身体与腕部"]
    repair --> fingers["匹配腕到指尖向量<br/>求解 Inspire 手指"]
    body --> robot["合并 G1 身体与手指（论文 §4.2）"]
    fingers --> robot
    smplx --> evidence["切取片段 · 全身及手部渲染<br/>骨盆轨迹、测量和录制元数据"]
    evidence --> observe["观察阶段 · 按动作分组"]
    observe --> describe["描述阶段 · 写三种英文标注"]
    evidence -->|测量和元数据| describe
    describe --> check["规则检查 · 未通过则重试"]
</div>

### 源码运行时序

下图对应固定版本的 `run_dataset.py --method ours`。该路径输出 **36 个 `qpos` 值**（根的 7 个值加身体的 29 个关节值），必要时把整段根位置向上平移以消除足底穿地。源码中的 `gmr` 和 `omniretarget` 两条路径会各自调用 `dex_fingers.py`，再拼接 24 个手指关节值（含耦合关节），生成 60 维轨迹。 [批处理入口](https://github.com/kyungrokrho/motif_dataset/blob/a8bce6ba6cbd4f6f6d2c7ef5952a253af35e2d65/pipelines/retarget/run_dataset.py#L79-L139) · [续接与裁帧](https://github.com/kyungrokrho/motif_dataset/blob/a8bce6ba6cbd4f6f6d2c7ef5952a253af35e2d65/pipelines/retarget/tpose_continuation.py#L97-L148)

<div class="mermaid">
sequenceDiagram
    participant B as run_dataset.py
    participant T as tpose_continuation.py
    participant P as prepend_tpose.py
    participant G as gmr_body.py
    participant F as ground_clips.py
    B->>T: 提交修复后的 SMPL-X 片段
    T->>P: 插入 10 帧并重算人体关节
    P-->>T: 写出扩展后的参考轨迹
    T->>G: 用扩展序列与姿态代价求解
    Note over G: 首目标预热后求解每帧，沿用上一步的解
    G-->>T: 写出扩展的 G1 轨迹
    T-->>B: 裁掉前 10 帧，写出身体轨迹
    B->>F: 按全片最低足底点校正根高度
    F-->>B: 保存最终 NPZ，返回抬升量
    Note over B: 检查原帧数、36 维和有限值
</div>

跟踪训练先把身体轨迹导出为 30 Hz CSV，再由 `train.sh` 调用固定版本的 SuperMimic 实现。训练循环采集仿真状态转移写入回放，更新世界模型，预热后更新策略与价值模型。评测时，策略逐步读取观测历史与参考目标，评测循环累计回报并检查骨盆高度和倾斜。文本生成实验通过 `motif-train` 训练共享 VQ-VAE，再冻结它并为两套数据各训一个 GPT。`motif-generate` 用 CLIP 编码文本，自回归采样动作 token，最后解码为身体关节点。 [跟踪训练入口](https://github.com/kyungrokrho/motif_dataset/blob/a8bce6ba6cbd4f6f6d2c7ef5952a253af35e2d65/pipelines/tracking/supermimic/train.sh) · [训练循环](https://github.com/zita-ch/supermimic_vibed/blob/2a26b2f8c4d616e16361a616fe659c7d4acdf317/supermimic/train.py#L280-L339) · [跟踪评测](https://github.com/kyungrokrho/motif_dataset/blob/a8bce6ba6cbd4f6f6d2c7ef5952a253af35e2d65/pipelines/tracking/supermimic/evaluate_tracking.py#L198-L261) · [文本生成实现](https://github.com/kyungrokrho/motif_dataset/tree/a8bce6ba6cbd4f6f6d2c7ef5952a253af35e2d65/src/motif/text_to_motion)

## 📊 实验与核心贡献

| 评测 | 论文结果 |
| --- | --- |
| 动捕与文字质量（表 3–5） | MOTIF 身体悬空比例 2.3%，BONES-SEED 为 2.6%。手指抖动为 0.27°，低于视频估计的 Motion-X++（1.45°），高于 GRAB（0.18°）与 OakInk2（0.07°）。含手形词的描述覆盖 17.0% 的标注时长。 [PDF 第 6 页](https://arxiv.org/pdf/2612.28923v1#page=6) |
| 旋转修复（表 6） | 在至少一种修复法改动的 786 段上，固定 GMR 设置，只换 SMPL-X 输入。机器人驱动关节相邻帧旋转超过 90° 的频率由每 10 万步 **7.65 次降到 2.71 次**。 [PDF 第 6 页](https://arxiv.org/pdf/2612.28923v1#page=6) |
| 身体重定向（表 7） | 以修复后的 SMPL-X 为参考，在 7,620 段上，平均腕部朝向误差为 **1.70°**，GMR 为 8.64°，OmniRetarget 为 47.99°。OmniRetarget 的位置误差和脚滑速度更低，脚滑速度为 7.13 cm/s，MOTIF 方法为 8.75 cm/s。 [PDF 第 7 页](https://arxiv.org/pdf/2612.28923v1#page=7) |
| G1 跟踪（表 9） | 在 Isaac Lab 中，MOTIF 策略完成了 **98.2%** 的 5,000 次 BONES-SEED 回合，覆盖 4,809 条未见过的无道具参考，SONIC 为 98.6%。从 MOTIF 训练池抽取的 1,000 段上，本方法为 96.0%。完成指在骨盆高度与倾斜限制内走到末帧。 [论文 §5.3](https://arxiv.org/html/2612.28923v1#S5.SS3) · [PDF 第 8 页](https://arxiv.org/pdf/2612.28923v1#page=8) |

图 6 在共享 tokenizer 的 T2M-GPT 上做定性对照。同一条测试描述要求双臂扫过头顶，MOTIF 训练的模型复现了该动作，HumanML3D 训练的模型没有举起双臂。 [PDF 第 8 页](https://arxiv.org/pdf/2612.28923v1#page=8)

## 🧮 计算实例

用式 (7) 演算一个肩关节目标。假设真实首帧沿固定轴转了 60°，T 姿态对应 0°，首帧根位置为 $(0.2,0.3,0.9)$ 米。设论文的过渡长度 $K=10$，虚拟帧的权重为 $\alpha_k=k/10$。第 0 帧的肩角是 0°，第 1 帧是 6°，第 5 帧是 30°，最后一个虚拟帧 $k=9$ 是 54°。接下来的真实首帧才到 60°，所以它接到的是从 54° 目标求出的机器人姿态，目标肩角只再前进 6°。这 10 个目标的根平移都取同一坐标，求解后裁掉过渡帧，输出仍从真实首帧对应的解开始。这里的角度是代入公式得到的人体目标值。机器人每帧的关节角由两轮 IK 和限位共同决定。 [论文 §4.2、式 (7)](https://arxiv.org/html/2612.28923v1#S4.SS2)

## ⚠️ 局限与结论

- 动捕缺少关节旋转真值。跳变和抖动下降说明轨迹更连续，评测无法确认每一段修复都恢复了表演者的真实姿态。 [论文 §4.1、§5.2](https://arxiv.org/html/2612.28923v1#S4.SS1)
- 两项下游应用都只用了身体动作。文本到手指动作、灵巧手闭环跟踪、物体和场景的几何采集留待后续验证。98.2% 的结果对应 Isaac Lab 的身体跟踪协议。 [论文 §6](https://arxiv.org/html/2612.28923v1#S6)
