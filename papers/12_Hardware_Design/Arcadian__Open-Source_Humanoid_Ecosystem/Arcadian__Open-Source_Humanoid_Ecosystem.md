---
layout: paper
title: "Arcadian: Open-Source Humanoid Ecosystem for Accessible and Customizable Research and Education"
zhname: "Arcadian：面向科研与教学的低门槛、可定制开源人形机器人生态"
category: "Hardware Design"
arxiv: "2611.29868"
original_check: done
original_check_date: 2026-12-22
original_check_scope: "通读 arXiv PDF v1 全 8 页并对照 HTML v1，核对官方项目页、GitBook、网页演示推理脚本和公开仿真桥接组件。训练和真机控制仓库未能核验"
---

# Arcadian: Open-Source Humanoid Ecosystem for Accessible and Customizable Research and Education
**Arcadian 把水刀切割的铝片嵌入 3D 打印承力件，用米级人形样机验证仿真训练的行走策略与 VR 双臂遥操作。**

> 📅 总结日期：2026-12-22

## 📋 基本信息

| 项目 | 内容 |
|---|---|
| **中文标题** | Arcadian：面向科研与教学的低门槛、可定制开源人形机器人生态 |
| **作者** | Zelin Shen、Gabriel Ramos Salinas、Qiyu Zhang、Yue Qin、Chen Qian、Yanran Ding（密歇根大学） |
| **发布时间** | 2026-11-23（arXiv v1） |
| **发表状态** | arXiv 机器人学（cs.RO）预印本，实验室标注为 ICRA 2027 审稿中。 [ARCaD Lab](https://sites.google.com/umich.edu/arcad-lab/research) |
| **所属模块** | 12 Hardware Design（硬件设计） |
| **论文** | [arXiv:2611.29868](https://arxiv.org/abs/2611.29868) · [PDF v1](https://arxiv.org/pdf/2611.29868v1) · [HTML v1](https://arxiv.org/html/2611.29868v1) |
| **项目资料** | [项目主页与浏览器演示](https://arcadian-humanoid.github.io/) · [装配与软件文档](https://anonymous-humanoid.gitbook.io/docs) |

### 原文核验状态

| 来源 | 2026-12-22 核验结果 |
|---|---|
| PDF v1 | 通读 8 页，核对 §I–V、表 I–II、图 1–10 与式 (1)–(3)。 |
| HTML v1 | 对照 PDF 核对硬件结构、连杆映射、执行器参数和实验。 |
| 项目主页 | 核验论文链接、浏览器演示、GitBook 装配和软件文档。 [项目主页](https://arcadian-humanoid.github.io/) |
| GitHub 源码 | **训练与真机控制实现未能核验。** 文档所列 `humanoid-training` 与 `humanoid-control` 的克隆地址均缺仓库所有者。 [训练](https://anonymous-humanoid.gitbook.io/docs/getting-started-software/training-environment) · [机载软件](https://anonymous-humanoid.gitbook.io/docs/getting-started-software/embedded-environment-setup) |
| 通用仿真桥接组件 | 已核验实验室公开的 MuJoCo／LCM 桥接入口与收发循环。 [arc-bridge @ 25afbe3](https://github.com/ARCaD-Lab-UM/arc-bridge/tree/25afbe35281a288671425b8221c2c58dd06eeef0) |
| 网页演示源码 | 读取入口、Worker、仿真控制循环与 ONNX 推理脚本。 [入口](https://arcadian-humanoid.github.io/static/js/demo/demo.js?v=ps5-15) · [Worker](https://arcadian-humanoid.github.io/static/js/demo/worker.js?v=5) · [仿真](https://arcadian-humanoid.github.io/static/js/demo/sim.js?v=timings-1) · [推理](https://arcadian-humanoid.github.io/static/js/demo/policy.js) |

## ❓ 研究问题

在使用桌面 3D 打印机与现成电机的条件下，怎样做出可复现、可改装的米级人形机器人，并让膝踝承力件满足行走所需的强度？作者同时考察仿真训练的速度跟踪策略能否迁移到样机，以及同一套硬件能否接入 VR 双臂遥操作。

## 🔧 核心方法

1. **把金属放到主要传力路径上。** 将水刀切割的 3.175 mm 厚 6061 铝合金嵌片放进 3D 打印壳体，以孔和打印凸台互锁。铝片提高承力区的刚度，打印壳体提供三维外形和侧向支撑。两腿各 5 个主动自由度、双臂各 4 个、腰部 1 个，均用现成的准直驱（QDD）执行器。论文估算整机约 6,800 美元（图 2–4、表 I）。
2. **用大腿上的电机带动膝与踝。** 膝关节用平行四杆，踝俯仰用越过膝轴的双四杆，外置减速比分别为 2.5 和 3。踝的连杆跨越膝轴，因此膝动作会改变踝角，踝电机也会给两个关节施加力矩。作者用测功机估计四种电机的转矩常数、等效转动惯量及摩擦，再通过传动映射求得关节等效惯量。训练和仿真的开链模型每个关节只保留一个惯量标量（§II-C、§IV-A）。
3. **同一 ROS 2 接口先接仿真，再接真机。** 行走策略在 Isaac Lab 用 PPO 学速度跟踪，以 50 Hz 输出双腿与腰部的 11 路位置目标。仿真提供机身线速度和高度真值，真机由 Vicon 提供这两项，姿态与角速度来自机载 IMU。双臂接收 Quest 3S 手柄的末端位姿，用 ProxQP 解带关节限位的速度级逆运动学，并用 Pinocchio 计算重力补偿前馈。两路控制器均先在 MuJoCo 验证（§III、§IV-B）。

<div class="mermaid">
flowchart TD
    mech["膝踝传动与电机台架辨识"] --> model["关节模型与等效惯量"]
    model --> train["Isaac Lab 中用 PPO 训练"]
    train --> walk["50 Hz 行走策略"]
    inputs["速度指令与机身观测"] --> walk
    walk --> legs["双腿与腰部位置目标"]
    vr["Quest 3S 手柄位姿"] --> arm["双臂逆运动学与重力补偿"]
    legs --> sim["MuJoCo 验证"]
    arm --> sim
    sim --> robot["ROS 2 部署到真机"]
</div>

### 网页演示的推理时序

项目页部署的脚本在 Worker 内运行 ONNX 策略与 MuJoCo WASM。网页演示把 10 帧观测拼接成 650 维输入，策略每 20 ms 推理一次，11 路动作经裁剪后在物理循环里转换成力矩。 [仿真控制循环](https://arcadian-humanoid.github.io/static/js/demo/sim.js?v=timings-1) · [演示配置](https://arcadian-humanoid.github.io/static/demo/meta.json)

<div class="mermaid">
sequenceDiagram
    participant UI as 页面主线程
    participant W as 模拟 Worker
    participant P as ONNX 策略
    participant M as MuJoCo WASM
    UI->>W: 发送 init
    W->>P: 加载推理会话
    W->>M: 编译模型 XML
    W-->>UI: ready 和初始 state
    UI->>W: 发送 run 与控制指令
    loop 每个策略周期
        W->>W: 从模拟状态整理观测历史
        W->>P: 推理 650 维观测
        P-->>W: 返回 11 路动作
        W->>M: PD 控制并推进物理子步
        W-->>UI: 返回刚体位姿供页面渲染
    end
</div>

## 🧪 实验与结果

| 验证 | 论文报告的结果 |
|---|---|
| 小腿壳体的有限元对照（图 4） | 在 196.2 N 静态站立载荷下，对比同几何的纯 PLA 壳，嵌铝壳体的等效竖向刚度从 317.5 升至 2,641.6 N/mm（约 8.3 倍），PLA 峰值 von Mises 应力从 6.03 降至 3.27 MPa（约 45.8%）。 |
| MuJoCo 抱箱搬运（§IV-C、图 8） | 60/60 次将箱子放上货架，覆盖 0.64–2.14 kg 的箱重、5 档初始朝向和 3 档侧向偏移。图 8 所示搬运约 2.3 m，约 26 s 完成，前进速度与偏航角速度的跟踪 RMSE 分别为 0.05 m/s 和 0.06 rad/s。 |
| 真机行走与双臂遥操作（图 9–10） | 手柄控制机器人前进、原地转 180° 并返回起点。另一次试验用 VR 手柄驱动双臂推箱。样机肩高 1.11 m、质量 20 kg，合计 19 个主动自由度（表 I）。 |

### 🧮 具体实例：怎样单独转膝并保持踝角

按原文式 (1)，设膝、踝俯仰的电机角增量为 $\Delta\phi _ 4$、$\Delta\phi _ 5$。对应关节角增量满足

$$\Delta q _ 4 = \frac{\Delta\phi _ 4}{2.5},\qquad \Delta q _ 5 = -\frac{\Delta\phi _ 4}{2.5}+\frac{\Delta\phi _ 5}{3}.$$

举例说，按图 2(c) 的坐标约定让膝电机输出轴转 **25°**，踝电机保持 **0°**，结果是膝关节转 **10°**、踝关节转 **−10°**。这是踝传动跨过膝轴带来的耦合。若控制目标是膝关节转 **10°** 且踝关节仍保持原角度，踝电机要补转 **30°**，其经过 **3∶1** 减速产生的 **+10°** 正好抵消膝动作引入的偏移。

同一个映射也影响动力学。将表 II 的膝、踝电机等效转动惯量 **0.0143**、**0.0017 kg·m²** 代入式 (3)，得到关节惯量矩阵对角项约 **0.104675**、**0.0153 kg·m²**，非对角项也为 **0.0153 kg·m²**。论文的仿真模型仅保留对角项。算例使用论文给出的参数和试设角度，便于核对为何踝电机的惯量会同时影响两个关节。

## ⚠️ 局限与结论

- 真机行走依赖场地内的 Vicon，图 9 展示往返轨迹，未给出多次试验的误差统计。独立机载速度与高度估计仍待验证。
- 整段搬运验证来自 MuJoCo，真机给出双臂推箱演示。样机腕关节与手部属于后续设计。有限元对照只覆盖静态载荷，冲击与疲劳寿命仍待实测。
- 阅读时可先看图 2(c) 和式 (1)–(3) 理清传动，再用图 4 与图 8–10 分别对照结构、仿真任务和真机演示的证据。
