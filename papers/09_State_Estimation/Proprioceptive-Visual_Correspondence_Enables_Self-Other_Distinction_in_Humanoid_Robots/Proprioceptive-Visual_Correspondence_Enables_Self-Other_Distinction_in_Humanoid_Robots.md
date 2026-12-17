---
layout: paper
title: "Proprioceptive-visual correspondence enables self-other distinction in humanoid robots"
zhname: "本体视觉对应实现人形机器人的自我—他人区分与无运动学自建模"
category: "状态估计"
arxiv: "2606.13222"
original_check: done
original_check_date: 2026-12-17
original_check_scope: "arXiv abs 页面与官方 PDF v1（全 23 页：正文 Sec. 1–4、Fig. 1–6、References 及 Supplementary Figs. 1–3、Supp. Table 1）通读核验；同步核查官方项目页 euron-zc.github.io/humanoid-self-model/（HTTP 200）与官方 GitHub 仓库 Euron-ZC/Humanoid-self-other-distincton-model（已克隆核查，仅含 README 与配图，标注 Code coming soon，暂无公开训练/推理源码）"
---

# Proprioceptive-visual correspondence enables self-other distinction in humanoid robots
**无需任何身份标签或 URDF/运动学先验，仅利用本体感知与外部单目 RGB 视觉的时间共现对比学习实现多智能体场景下 >99.5% 的自我—他人区分，并由选出的自我掩码自举训练位姿条件 3D 隐式占据自模型，进而支持目标触达、避障运动规划与人机动作重定向。**

> 📅 总结日期：2026-12-17
>
> 🏷️ 板块：09 State Estimation · 自我—他人区分 · 无运动学自建模 · 本体视觉对比学习 · 神经隐式占据场
>
> 🔁 独立模块轮转：08_Navigation → **09_State_Estimation** → 10_Sim-to-Real

## 📋 基本信息

