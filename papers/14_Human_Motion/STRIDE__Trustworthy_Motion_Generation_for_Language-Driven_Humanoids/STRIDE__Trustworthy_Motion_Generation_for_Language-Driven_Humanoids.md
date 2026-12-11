---
layout: paper
title: "Say It Differently, Move the Same: Trustworthy Motion Generation for Language-Driven Humanoids"
zhname: "STRIDE：面向语言驱动人形机器人的可信动作生成"
category: "Human Motion"
arxiv: "2611.39480"
original_check: done
original_check_date: 2026-12-11
original_check_scope: "arXiv abs/HTML v1 与 PDF v1（全 32 页：正文 1–6 节、表 1–5、图 1–7 及补充材料 S1–S7）交叉核验；原文及网络检索均未发现公开项目主页或开源代码仓库，未运行实机/仿真复现"
---

# Say It Differently, Move the Same: Trustworthy Motion Generation for Language-Driven Humanoids
**同一指令换个说法就跌倒或原地卡死？STRIDE 将基于重建敏感度（$\text{Grad} \times \text{Input}$）的词级归因对齐与「关系条件轨迹锚定」结合，在语义等价改写时锚定自身原指令预测、在语义编辑时锚定冻结参考模型预测，在保持推理采样器完全不变的同时显著提升 MuJoCo 与 Unitree G1 实机执行一致性。**

> 📅 总结日期：2026-12-11
>
> 🏷️ 板块：14 Human Motion · 语言驱动人形动作生成 · 改写一致性与语义编辑 · 轨迹锚定 · 运动条件归因
>
> 🔁 独立模块轮转：13_Physics-Based_Animation → **14_Human_Motion** → 04_Loco-Manipulation_and_WBC

## 📋 基本信息