| 项目 | 内容 |
|---|---|
| **中文标题** | 本体视觉对应实现人形机器人的自我—他人区分与无运动学自建模 |
| **英文标题** | Proprioceptive-visual correspondence enables self-other distinction in humanoid robots |
| **作者** | Yurun Chen、Tianyuan Gao、Yizhong Ge、Shikun Ban、Yizhou Wang、Hongkai Xiong、Wenjun Zeng、Wentao Zhu |
| **机构** | 宁波东方理工大学（Eastern Institute of Technology, Ningbo）、上海交通大学、北京大学、卡内基梅隆大学（CMU）、华东师范大学、宁波数字孪生研究院 |
| **发布时间** | 2026-06-11（arXiv v1 提交） |
| **论文** | [arXiv](https://arxiv.org/abs/2606.13222) · [PDF v1（23 页）](https://arxiv.org/pdf/2606.13222) · [HTML v1](https://arxiv.org/html/2606.13222v1) |
| **项目主页** | [euron-zc.github.io/humanoid-self-model](https://euron-zc.github.io/humanoid-self-model/) |
| **代码** | [Euron-ZC/Humanoid-self-other-distincton-model](https://github.com/Euron-ZC/Humanoid-self-other-distincton-model)（截至 2026-12-17 克隆核查：仓库仅含 `README.md` 与 `static/images/fig1b.png`，`README.md` 标注 `[2026.06] Code coming soon.`，暂未公开训练与推理源码，故本文不绘制源码运行时序图） |
| **原文核验** | **done（2026-12-17）**：已核对 arXiv 摘要页、通读官方 PDF v1 全文（全 23 页，含 Sec. 1–4、Fig. 1–6、Supp. Figs. 1–3 与 Supp. Table 1），确认 HTML v1（`2606.13222v1`）与官方项目页可访问，并克隆核查官方 GitHub 仓库（暂无可执行源码）；未在本地复现真机或仿真实验 |

## ❓ 研究问题

当人形机器人与人类或形态完全相同的同类机器人在同一物理空间共存时，在模仿、协作或避障之前必须先回答两个相互耦合的基础问题（Sec. 1）：

1. **自我—他人区分与自建模的“鸡生蛋”耦合**：传统视觉自建模（如 FFKSM）假设场景中只有机器人自身（单智能体 4-DoF 机械臂场景），因此无需回答“画面里哪一个身体是我”；而在无身份标签、无 URDF/CAD/前向运动学模型的条件下，既需要知道哪个身体是“自己”才能学习身体表征，又似乎需要身体表征才能辨认哪个身体是“自己”。
2. **外观先验与语义识别的局限**：在人机共存场景中模型可能偷懒依赖外观差异，但在形态完全一致的“双人形机器人”场景中外观线索完全失效；同时，实验表明即便给定画面与关节角，前沿视觉语言模型（VLM，如 GPT-5.5、Gemini 3.1 Pro Preview、LLaVA v1.6、InstructBLIP）在自我—他人绑定上仍接近随机猜测。
3. **高自由度人形态的无运动学 3D 自建模与下游可用性**：如何在 29-DoF 人形机器人上仅凭自监督 2D 掩码学出高保真 3D 占据场，并使其直接可微地服务于触达、避障规划与人机重定向。

## 🔧 核心方法

受发展心理学中“婴儿先建立感知层面的自我—他人区分，再发展精细身体表征”的启发（Sec. 1），框架在固定外部单目 RGB 相机（Intel RealSense D455，距机器人 $1.93\text{ m}$、高 $0.7872\text{ m}$）与本体传感（29-DoF 关节角 $q _ t \in \mathbb{R}^{29}$、根旋转四元数 $r _ t \in \mathbb{R}^4$、根平移 $p _ t \in \mathbb{R}^3$，共 $S _ t = [q _ t, r _ t, p _ t] \in \mathbb{R}^{36}$）下分两阶段推进（Fig. 6、Sec. 4）：

### 1. 第一阶段：基于本体—视觉时间共现的自我—他人区分（Sec. 4.3–4.4）

1. **无类别候选掩码与输入构造**：使用类别无关分割模型 **SAM 3** 提取候选实例掩码，每个训练样本包含 2 个 $174\times 232$ 候选掩码（拼为 $174\times 464$ 画布），训练全程不使用语义身份标签。本体侧剔除全局平移以消除站位偏置，仅保留关节角与根偏航角 $\theta _ t = [q _ t, \psi _ t] \in \mathbb{R}^{30}$；视觉侧对候选掩码做位置归一化与尺度归一化后，经共享 CNN 编码器与投影头得到 $L _ 2$ 归一化特征 $f _ {\mathrm{image},k}$（$k\in\{1,2\}$），与本体特征 $f _ {\mathrm{state}}$ 计算余弦相似度 $s _ k = f _ {\mathrm{state}}^\top f _ {\mathrm{image},k}$。
2. **双层自监督多实例对比学习（Eq. 4–6）**：
   - **内层（帧内潜变量注意力融合）**：将同帧候选视为多实例包（bag），用温度 $\tau _ a = 0.003$ 的注意力权重 $\alpha _ {ik} = \frac{\exp(s _ {ik}/\tau _ a)}{\sum _ {\ell=1}^2 \exp(s _ {i\ell}/\tau _ a)}$ 聚合得到帧级包特征 $f _ {\mathrm{bag}}^i = \sum _ {k=1}^2 \alpha _ {ik} f _ {\mathrm{image},k}^i$。
   - **外层（跨帧 InfoNCE 对比）**：同帧包特征 $f _ {\mathrm{bag}}^i$ 必含“自我”而其他时刻帧的包特征通常对应不同姿态，据此构造 InfoNCE 损失（批大小 $B=32$，温度 $\tau _ l = 0.01$，AdamW 训练 100 epochs）：
     $$\mathcal{L} _ {\mathrm{InfoNCE}} = -\frac{1}{B}\sum _ {i=1}^B \log \frac{\exp\big((f _ {\mathrm{state}}^i)^\top f _ {\mathrm{bag}}^i / \tau _ l\big)}{\sum _ {j=1}^B \exp\big((f _ {\mathrm{state}}^i)^\top f _ {\mathrm{bag}}^j / \tau _ l\big)}$$
     注意力机制只有在选中真实“自我”掩码时才能最大化同帧对齐、压低跨帧负样本，从而在无标签条件下涌现出实例级自我选择（推理取 $\arg\max _ k s _ k$）。

### 2. 第二阶段：伪真值掩码自举的无运动学 3D 隐式自建模（Sec. 4.5）

1. **序列局部化与机器人中心规范空间（Eq. 7–10）**：以序列首帧根位姿 $(R _ 0, p _ 0)$ 为局部参考消除真机里程计全局漂移（$\tilde{p} _ t = R _ 0^{-1}(p _ t - p _ 0),\ \tilde{R} _ t = R _ 0^{-1} R _ t$，并保持四元数符号连续），得到 $\tilde{S} _ t = [q _ t, \tilde{r} _ t, \tilde{p} _ t] \in \mathbb{R}^{36}$。随后将校准近远平面 $[\mathrm{near},\mathrm{far}]$ 间采样的射线点 $x _ k$ 与视线方向 $d _ {uv}$ 变换至机器人中心规范空间：
   $$x' _ k = \tilde{R} _ t^{-1}(x _ k - \tilde{p} _ t - c) + c,\qquad d' _ {uv} = \frac{\tilde{R} _ t^{-1} d _ {uv}}{\|\tilde{R} _ t^{-1} d _ {uv}\| _ 2}$$
   其中 $c=[0,-0.457,0.793]^\top$ 对齐站立根高度与相机横向偏置。
2. **分部位姿态编码与可见性隐式场（Eq. 11）**：网络 $F _ \phi(x' _ k, d' _ {uv}, \tilde{S} _ t) \mapsto (v _ k, \sigma _ k)$ 接收 42 维输入（3D 点 + 36D 状态 + 3D 视线方向），对空间坐标、视线与姿态做正弦位置编码；将 29 个关节按**躯干、左腿、右腿、左臂、右臂**分组并由部位专用 MLP 编码（双侧肢体共享结构）后融合，分别预测体密度 $\sigma _ k \ge 0$ 与视角相关可见性 $v _ k \in [0,1]$。
3. **有界体积掩码渲染与 MSE 监督（Eq. 12–16）**：针对二值轮廓监督，将末端采样间距固定为 $\delta _ N = \mathrm{far} - z _ N$（而非标准 NeRF 的无穷远），避免在背景远端产生虚假不透明度；按 $\alpha _ k = 1 - \exp(-\sigma _ k\delta _ k)$、$T _ k = \prod _ {j<k}(1-\alpha _ j)$ 渲染前景概率 $\hat{M}(\rho) = \sum _ {k=1}^N T _ k \alpha _ k v _ k$，并以第一阶段选出的自我掩码 $M(\rho)$ 作为伪真值最小化射线 MSE 损失（真机加弱射线密度平滑项）。

### 3. 基于可微自模型的下游空间推理（Sec. 4.6）

1. **密度加权质心与神经逆运动学（Eq. 17–19）**：给定部位专用自模型预测的密度 $\sigma _ {\mathrm{part}}(x _ i, S)$，其可微 3D 中心定义为 $\hat{c}(S) = \frac{\sum _ i \mathrm{ReLU}(\sigma _ {\mathrm{part}}(x _ i, S))\,x _ i}{\sum _ i \mathrm{ReLU}(\sigma _ {\mathrm{part}}(x _ i, S)) + \epsilon}$。对单手目标触达，直接对 7-DoF 左臂关节反向传播最小化 $\|\hat{c} _ {\mathrm{hand}}(S(q _ {\mathrm{arm}})) - p^\ast\| _ 2$。
2. **碰撞感知关节空间 RRT 规划**：在 $400\text{ mm}\times 600\text{ mm}$ 挡板（含半径 $100\text{ mm}$ 圆孔）场景中，将全身自模型与左手自模型作为目标偏置 RRT 的碰撞与到达查询器，在关节空间搜索无碰穿孔轨迹。
3. **人机全身动作重定向（Supp. Fig. 3）**：从单目人类视频（YOLO + SMPLest-X）提取 11 个人体关键点（骨盆、双肩、双肘、双手、双膝、双踝），保持肢段方向并按 G1 比例缩放为目标 $\{c _ k^\ast\} _ {k=1}^{11}$，通过共享骨干的 11 个部位密度头优化 29-DoF 关节角 $q$ 最小化 $\frac{1}{K}\sum _ k \|\hat{c} _ k(q) - c _ k^\ast\| _ 2$。

### 方法流程图（依据论文 Fig. 6 与 Sec. 4.1–4.6）

<div class="mermaid">
flowchart TD
    RGB["单目 RGB 图像 I_t（D455 固定外视角）"] --> SAM["SAM 3 类别无关分割 + 位置/尺度归一化 -> 候选掩码 f_image,k"]
    PROP["本体状态 S_t = (q_t, r_t, p_t) in R^36"] --> YAW["剔除平移 -> theta_t = (q_t, psi_t) in R^30"]
    YAW --> PE["本体编码器 -> f_state"]
    SAM --> SIM["余弦相似度 s_k = f_state^T f_image,k"]
    PE --> SIM
    SIM --> ATT["内层：温度 tau_a=0.003 注意力加权包特征 f_bag^i"]
    ATT --> NCE["外层：跨帧 InfoNCE 对比（tau_l=0.01, B=32）"]
    NCE -.->|无标签自监督更新| PE
    NCE -.->|无标签自监督更新| SAM

    SIM --> SEL["argmax_k s_k 选出自我伪真值掩码 M_t"]
    PROP --> NORM["序列首帧局部化 S_tilde_t + 机器人中心变换 (x'_k, d'_uv)"]
    NORM --> PART["分部位姿态编码（躯干/双臂/双腿）-> 隐式场 F_phi -> (sigma_k, v_k)"]
    PART --> REND["有界体积掩码渲染 M_hat(rho)（末端 delta_N = far - z_N）"]
    SEL --> LOSS["射线掩码 MSE 监督 L_rec"]
    REND --> LOSS
    LOSS -.->|自举更新 3D 自模型| PART

    PART --> DOWN["可微密度加权质心 c_hat(S) 与全身占据查询"]
    DOWN --> T1["目标触达（7-DoF 神经 IK）"]
    DOWN --> T2["穿孔避障 RRT 规划"]
    DOWN --> T3["人机全身动作重定向（11 关键点 29-DoF 优化）"]
</div>

## 📊 实验与主要贡献

实验均在 **29-DoF Unitree G1** 上开展，包含 **25,667 帧真机人机场景数据**与 **9,000 帧 Isaac Gym 双人形仿真数据**（Sec. 2、Sec. 4.2、Supp. Figs. 1–2、Supp. Table 1）。

### 1. 自我—他人区分精度与对比实验（Fig. 2a、Supp. Table 1）

| 设置 | LLaVA v1.6 (Mistral 7B) | InstructBLIP (Vicuna 7B) | GPT-5.5 | Gemini 3.1 Pro Preview | Direct fusion | **Ours** |
|---|---:|---:|---:|---:|---:|---:|
| **Robot + Human**（真机） | 77.02% | 46.90% | 43.05% | 62.91% | 75.09% | **99.69%** |
| **Robot + Robot**（双人形仿真） | 48.78% | 51.28% | 61.67% | 59.44% | 95.78% | **99.50%** |

- **VLM 与直接均值融合均失效**：四款零样本 VLM 在给定图像与关节角后仅接近或略高于随机水平（43.05%–77.02%）；将注意力融合改为等权平均（Direct fusion）在人机场景掉至 75.09%，说明注意力机制对抑制无关干扰物至关重要。
- **排除了外观捷径（Fig. 2c–e）**：在外观完全一致的双人形场景中仍达 **99.50%**；训练后“同帧本体—自我掩码”余弦相似度显著高于“同帧本体—他人掩码”及“跨帧本体—自我掩码”，t-SNE 中本体嵌入与同帧机器人掩码嵌入塌缩至同一区域。
- **关键消融（Supp. Table 1）**：关闭尺度归一化（`Scale norm OFF`）使真机验证精度从 `0.9969` 降至 `0.8974`；提高注意力温度（`0.003 → 0.03 → 0.3`）精度单调跌至 `0.8582` 与 `0.6884`；将批内全负样本改为单负样本（`Single`）降至 `0.8765`。

### 2. 自建模保真度与伪真值敏感性（Fig. 3d、Supp. Fig. 2）

在 6,013 个测试样本上对比伪真值准确率与重建物指标（IoU 阈值为 0.5）：

| Pseudo-GT 准确率 | IoU $\uparrow$ | MSE $\downarrow$ | MAE $\downarrow$ | Chamfer Distance $\downarrow$ |
|---|---:|---:|---:|---:|
| 50% | 0.107 | 0.0280 | 0.0558 | 0.9139 |
| 60% | 0.522 | 0.0191 | 0.0445 | 0.4518 |
| 70% | 0.716 | 0.0119 | 0.0331 | 0.1261 |
| 80% | 0.770 | 0.0084 | 0.0266 | 0.0970 |
| 90% | 0.867 | 0.0037 | 0.0119 | 0.0692 |
| 100%（Oracle GT） | **0.902** | **0.0024** | **0.0055** | **0.0664** |
| **Ours（>99.5% 伪真值）** | **0.902** | **0.0024** | **0.0055** | 0.0670 |

- **伪真值几乎无损匹配 Oracle**：使用第一阶段产出的自我掩码训练，IoU（`0.902`）、MSE（`0.0024`）与 MAE（`0.0055`）均与 100% 真值掩码持平，CD 仅差 `0.0006`；当伪真值准确率降至 80% 以下时干扰物位置出现“鬼影占据”，50% 时自我—他人边界彻底崩溃。
- **架构与渲染器消融（Supp. Fig. 2）**：在跨姿态 2D 重建对比中，`Ours`（IoU `0.821`、MSE `0.0050`、MAE `0.0093`、CD `0.0391`）全面优于去掉可见性分支的 `Ours (density)`（IoU `0.797`、CD `0.0399`）、替换回无界渲染器的 `Ours (FFKSM renderer)`（IoU `0.755`、CD `0.0646`）以及扩容版 `FFKSM` 基线（IoU `0.718`、CD `0.0632`）。

### 3. 三项真机下游任务表现（Sec. 2.3、Fig. 4–5）

- **目标触达（50 次真机试验）**：在 $100\text{ mm}$ 触灯成功阈值下（机器人手长约 $140\text{ mm}$、宽 $115\text{ mm}$），平均最佳距离为 **$51.3\text{ mm}$**，**44/50** 次成功（**88.0%**）。
- **穿孔避障运动规划（14 组受限配置）**：穿越 $400\text{ mm}\times 600\text{ mm}$ 挡板上的半径 $100\text{ mm}$ 圆孔，**10/14** 次成功触达（**71.4%**），平均最终距离 **$89.3\text{ mm}$**、平均路径长度 **$155.4$** 个路标点。
- **人机全身动作重定向（50 组关键帧姿态）**：无任何配对人机训练数据，优化 29-DoF 关节使 11 个身体部位质心对齐缩放后的人体目标，平均关键点误差 **$36.1\text{ mm}$**（约占机器人身高 $1320\text{ mm}$ 的 **2.7%**）。

## 🧮 具体实例：状态维度与对比学习参数核对

以下依据论文 Sec. 4.1–4.5、Eq. 1–16 与 Supp. Table 1 的真实超参数核对两阶段数据流与维度变化：

1. **两阶段本体状态维度设计（Eq. 1–2, 8）**：
   - 第一阶段仅需在图像平面匹配姿态与朝向轮廓，因此从 $S _ t \in \mathbb{R}^{36}$（$29$ 个关节角 + $4$ 维根四元数 $r _ t$ + $3$ 维根平移 $p _ t$）中剔除 $3$ 维平移并将 $4$ 维四元数投影为 $1$ 维全局偏航角 $\psi _ t$，输入压缩为 $\theta _ t \in \mathbb{R}^{30}$，避免机器人因站位变化被误判身份。
   - 第二阶段需在 3D 空间采样并反变换回机器人中心规范系（Eq. 10），因此保留完整相对状态 $\tilde{S} _ t \in \mathbb{R}^{36}$；再拼接规范化 3D 查询点 $x' _ k \in \mathbb{R}^3$ 与视线方向 $d' _ {uv} \in \mathbb{R}^3$，构成隐式场网络 $F _ \phi$ 的 **$3 + 36 + 3 = 42$ 维**输入（Sec. 4.5）。
2. **双层对比学习的尺度与负样本规模（Sec. 4.4、Supp. Table 1）**：
   - 单帧候选画布尺寸为 $174\times 464$（两个 $174\times 232$ 掩码并排），每批包含 $B = 32$ 帧。
   - 内层注意力温度 $\tau _ a = 0.003$（极低温度使权重 $\alpha _ {ik}$ 近似硬选择，若升至 $\tau _ a = 0.3$ 精度会从 `99.69%` 跌至 `68.84%`）；外层 InfoNCE 温度 $\tau _ l = 0.01$，每个锚点样本面对 $1$ 个同帧正包与 $31$ 个跨帧负包（对比仅用 `Single` 负样本，全批负样本使准确率提升 `12.04` 个百分点：`87.65% → 99.69%`）。

## ⚠️ 局限性与未来方向

论文 Sec. 3 明确指出了当前系统的三点局限：

1. **依赖外部类别无关分割前端**：候选掩码由现成 SAM 3 生成，虽然实验中分割足够稳定，但上游漏检或粘连仍可能向后传播，未来需探索无需显式候选掩码的端到端视觉—本体绑定。
2. **纯几何表征尚不包含物理动力学**：隐式自模型只建模“关节角到 3D 占据”的几何映射，不含重力、接触力与平衡动力学，因此全身动作重定向需在外部支撑保护下完成；在无 URDF 先验条件下进一步学习动力学与自主平衡是更深层的挑战。
3. **场景密度与形态泛化**：目前仅验证了双主体（1 机器人 + 1 人类 / 1 同类机器人）与 Unitree G1 固定外视角设定，未来可扩展至更拥挤的多智能体场景及不同构型的多足/多自由度机器人。