| 项目 | 内容 |
|---|---|
| **中文标题** | STRIDE：面向语言驱动人形机器人的可信动作生成 |
| **英文标题** | Say It Differently, Move the Same: Trustworthy Motion Generation for Language-Driven Humanoids |
| **作者** | Wenshuo Chen、Zhuo Chen、Honglin Chu、Shaofeng Liang、Lei Wang、Shang Gao、Jianfei Song、Shiming Li、Xiucheng Wang、Le Yang、Bowen Tian、Jiemin Wu、Songning Lai、Yutao Yue |
| **机构** | 香港科技大学（广州）· 逐际动力（LimX Dynamics）· 格里菲斯大学 · 澳门大学 · 西安电子科技大学 · 中山大学 |
| **发布时间** | 2026-11-29（arXiv v1） |
| **发表/版权说明** | arXiv 预印本（`arXiv:2611.39480v1 [cs.RO]`，未标注会议/期刊录用信息） |
| **论文** | [arXiv 摘要](https://arxiv.org/abs/2611.39480) · [HTML v1](https://arxiv.org/html/2611.39480v1) · [PDF v1（32 页）](https://arxiv.org/pdf/2611.39480) |
| **项目主页** | 未在原文及网络检索中发现独立官方项目主页 |
| **开源源码** | 未在原文及网络检索中发现公开代码仓库；故不绘制源码运行时序图 |
| **原文核验** | **done（2026-12-11）**：已核对 arXiv 摘要页、通读官方 HTML v1 与 PDF v1 全 32 页（正文 Sec. 1–6、表 1–5、图 1–7 及补充材料 S1–S7）；确认无公开源码与项目主页，未运行仿真/实机复现 |

## 🎯 一句话总结

现有的语言驱动人形机器人动作生成器对措辞高度敏感：把「step forward / jump」改写成等价的「step ahead / leap」，就可能让 Unitree G1 在 MuJoCo 跟踪时跌倒或实机原地踏步。本文提出微调方法 **STRIDE**：在特征层用共享噪声运动状态上的重建敏感度（$\text{Grad} \times \text{Input}$）对词元特征加权池化，并用可学习寄存器替换易吸走注意力的 `[PAD]`；在采样轨迹层，根据指令对关系 $r \in \{\text{pre}, \text{edit}\}$ 在部分 rollout 状态 $(s_k, t_k)$ 上选择锚定目标——等价改写（`pre`）匹配学生模型对原指令的预测 $\text{sg}(F_o)$，语义编辑（`edit`）匹配冻结参考模型对编辑指令的预测 $T_p$。最终在 ECHO Lite 上将改写嵌入余弦相似度 `RepCos` 从 **0.571** 提至 **0.835**，左右编辑成对准确率从 **54.9%** 提至 **76.9%**，且推理阶段完全沿用原采样器、无需关系标签。

## ❓ 研究问题

1. **措辞脆弱性与「可信（Faithful）」定义**：文本指令通常只约束动作关键要素而非唯一轨迹。当用户等价改写指令（如词法、句法、叙事风格变化）时，生成器应在共享采样噪声下保持约束与执行行为一致，而非让策略跌倒或停滞（Sec. 1）。
2. **「全对齐」与「保留语义编辑」的矛盾**：若一味要求不同文本输出相同动作，模型会忽视语言条件（如把 `walk slowly` 改成 `walk quickly` 却不再加速）；因此需要**选择性鲁棒性**——对等价改写不变，对方向、速度、步态编辑保持响应（Sec. 1, 3.1）。
3. **仅在加噪数据状态监督不够**：在扩散采样过程中，每一步去噪误差会累积到后续采样状态上。实证表明，等价改写在不同采样器访问状态上的预测差异大于同时间步的加噪训练数据（Fig. 3a），必须在**采样轨迹状态**上做对齐，同时解决非词法 `[PAD]` 吸收大量交叉注意力（58.5%）却几乎不贡献重建梯度的问题（Sec. 3.1, 5.6）。

## 🔧 核心方法

### 1. 统一扩散/流匹配清洁动作接口（Sec. 3.2）

无论是扩散模型预测噪声 $\epsilon _ \theta$，还是流匹配预测速度场 $v _ \theta$，均统一映射到清洁动作坐标预测 $f _ \theta(x, t, c)$（如扩散 $f _ \theta = (x - \sigma_t \epsilon _ \theta)/\alpha_t$，流匹配 $f _ \theta = x - t v _ \theta$），并用有效帧二值掩码 $M _ \ell$ 计算归一化误差 $\|U\| _ M^2 = \frac{1}{Z}\sum _ {\ell, d} M _ \ell U _ {\ell d}^2$。冻结参考模型 $f _ {\text{ref}}$ 初始化为预训练生成器拷贝。

### 2. 关系条件轨迹锚定（Relation-Conditioned Trajectory Anchoring，Sec. 3.3）

给定训练五元组 $(x_0, M, c, c', r)$，其中 $r \in \{\text{pre}, \text{edit}\}$ 表示等价改写或语义编辑。训练时用当前 $K$ 步采样器 $\mathcal{R} _ \theta$ 在配对指令 $c'$ 与噪声 $z$ 下执行到随机截断步 $k \in \{1,\dots,K-1\}$ 得到停止状态 $s_k = \text{sg}[\mathcal{R} _ \theta^{(k)}(c', z)]$。在同一状态 $(s_k, t_k)$ 下比较学生预测 $F_o = f _ \theta(s_k, t_k, c)$、$F_p = f _ \theta(s_k, t_k, c')$ 与参考预测 $T_o = f _ {\text{ref}}(s_k, t_k, c)$、$T_p = f _ {\text{ref}}(s_k, t_k, c')$：

$$y_r = \begin{cases} \text{sg}(F_o), & r = \text{pre} \\ T_p, & r = \text{edit} \end{cases}, \qquad \ell_r = \|F_p - y_r\|_M^2$$

同时加入原指令锚定 $\ell_o = \|F_o - T_o\|_M^2$ 约束移动的 self-target 不偏离参考模型，总目标为：

$$\mathcal{L} = \mathcal{L} _ {\text{base}} + \lambda_p \langle \ell_r \rangle _ {\text{pre}} + \lambda_e \langle \ell_r \rangle _ {\text{edit}} + \lambda_o \langle \ell_o \rangle$$

理论分析（Proposition 3.1–3.2）证明：在编辑分支，$\|F_p - F_o\|_M$ 与参考分离度 $\delta_T = \|T_p - T_o\|_M$ 的偏差受加权锚定误差上界约束；在改写分支，当 $\omega_o > \omega_p / 4$ 时，半梯度线性化矩阵的对称部分在有效参数子空间正定，保证局部梯度更新收缩收敛。

### 3. 运动条件归因对齐与可学习文本寄存器（Sec. 3.4）

针对长度、词序不同的等价改写对 $(c, c')$，在共享加噪状态 $(x_t, t)$ 上定义重建得分 $q _ {\text{rec}}(c) = -\|f_\theta(x_t, t, c) - x_0\|_M^2$，计算每个词元的 $\text{Grad} \times \text{Input}$ 敏感度：

$$a_i = \text{sg}\!\left(\|e_i \odot \nabla _ {e_i} q _ {\text{rec}}(c)\|_1\right), \qquad \alpha_i = \text{softmax} _ {i \in I_c}\!\left(\frac{a_i}{\tau_a \max(\bar{a}, \varepsilon_a)}\right)$$

按 $\alpha_i$ 对上下文词元特征 $H_i$ 做投影加权池化 $u(c) = \sum _ {i \in I_c} \alpha_i P(H_i)$，采用带特征中心化与 stop-gradient 的双向余弦对齐损失拉近等价改写表达；并在 `EOS` 之后用**可学习寄存器（learned registers）**替换依赖句子长度的 `[PAD]` 特征。推理时仅需单条指令、无需关系标签，完全沿用原采样器（如 10 步 DPM-Solver，CFG=2.5）。

### 方法流程图（依据论文 Sec. 3.2–3.4 与 Fig. 4）

<div class="mermaid">
flowchart TD
    A["训练元组 (x0, M, c, c', r)<br/>r ∈ {pre 等价改写, edit 语义编辑}"] --> B["共享加噪状态 (xt, t)<br/>分别输入 c 与 c' 计算 q_rec"]
    B --> C["Grad × Input 词元敏感度 a_i<br/>对词元特征 H_i 加权池化 u(c), u(c')"]
    C --> D["特征中心化 + stop-gradient<br/>双向余弦对齐损失（仅 pre 对）"]
    A --> E["学生采样器运行至随机步 k<br/>得到停止状态 sk = sg[R_theta^(k)(c', z)]"]
    E --> F{"同一 (sk, tk) 下<br/>按关系 r 选择锚定目标 y_r"}
    F -- "r = pre（保义）" --> G["y_r = sg(Fo)<br/>匹配学生对原指令 c 的预测"]
    F -- "r = edit（编辑）" --> H["y_r = Tp<br/>匹配冻结参考模型对 c' 的预测"]
    G --> I["叠加原指令锚定 ℓ_o = ||Fo - To||²_M<br/>与基础去噪损失联合更新 θ"]
    H --> I
    I --> J["部署推理：保留 learned registers<br/>单条指令 + 原采样器（无需关系标签）"]
</div>

## 📊 实验与主要结论

在 **ECHO Lite / ECHO Full**（10,792 训练 / 2,084 测试动作，含词法、句法、叙事改写及左右/速度/步态编辑，共 313,972 对指令）及 **BONES-SEED** 上评测，并通过 **GentleHumanoid** 跟踪器在 MuJoCo 与 **Unitree G1** 实机上验证：

### 1. 共享骨干基准与 MuJoCo G1 跟踪（Table 1，3 种子均值；VLM 与 G1 用 seed 42）

| 方法 | FID ($\downarrow$) | $\text{FID}_D$ ($\downarrow$) | RepCos ($\uparrow$) | Edit Flip ($\uparrow$) | VLM 检查 ($\uparrow$) | PIF % ($\downarrow$) | xRepCos ($\uparrow$) | xFlip ($\uparrow$) |
|---|---|---|---|---|---|---|---|---|
| **ECHO**（基线） | 0.0374 | 0.0275 | 0.571 | 0.902 | 63.0% | 3.8% | 0.611 | 0.900 |
| **SATO** | 0.0325 | 0.0098 | 0.783 | 0.902 | 70.0% | 2.7% | 0.792 | 0.890 |
| **STRIDE（本文）** | **0.0322** | **0.0074** | **0.835** | **0.927** | **72.0%** | **2.5%** | **0.836** | **0.920** |

### 2. 受控消融与多编辑响应（Table 2–3）

- **轨迹目标配对消融（Table 2a）**：仅用 self-target（`Self only`）虽将 `RepCos` 推至 `0.860`，但左右编辑的**成对侧向准确率（paired-side accuracy）**跌至 **54.9%**；加入编辑锚定（`Self + edit`）后在保持 `RepCos = 0.827`、`Edit Flip = 0.920` 的同时，成对侧向准确率恢复到 **76.9%**。
- **同输入在策略蒸馏对比（Table 2b, d）**：在相同训练步数（50k updates, batch size 32, $(\lambda_p,\lambda_e,\lambda_o)=(4,4,2)$）下，将改写目标由参考模型换为学生自身预测使 $\text{FID}_D$ 从 `0.0118` 降至 `0.0083`（降低 **30.0%**），`RepCos` 从 `0.783` 升至 `0.815`；MuJoCo 双端完整跟踪成功率从 **91.67%** 升至 **92.90%**，`xRepCos` 从 `0.778` 升至 `0.814`。
- **速度与步态编辑（Table 3）**：联合训练后的 STRIDE 在 76 对快慢编辑上满足「高速且均为行走」达 **97.8%**（$\Delta \nu = 0.332\text{ m/s}$），在 78 对 `walk/run` 编辑上双双匹配类别达 **94.9%**。
- **骨干扩展与实机 Unitree G1（Table 4 & Sec. 5.5, S6.1）**：在 ECHO Full 上 `RepCos` 从 `0.654` 提至 `0.782`；在 5 项实机 G1 改写测试中（如交叉前臂、向前行走、向后踉跄等），对「human is treading forward」行走改写，ECHO Lite 参考轨迹水平位移从 `2.54 m` 暴跌至 `0.06 m`（实机原地卡死），而 STRIDE 保持 `2.33 m` → `2.27 m` 并稳定前行。

## 🧮 具体实例：为什么 `Grad × Input` 与「保义自锚定」能解决实机卡死？

结合论文 Sec. 5.5–5.6 与补充材料 S6.1 中的真实参数与测试样本（如测试动作 `001120` 与 2,084 条 Full STRIDE 配对），走一遍 STRIDE 的诊断与修正数值链：

1. **注意力权重被 `[PAD]` 劫持，而梯度敏感度聚焦实义词**：在 2,084 对 Full STRIDE 测试样本上统计（Sec. 5.6），交叉注意力将 **58.5%** 的质量分配给了无意义的 `[PAD]` 填充位，仅 **8.6%** 分给实义词；相反，$\text{Grad} \times \text{Input}$ 归因将 **70.5%** 的质量聚焦到实义词，仅 **1.7%** 落在 `[PAD]` 上。在推理阶段直接将排序前 20% 词元嵌入衰减至 `0.8×` 时（Table 5a），ECHO Full 在 `t = 500` 处的预测偏移 `0.0086 RMSE` 显著大于按注意力衰减的 `0.0053 RMSE`（全 rollout 余弦下降 `0.1343` vs. `0.0846`），证实 `Grad × Input` 确实抓住了驱动动作生成的词汇。
2. **采样轨迹上的误差放大与 `self-target` 修正**：当提示词从原始行走描述改写为「human is treading forward」（测试动作 `001120`，seed 42）时，ECHO Lite 在多步 DPM-Solver 采样轨迹上的微小预测偏差逐步放大，最终生成的参考轨迹水平净位移由 **2.54 m** 塌缩到 **0.06 m**，导致 Unitree G1 实机只能在起点附近摆动四肢无法前行。STRIDE 通过可学习寄存器消除句长变化带来的 `[PAD]` 扰动，并在随机截断步 $k \in \{1,\dots,9\}$ 的真实采样状态 $s_k$ 上强制 $\ell_r = \|f_\theta(s_k, t_k, c') - \text{sg}(f_\theta(s_k, t_k, c))\|_M^2$，使改写后的水平位移稳定维持在 **2.27 m**（原指令为 **2.33 m**），实机顺利向前行走。
3. **成对编辑护栏防止「语义坍缩」**：若训练中只使用 `pre` 自锚定（`Self only`），模型虽在改写上达到 `0.860` 的高 `RepCos`，但遇到左右方向编辑时容易忽略词义切换，成对侧向准确率仅 **54.9%**；加入权重 $(\lambda_p, \lambda_e, \lambda_o) = (4, 4, 2)$ 的 `edit` 分支（锚定冻结参考预测 $T_p$）后，左右编辑成对准确率跃升 **+22.0 个百分点**至 **76.9%**，兼顾「换说法动作不变」与「改意思动作跟着变」。

## ⚠️ 局限与阅读骨架

- **研究问题**：如何让语言驱动的人形动作生成器对等价改写保持动作与物理执行一致，同时对方向、速度、动作类型编辑保持敏锐响应？
- **核心方法**：$\text{Grad} \times \text{Input}$ 运动条件词元加权池化对齐 + 可学习文本寄存器 + 采样轨迹上的关系条件锚定（`pre` 锚定自身原指令预测、`edit` 锚定冻结参考编辑预测）。
- **实验结果**：ECHO Lite 上 `RepCos` 0.571 → 0.835、`FID_D` 较同输入 OPD 再降 30.0%、MuJoCo 双端跟踪成功率 91.7% → 92.9%、左右编辑成对准确率 54.9% → 76.9%，并在 Unitree G1 实机验证可行走与交叉前臂。
- **主要局限**：
  1. **依赖人工标注的语义相位一致假设**：在人类自由改写字幕（human captions）上，ECHO Full 的 `RepCos` 反而下降 `0.078`（Sec. 5.5），因为不同标注者可能描述同一段长动作的不同阶段，全局轨迹对齐并不适用。
  2. **编辑能力受限于冻结参考模型**：Proposition 3.1 指出当参考模型对某类编辑区分度 $\delta_T$ 本身很小时，学生可保留的编辑幅度受限；且在仅训练左右编辑的模型上，快慢速度差会从 `0.359` 收窄至 `0.226 m/s`（Sec. 5.5）。
  3. **未接入跟踪器闭环反馈与局部部位归因**：当前仅在生成器输出端做全局约束，尚未使用仿真/实机跟踪器失败信号纠正参考模型本身漏掉的编辑，也未针对单个肢体或动作阶段做细粒度局部归因（Sec. 6）。

## 📚 来源与核验边界

- 一手资料：[arXiv 摘要](https://arxiv.org/abs/2611.39480)、[官方 HTML v1](https://arxiv.org/html/2611.39480v1) 与 [官方 PDF v1（32 页）](https://arxiv.org/pdf/2611.39480) 已于 **2026-12-11** 通读并交叉核验（正文 Sec. 1–6、表 1–5、图 1–7 及补充材料 S1–S7）。
- 项目主页与代码：原文及网络检索均未见独立官方项目主页或公开代码仓库；因此**不绘制源码运行时序图**，亦不声称完成代码审计或仿真/实机复现。
